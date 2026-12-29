"""Deadlock-proof QHD WebGL frame streamer for PRIMER 02 · THE ELLIPTIC POOL.

Drains ``ffmpeg`` stderr continuously on a background thread so the 64 KB
Linux pipe buffer can never stall long renders (native 2560x1440 frames).
"""

from __future__ import annotations

import functools
import glob
import http.server
import json
import shutil
import socketserver
import subprocess
import tempfile
import threading
import time
import urllib.parse
from pathlib import Path
from typing import IO, Any

WIDTH = 2560
HEIGHT = 1440
PKG_DIR = Path(__file__).resolve().parent

CAPTURE_DRIVER_JS = r"""
<script>
(async () => {
  const params = new URLSearchParams(window.location.search);
  const fps = parseInt(params.get("__fps") || "30", 10);
  const totalFrames = parseInt(params.get("__total_frames") || "2160", 10);
  const warmup = parseInt(params.get("__warmup") || "3", 10);
  const W = parseInt(params.get("__studio_w") || "2560", 10);
  const H = parseInt(params.get("__studio_h") || "1440", 10);

  const postLog = (msg) =>
    fetch("/__log", { method: "POST", body: String(msg) }).catch(() => {});

  try {
    const glCanvas = document.getElementById("gl");
    const gl = glCanvas && glCanvas.getContext("webgl");
    if (!gl) throw new Error("WebGL context missing on canvas#gl");
    if (typeof window.__studioStep !== "function") {
      throw new Error("window.__studioStep hook missing");
    }

    const buf = new Uint8Array(W * H * 4);
    await postLog(`WebGL ready (${W}x${H} @ ${fps}fps, ${totalFrames} frames)`);

    for (let w = 0; w < warmup; w++) {
      await window.__studioStep(0, 0.0);
      await new Promise((r) => requestAnimationFrame(r));
    }

    for (let idx = 0; idx < totalFrames; idx++) {
      const tSec = idx / fps;
      await window.__studioStep(idx, tSec);
      gl.finish();
      gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, buf);
      const res = await fetch(`/__frame/${idx}`, {
        method: "POST",
        headers: { "Content-Type": "application/octet-stream" },
        body: buf,
      });
      if (!res.ok) throw new Error(`Frame ${idx} POST failed: ${res.status}`);
    }
    await fetch("/__done", { method: "POST", body: "OK" });
  } catch (err) {
    await postLog(`ERROR: ${err && err.stack ? err.stack : err}`);
    await fetch("/__done", { method: "POST", body: "ERR" }).catch(() => {});
  }
})();
</script>
"""


def _find_chrome() -> Path:
    """Locate Playwright Chromium binary."""
    preferred = Path("/home/phi/.cache/ms-playwright/chromium-1134/chrome-linux/chrome")
    if preferred.exists():
        return preferred
    matches = sorted(glob.glob("/home/phi/.cache/ms-playwright/chromium-*/chrome-linux/chrome"))
    if matches:
        return Path(matches[-1])
    raise FileNotFoundError("Playwright Chromium binary not found under ~/.cache/ms-playwright")


class _ThreadedServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


class _RenderHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(
        self,
        *args: object,
        directory: str,
        entry_html_name: str,
        ffmpeg_proc: subprocess.Popen[bytes],
        stdin_lock: threading.Lock,
        done_event: threading.Event,
        state: dict[str, Any],
        total_frames: int,
        **kwargs: object,
    ) -> None:
        self._entry_html_name = entry_html_name
        self._ffmpeg_proc = ffmpeg_proc
        self._stdin_lock = stdin_lock
        self._done_event = done_event
        self._state = state
        self._total_frames = total_frames
        super().__init__(*args, directory=directory, **kwargs)  # type: ignore[arg-type]

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        pass

    def do_GET(self) -> None:
        parsed = urllib.parse.urlsplit(self.path)
        if parsed.path == "/__render.html":
            orig = (Path(self.directory) / self._entry_html_name).read_text(encoding="utf-8")
            if "</body>" in orig:
                patched = orig.replace("</body>", f"{CAPTURE_DRIVER_JS}\n</body>", 1)
            else:
                patched = f"{orig}\n{CAPTURE_DRIVER_JS}"
            body = patched.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def do_POST(self) -> None:
        try:
            length = int(self.headers.get("Content-Length", "0"))
            data = self.rfile.read(length) if length > 0 else b""

            if self.path == "/__log":
                msg = data.decode("utf-8", errors="replace")
                print(f"[primer] {msg}", flush=True)
                self._state["logs"].append(msg)
                self._reply(b"OK")
                return

            if self.path.startswith("/__frame/"):
                if self._ffmpeg_proc.stdin is None:
                    raise RuntimeError("ffmpeg stdin is closed")
                with self._stdin_lock:
                    self._ffmpeg_proc.stdin.write(data)
                    self._state["captured"] += 1
                    self._state["last_ts"] = time.monotonic()
                    count = self._state["captured"]
                if count == 1 or count % 60 == 0 or count == self._total_frames:
                    elapsed = time.monotonic() - self._state["start_ts"]
                    fps_eff = count / max(elapsed, 0.001)
                    print(
                        f"[primer] frame {count}/{self._total_frames} ({fps_eff:.2f} fps)",
                        flush=True,
                    )
                self._reply(b"OK")
                if count >= self._total_frames:
                    self._done_event.set()
                return

            if self.path == "/__done":
                self._state["status"] = data.decode("utf-8", errors="replace").strip()
                self._reply(b"DONE")
                self._done_event.set()
                return

            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()
        except (BrokenPipeError, ConnectionResetError) as exc:
            self._state["status"] = "ERR"
            self._state["logs"].append(f"Pipe error: {exc}")
            self._done_event.set()

    def _reply(self, body: bytes) -> None:
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)


def _drain_stderr(pipe: IO[bytes] | None, sink: list[bytes]) -> None:
    """Continuously drain ffmpeg stderr so the pipe buffer never blocks."""
    if pipe is None:
        return
    try:
        while True:
            chunk = pipe.read(4096)
            if not chunk:
                break
            sink.append(chunk)
    except ValueError:
        pass


def _extract_thumbnail(mp4_path: Path, thumb_path: Path, thumb_sec: float) -> None:
    """Extract an upright PNG thumbnail at ``thumb_sec`` and ensure size < 2 MB."""
    subprocess.run(
        [
            "/usr/bin/ffmpeg",
            "-y",
            "-nostats",
            "-loglevel",
            "error",
            "-ss",
            f"{thumb_sec:.3f}",
            "-i",
            str(mp4_path),
            "-frames:v",
            "1",
            "-update",
            "1",
            str(thumb_path),
        ],
        check=True,
    )
    if thumb_path.exists() and thumb_path.stat().st_size >= 2 * 1024 * 1024:
        from PIL import Image  # type: ignore[import-not-found]

        img = Image.open(thumb_path)
        tmp = thumb_path.with_suffix(".tmp.png")
        img.save(tmp, format="PNG", optimize=True, compress_level=9)
        tmp.replace(thumb_path)


def render() -> None:
    """Stream all frames from Chromium WebGL directly into ffmpeg."""
    spec = json.loads((PKG_DIR / "motion.json").read_text(encoding="utf-8"))
    html_name = str(spec["html"])
    duration_sec = float(spec["duration_sec"])
    fps = int(spec["fps"])
    warmup = int(spec.get("warmup_frames", 3))
    audio_wav = PKG_DIR / str(spec["audio_wav"])
    output_mp4 = PKG_DIR / str(spec["wide_mp4"])
    thumb_png = PKG_DIR / str(spec["wide_thumb"])
    thumb_sec = float(spec.get("thumb_sec", 44.0))
    total_frames = int(round(duration_sec * fps))

    if not audio_wav.exists():
        raise FileNotFoundError(f"Audio WAV missing: {audio_wav}")

    ffmpeg_cmd = [
        "/usr/bin/ffmpeg",
        "-y",
        "-nostats",
        "-loglevel",
        "error",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        f"{WIDTH}x{HEIGHT}",
        "-framerate",
        str(fps),
        "-i",
        "pipe:0",
        "-i",
        str(audio_wav),
        "-shortest",
        "-t",
        f"{duration_sec:.3f}",
        "-vf",
        "vflip,setsar=1:1",
        "-c:v",
        "libx264",
        "-profile:v",
        "high",
        "-level:v",
        "5.1",
        "-crf",
        "16",
        "-preset",
        "slow",
        "-g",
        "60",
        "-keyint_min",
        "60",
        "-sc_threshold",
        "0",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-colorspace",
        "bt709",
        "-color_range",
        "tv",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        str(output_mp4),
    ]

    t0 = time.monotonic()
    ffmpeg_proc = subprocess.Popen(
        ffmpeg_cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    stderr_chunks: list[bytes] = []
    stderr_thread = threading.Thread(
        target=_drain_stderr,
        args=(ffmpeg_proc.stderr, stderr_chunks),
        daemon=True,
    )
    stderr_thread.start()

    done_event = threading.Event()
    stdin_lock = threading.Lock()
    state: dict[str, Any] = {
        "captured": 0,
        "start_ts": t0,
        "last_ts": t0,
        "status": "",
        "logs": [],
    }
    handler = functools.partial(
        _RenderHandler,
        directory=str(PKG_DIR),
        entry_html_name=html_name,
        ffmpeg_proc=ffmpeg_proc,
        stdin_lock=stdin_lock,
        done_event=done_event,
        state=state,
        total_frames=total_frames,
    )
    server = _ThreadedServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    srv_thread = threading.Thread(target=server.serve_forever, daemon=True)
    srv_thread.start()

    chrome_bin = _find_chrome()
    tmp_profile = Path(tempfile.mkdtemp(prefix="primer_render_"))
    url = (
        f"http://127.0.0.1:{port}/__render.html"
        f"?__studio_w={WIDTH}&__studio_h={HEIGHT}"
        f"&__fps={fps}&__total_frames={total_frames}&__warmup={warmup}"
    )
    chrome_cmd = [
        str(chrome_bin),
        "--headless=new",
        f"--user-data-dir={tmp_profile}",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--enable-webgl",
        "--ignore-gpu-blocklist",
        "--use-gl=angle",
        "--use-angle=gl",
        "--enable-gpu-rasterization",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        f"--window-size={WIDTH},{HEIGHT + 160}",
        url,
    ]

    chrome_proc = subprocess.Popen(
        chrome_cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    rc = -1
    try:
        while not done_event.wait(timeout=0.5):
            if chrome_proc.poll() is not None:
                break
            if time.monotonic() - state["last_ts"] > 120.0:
                raise RuntimeError("Timed out waiting for next WebGL frame (>120s)")
    finally:
        chrome_proc.terminate()
        try:
            chrome_proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            chrome_proc.kill()
        server.shutdown()
        server.server_close()
        shutil.rmtree(tmp_profile, ignore_errors=True)
        if ffmpeg_proc.stdin is not None:
            try:
                ffmpeg_proc.stdin.close()
            except OSError:
                pass
        rc = ffmpeg_proc.wait(timeout=180)
        stderr_thread.join(timeout=10)

    stderr_text = b"".join(stderr_chunks).decode("utf-8", errors="replace").strip()
    if state["status"] == "ERR" or state["captured"] < total_frames or rc != 0:
        raise RuntimeError(
            f"Render failed (captured={state['captured']}/{total_frames}, "
            f"ffmpeg_rc={rc}, logs={state['logs'][-3:]}): {stderr_text[-800:]}"
        )

    _extract_thumbnail(output_mp4, thumb_png, thumb_sec)
    elapsed = time.monotonic() - t0
    print(
        f"[primer] DONE {output_mp4} ({state['captured']} frames in {elapsed:.1f}s, "
        f"{state['captured'] / max(elapsed, 0.001):.2f} fps), thumb={thumb_png}",
        flush=True,
    )


if __name__ == "__main__":
    render()
