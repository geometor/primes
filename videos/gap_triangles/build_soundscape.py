"""Build frame-locked timeline.js and narrated 48 kHz stereo audio for PRIMER 04.

Single source of truth:
    narration.json + narration.wav -> timeline.js + motion.json + primes_gap_triangles.wav

Shares PRIMER 00–03's exact octave-folded 1760/k Hz composite chord vocabulary,
stamped across the equable (6,8,10) triangle, painted triad ribbons, and 3D simplices.
"""

from __future__ import annotations

import json
import math
import subprocess
import wave
from pathlib import Path
from typing import Any

import numpy as np

SR = 48_000
TAIL_SEC = 2.0
PKG_DIR = Path(__file__).resolve().parent


def _load_narration_48k(wav_path: Path, n_samples: int) -> np.ndarray:
    """Decode and resample ``narration.wav`` to 48 kHz mono float64."""
    proc = subprocess.run(
        [
            "/usr/bin/ffmpeg",
            "-nostats",
            "-loglevel",
            "error",
            "-i",
            str(wav_path),
            "-ar",
            str(SR),
            "-ac",
            "1",
            "-f",
            "f32le",
            "pipe:1",
        ],
        check=True,
        capture_output=True,
    )
    arr = np.frombuffer(proc.stdout, dtype="<f4").astype(np.float64)
    out = np.zeros(n_samples, dtype=np.float64)
    copy_n = min(n_samples, arr.shape[0])
    out[:copy_n] = arr[:copy_n]
    return out


def _voice_activity_env(voice: np.ndarray, win_ms: float = 80.0) -> np.ndarray:
    """Compute smooth [0, 1] voice-activity envelope for bed ducking."""
    win = max(1, int(SR * win_ms / 1000.0))
    rms = np.sqrt(np.maximum(0.0, np.convolve(voice * voice, np.ones(win) / win, mode="same")))
    peak_rms = max(float(np.percentile(rms, 95)), 1e-4)
    env = np.clip((rms - 0.06 * peak_rms) / (0.45 * peak_rms), 0.0, 1.0)
    smooth_win = max(1, int(SR * 0.14))
    return np.clip(np.convolve(env, np.ones(smooth_win) / smooth_win, mode="same") * 1.15, 0.0, 1.0)


def _fold_freq(k: int) -> float:
    """Fold ``1760 / k`` Hz into ``[110, 880]`` Hz — exact PRIMER 00–03 tuning."""
    f = 1760.0 / max(1, k)
    while f < 110.0:
        f *= 2.0
    while f > 880.0:
        f /= 2.0
    return f


def _add_tone(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    dur_sec: float,
    freq: float,
    amp: float,
    *,
    pan: float = 0.0,
    kind: str = "sine",
    decay: float = 3.8,
) -> None:
    """Stamp an enveloped harmonic tone onto the stereo buffer."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(dur_sec * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    if kind == "bell":
        sig = (
            0.56 * np.sin(2.0 * math.pi * freq * t)
            + 0.28 * np.sin(2.0 * math.pi * 2.0 * freq * t) * np.exp(-t * 3.8)
            + 0.16 * np.sin(2.0 * math.pi * 3.01 * freq * t) * np.exp(-t * 7.2)
        )
    elif kind == "crystal":
        sig = (
            0.50 * np.sin(2.0 * math.pi * freq * t)
            + 0.30 * np.sin(2.0 * math.pi * 1.5 * freq * t) * np.exp(-t * 2.1)
            + 0.20 * np.sin(2.0 * math.pi * 2.0 * freq * t) * np.exp(-t * 3.2)
        )
    else:
        sig = np.sin(2.0 * math.pi * freq * t)
    attack = np.minimum(1.0, t / 0.015)
    sig *= attack * np.exp(-t * decay) * amp
    gl = math.sqrt(max(0.0, 0.5 * (1.0 - pan)))
    gr = math.sqrt(max(0.0, 0.5 * (1.0 + pan)))
    buf_l[i0 : i0 + n] += sig * gl
    buf_r[i0 : i0 + n] += sig * gr


def _add_pad(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    end_sec: float,
    freqs: list[float],
    amp: float,
) -> None:
    """Stamp a slow breathing ambient chord across a movement."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    i1 = min(n_samples, int(round(end_sec * SR)))
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    dur = n / SR
    fade = np.minimum(1.0, t / 1.4) * np.minimum(1.0, (dur - t) / 1.6)
    lfo = 0.78 + 0.22 * np.sin(2.0 * math.pi * 0.14 * t)
    sig_l = np.zeros(n, dtype=np.float64)
    sig_r = np.zeros(n, dtype=np.float64)
    scale = amp / max(1, len(freqs))
    for idx, f in enumerate(freqs):
        det = 0.35 * ((idx % 2) * 2 - 1)
        sig_l += np.sin(2.0 * math.pi * (f - det) * t) * scale
        sig_r += np.sin(2.0 * math.pi * (f + det) * t) * scale
    buf_l[i0:i1] += sig_l * fade * lfo
    buf_r[i0:i1] += sig_r * fade * lfo


def _add_tick(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    amp: float = 0.055,
    freq: float = 1080.0,
) -> None:
    """Subtle watchmaker tick marking hinge closures and transitions."""
    _add_tone(buf_l, buf_r, start_sec, 0.045, freq, amp, kind="sine", decay=65.0)


def _write_wav_stereo(path: Path, left: np.ndarray, right: np.ndarray) -> None:
    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    gain = min(0.92 / peak, 1.0)
    inter = np.empty(left.shape[0] * 2, dtype="<i2")
    inter[0::2] = np.clip(left * gain * 32767.0, -32767, 32767).astype("<i2")
    inter[1::2] = np.clip(right * gain * 32767.0, -32767, 32767).astype("<i2")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(inter.tobytes())


def main() -> None:
    narration_json = PKG_DIR / "narration.json"
    narration_wav = PKG_DIR / "narration.wav"
    if not narration_json.exists() or not narration_wav.exists():
        raise FileNotFoundError("Run studio speak first to generate narration.json and narration.wav")

    meta: dict[str, Any] = json.loads(narration_json.read_text(encoding="utf-8"))
    segs = meta["segments"]
    if len(segs) != 6:
        raise ValueError(f"Expected 6 segments in narration.json, found {len(segs)}")

    total_voice_dur = float(meta["total_duration_sec"])
    duration = round(total_voice_dur + TAIL_SEC, 3)
    n_samples = int(round(duration * SR))

    movements = []
    for idx, seg in enumerate(segs):
        s0 = float(seg["start_sec"])
        s1 = duration if idx == len(segs) - 1 else float(seg["end_sec"])
        movements.append({"index": idx, "start": round(s0, 3), "end": round(s1, 3), "text": seg["text"]})

    voice = _load_narration_48k(narration_wav, n_samples)
    v_env = _voice_activity_env(voice)

    sfx_l = np.zeros(n_samples, dtype=np.float64)
    sfx_r = np.zeros(n_samples, dtype=np.float64)

    pad_chords = [
        [110.0, 164.81, 220.0, 261.63],
        [146.83, 196.0, 220.0, 293.66],
        [130.81, 164.81, 196.0, 246.94],
        [110.0, 164.81, 220.0, 329.63],
        [123.47, 164.81, 246.94, 329.63],
        [110.0, 164.81, 220.0, 329.63, 440.0],
    ]
    for mov, chord in zip(movements, pad_chords, strict=True):
        _add_pad(sfx_l, sfx_r, mov["start"], mov["end"], chord, amp=0.09)

    # Act 1: Lift primes & hinge first (4, 2, 4) triangle
    m0 = movements[0]
    for i, k in enumerate((2, 3, 4, 7)):
        t_ev = m0["start"] + 1.5 + (m0["end"] - m0["start"] - 4.0) * (i / 3.8)
        _add_tick(sfx_l, sfx_r, t_ev, amp=0.065, freq=960.0 + 70.0 * i)
        _add_tone(sfx_l, sfx_r, t_ev, 1.3, _fold_freq(k), 0.10, pan=-0.35 + 0.22 * i, kind="bell", decay=2.8)

    # Act 2: Golden (6, 8, 10) Pythagorean chord (2:3:4:5 harmonic echo)
    m1 = movements[1]
    sp1 = m1["end"] - m1["start"]
    for i, f in enumerate((220.0, 293.33, 366.67, 440.0)):
        _add_tone(sfx_l, sfx_r, m1["start"] + 1.4 + sp1 * (i / 4.8), 2.1, f, 0.11, pan=-0.3 + 0.2 * i, kind="crystal", decay=1.9)

    # Act 3: Composite aura chord arpeggio (1760/k divisors inside 677..701)
    m2 = movements[2]
    sp2 = m2["end"] - m2["start"]
    for i, k in enumerate((2, 3, 4, 5, 6, 8, 11, 13)):
        _add_tone(sfx_l, sfx_r, m2["start"] + 1.0 + sp2 * (i / 9.0), 1.5, _fold_freq(k), 0.085, pan=-0.45 + 0.13 * i, kind="bell", decay=2.6)

    # Act 4: Painted Triad Ribbons — crisp hinge ticks for 4x 3-4-5 then marathon sweep
    m3 = movements[3]
    sp3 = m3["end"] - m3["start"]
    for i in range(5):
        t_ev = m3["start"] + 1.2 + sp3 * 0.42 * (i / 4.5)
        _add_tick(sfx_l, sfx_r, t_ev, amp=0.07, freq=880.0 + 110.0 * i)
        _add_tone(sfx_l, sfx_r, t_ev, 1.4, _fold_freq(3 + i), 0.10, pan=-0.4 + 0.2 * i, kind="crystal", decay=2.2)
    for i in range(8):
        t_ev = m3["start"] + sp3 * 0.56 + sp3 * 0.36 * (i / 8.0)
        _add_tick(sfx_l, sfx_r, t_ev, amp=0.05, freq=1040.0 + 40.0 * (i % 4))

    # Act 5: 3D Cayley-Menger Tetrahedra reveal
    m4 = movements[4]
    sp4 = m4["end"] - m4["start"]
    _add_tone(sfx_l, sfx_r, m4["start"] + 1.4, 2.4, 220.0, 0.11, pan=-0.35, kind="bell", decay=1.7)
    _add_tone(sfx_l, sfx_r, m4["start"] + sp4 * 0.38, 2.8, 329.63, 0.12, pan=0.35, kind="crystal", decay=1.4)
    _add_tone(sfx_l, sfx_r, m4["start"] + sp4 * 0.72, 2.4, 440.0, 0.11, pan=0.0, kind="crystal", decay=1.5)

    # Act 6: Primorial obstruction ladder -> circumpunct bell resolve
    m5 = movements[5]
    end_bell = max(m5["start"], duration - 3.6)
    _add_tone(sfx_l, sfx_r, m5["start"] + 1.5, 1.8, _fold_freq(6), 0.095, pan=-0.35, kind="bell", decay=2.1)
    _add_tone(sfx_l, sfx_r, m5["start"] + (m5["end"] - m5["start"]) * 0.32, 1.8, _fold_freq(30), 0.095, pan=0.0, kind="bell", decay=2.1)
    _add_tone(sfx_l, sfx_r, m5["start"] + (m5["end"] - m5["start"]) * 0.55, 2.0, _fold_freq(210), 0.095, pan=0.35, kind="bell", decay=1.9)
    _add_tone(sfx_l, sfx_r, end_bell, 3.4, 220.0, 0.16, pan=0.0, kind="bell", decay=1.0)
    _add_tone(sfx_l, sfx_r, end_bell, 3.4, 440.0, 0.09, pan=0.0, kind="sine", decay=1.3)

    duck = 1.0 - 0.52 * v_env
    mix_l = voice * 0.92 + sfx_l * duck
    mix_r = voice * 0.92 + sfx_r * duck

    out_wav = PKG_DIR / "primes_gap_triangles.wav"
    _write_wav_stereo(out_wav, mix_l, mix_r)

    timeline = {
        "title": "PRIMER 04 · PRIME-GAP TRIANGLES & 3D SIMPLICES",
        "duration": duration,
        "movements": movements,
        "cues": [m["start"] for m in movements],
    }
    (PKG_DIR / "timeline.js").write_text(
        "window.GEOMETOR_TIMELINE = " + json.dumps(timeline, indent=2) + ";\n",
        encoding="utf-8",
    )

    m3 = movements[3]
    motion = {
        "title": "PRIMER 04 · PRIME-GAP TRIANGLES & 3D SIMPLICES",
        "fps": 30,
        "duration_sec": duration,
        "entry_html": "primer.html",
        "audio_wav": "primes_gap_triangles.wav",
        "wide_mp4": "primes_gap_triangles_qhd.mp4",
        "wide_thumb": "primes_gap_triangles_thumb.png",
        "thumb_sec": round(m3["start"] + (m3["end"] - m3["start"]) * 0.42, 2),
        "warmup_frames": 3,
    }
    (PKG_DIR / "motion.json").write_text(json.dumps(motion, indent=2) + "\n", encoding="utf-8")
    print(f"[soundscape] duration={duration:.3f}s -> {out_wav.name}, timeline.js, motion.json", flush=True)


if __name__ == "__main__":
    main()
