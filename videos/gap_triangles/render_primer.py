"""Deadlock-proof QHD WebGL frame streamer & diagnostic still tool for PRIMER 04.

Usage:
    python3 render_primer.py --test-frames   # capture 6 diagnostic stills into test_frames/
    python3 render_primer.py                 # full 2560x1440 @ 30fps broadcast render
"""

from __future__ import annotations

import argparse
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


def _find_chrome() -> Path:
    preferred = Path("/home/phi/.cache/ms-playwright/chromium-1134/chrome-linux/chrome")
    if preferred.exists():
        return preferred
    matches = sorted(glob.glob("/home/phi/.cache/ms-playwright/chromium-*/chrome-linux/chrome"))
    if matches:
        return Path(matches[-1])
    raise FileNotFoundError("Playwright Chromium binary not found under ~/.cache/ms-playwright")


CAPTURE_DRIVER_JS = r"""
<script>
(async () => {
  const params = new URLSearchParams(window.location.search);
  const fps = parseInt(params.get("__fps") || "30", 10);
  const totalFrames = parseInt(params.get("__total_frames") || "1800", 10);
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
    const dur = totalFrames / fps;
    for (let i = 0; i < warmup; i++) {
      window.__studioStep(0, 0, dur, W, H);
      gl.finish();
    }
    const frameBuf = new Uint8Array(W * H * 4);
    for (let idx = 0; idx < totalFrames; idx++) {
      window.__studioStep(idx, idx / fps, dur, W, H);
      gl.finish();
      gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, frameBuf);
      const res = await fetch(`/__frame/${idx}`, { method: "POST", body: frameBuf });
      if (!res.ok) throw new Error(`Frame ${idx} upload failed: HTTP ${res.status}`);
    }
    await fetch("/__done", { method: "POST", body: "OK" });
  } catch (err) {
    await postLog("ERROR: " + (err && err.stack ? err.stack : String(err)));
    await fetch("/__done", { method: "POST", body: "ERR" });
  }
})();
</script>
"""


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
            body = orig.replace("</body>", f"{CAPTURE_DRIVER_JS}\n</body>", 1).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", "0"))
        data = self.rfile.read(length) if length > 0 else b""
        if self.path.startswith("/__frame/"):
            with self._stdin_lock:
                if self._ffmpeg_proc.stdin is None:
                    self.send_response(500)
                    self.end_headers()
                    return
                self._ffmpeg_proc.stdin.write(data)
            self._state["captured"] += 1
            now = time.monotonic()
            self._state["last_ts"] = now
            cap = self._state["captured"]
            if cap % 300 == 0 or cap == self._total_frames:
                el = now - self._state["start_ts"]
                print(
                    f"[primer04] frame {cap}/{self._total_frames} ({el:.1f}s, {cap/max(el,0.001):.1f} fps)",
                    flush=True,
                )
            self._ok()
            return
        if self.path == "/__log":
            msg = data.decode("utf-8", errors="replace").strip()
            self._state["logs"].append(msg)
            print(f"[primer04] JS: {msg}", flush=True)
            self._ok()
            return
        if self.path == "/__done":
            self._state["status"] = data.decode("utf-8", errors="replace").strip()
            self._ok()
            self._done_event.set()
            return
        self.send_response(404)
        self.end_headers()

    def _ok(self) -> None:
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"OK")


def _drain_stderr(stream: IO[bytes] | None, sink: list[bytes]) -> None:
    if stream is None:
        return
    while True:
        chunk = stream.read(4096)
        if not chunk:
            break
        sink.append(chunk)


def _extract_thumbnail(mp4_path: Path, thumb_png: Path, sec: float) -> None:
    subprocess.run(
        [
            "/usr/bin/ffmpeg",
            "-y",
            "-nostats",
            "-loglevel",
            "error",
            "-ss",
            f"{sec:.2f}",
            "-i",
            str(mp4_path),
            "-frames:v",
            "1",
            str(thumb_png),
        ],
        check=True,
    )


def capture_test_frames() -> None:
    tl_text = (PKG_DIR / "timeline.js").read_text(encoding="utf-8")
    tl_json = json.loads(tl_text.split("=", 1)[1].strip().rstrip(";"))
    movs = tl_json["movements"]
    names = [
        "01_point_to_triangle",
        "02_equable_345",
        "03_spectral_aura",
        "04_painted_ribbons",
        "05_3d_simplices",
        "06_primorial_ladder",
    ]
    fracs = [0.62, 0.72, 0.68, 0.42, 0.86, 0.52]
    out_dir = PKG_DIR / "test_frames"
    out_dir.mkdir(parents=True, exist_ok=True)
    chrome = _find_chrome()

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(PKG_DIR))
    server = _ThreadedServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for name, mov, frac in zip(names, movs, fracs, strict=True):
            t_sec = mov["start"] + (mov["end"] - mov["start"]) * frac
            out_png = out_dir / f"{name}.png"
            tmp_profile = Path(tempfile.mkdtemp(prefix="p04_still_"))
            try:
                cmd = [
                    str(chrome),
                    "--headless=new",
                    f"--user-data-dir={tmp_profile}",
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                    "--enable-webgl",
                    "--ignore-gpu-blocklist",
                    "--use-gl=angle",
                    "--use-angle=gl",
                    "--hide-scrollbars",
                    "--force-device-scale-factor=1",
                    "--window-size=1280,720",
                    "--virtual-time-budget=1200",
                    f"--screenshot={out_png}",
                    f"http://127.0.0.1:{port}/primer.html?w=1280&h=720&t={t_sec:.2f}",
                ]
                res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                if res.returncode != 0:
                    raise RuntimeError(f"Still {name} failed: {res.stderr[:400]}")
                print(f"[primer04] saved {out_png.name} (t={t_sec:.2f}s)", flush=True)
            finally:
                shutil.rmtree(tmp_profile, ignore_errors=True)
    finally:
        server.shutdown()
        server.server_close()


def render_full() -> None:
    spec = json.loads((PKG_DIR / "motion.json").read_text(encoding="utf-8"))
    fps = int(spec["fps"])
    duration_sec = float(spec["duration_sec"])
    warmup = int(spec.get("warmup_frames", 3))
    html_name = str(spec["entry_html"])
    audio_wav = PKG_DIR / str(spec["audio_wav"])
    output_mp4 = PKG_DIR / str(spec["wide_mp4"])
    thumb_png = PKG_DIR / str(spec["wide_thumb"])
    thumb_sec = float(spec.get("thumb_sec", 90.0))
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
        "vflip,setsar=1:1,format=yuv420p",
        "-vsync",
        "cfr",
        "-r",
        str(fps),
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-profile:v",
        "high",
        "-level:v",
        "5.1",
        "-crf",
        "18",
        "-maxrate",
        "16M",
        "-bufsize",
        "32M",
        "-g",
        "60",
        "-keyint_min",
        "60",
        "-sc_threshold",
        "0",
        "-bf",
        "2",
        "-flags",
        "+cgop",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_range",
        "tv",
        "-c:a",
        "aac",
        "-ar",
        "48000",
        "-ac",
        "2",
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
    stderr_thread = threading.Thread(target=_drain_stderr, args=(ffmpeg_proc.stderr, stderr_chunks), daemon=True)
    stderr_thread.start()

    done_event = threading.Event()
    stdin_lock = threading.Lock()
    state: dict[str, Any] = {"captured": 0, "start_ts": t0, "last_ts": t0, "status": "", "logs": []}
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
    threading.Thread(target=server.serve_forever, daemon=True).start()

    tmp_profile = Path(tempfile.mkdtemp(prefix="p04_render_"))
    url = (
        f"http://127.0.0.1:{port}/__render.html"
        f"?__studio_w={WIDTH}&__studio_h={HEIGHT}"
        f"&__fps={fps}&__total_frames={total_frames}&__warmup={warmup}"
    )
    chrome_proc = subprocess.Popen(
        [
            str(_find_chrome()),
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
        ],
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
            f"Render failed: status={state['status']} captured={state['captured']}/{total_frames} rc={rc}\n"
            f"logs={state['logs']}\nffmpeg={stderr_text[:600]}"
        )
    _extract_thumbnail(output_mp4, thumb_png, thumb_sec)
    el = time.monotonic() - t0
    print(
        f"[primer04] DONE in {el:.1f}s -> {output_mp4.name} ({output_mp4.stat().st_size / 1e6:.2f} MB), "
        f"{thumb_png.name} ({thumb_png.stat().st_size / 1024:.1f} KB)",
        flush=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--test-frames", action="store_true", help="Capture 6 diagnostic PNG stills")
    args = parser.parse_args()
    if args.test_frames:
        capture_test_frames()
    else:
        render_full()


if __name__ == "__main__":
    main()
