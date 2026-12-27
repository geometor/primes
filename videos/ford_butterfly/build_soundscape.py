"""Synthesize the 72-second 48 kHz stereo soundscape for PRIMER 01 · FORD & BUTTERFLY.

Pure ``numpy`` + stdlib ``wave`` procedural synthesis locked to ``primer.html``:
  - I   (00–12s): Farey mediant brass watch ticks + rising Ford tangency bells
  - II  (12–24s): Prime Comb (11 emerald chime -> 12 rose eclipse -> 13 emerald bell)
  - III (24–36s): Water drops shimmer + Harper 4sin² breathing harmonic drone
  - IV  (36–50s): Hofstadter Butterfly crystalline band-splitting chimes (F_36)
  - V   (50–62s): Apollonian & Poincaré conformal resonance swell
  - VI  (62–72s): Quantum repulsion lock -> 528 Hz circumpunct decay
"""

from __future__ import annotations

import math
import wave
from pathlib import Path

import numpy as np

SR = 48_000
DURATION = 72.0
N_SAMPLES = int(SR * DURATION)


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
    decay: float = 4.2,
) -> None:
    """Stamp an enveloped harmonic tone onto the stereo buffer."""
    i0 = max(0, int(start_sec * SR))
    n = min(N_SAMPLES - i0, int(dur_sec * SR))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    if kind == "sine":
        sig = np.sin(2.0 * math.pi * freq * t)
    elif kind == "bell":
        sig = (
            0.56 * np.sin(2.0 * math.pi * freq * t)
            + 0.28 * np.sin(2.0 * math.pi * 2.0 * freq * t) * np.exp(-t * 3.8)
            + 0.16 * np.sin(2.0 * math.pi * 3.01 * freq * t) * np.exp(-t * 7.2)
        )
    elif kind == "harp":
        sig = (
            0.60 * np.sin(2.0 * math.pi * freq * t)
            + 0.26 * np.sin(2.0 * math.pi * 2.0 * freq * t) * np.exp(-t * 4.5)
            + 0.14 * np.sin(2.0 * math.pi * 3.0 * freq * t) * np.exp(-t * 8.0)
        )
    else:
        sig = (2.0 / math.pi) * np.arcsin(np.sin(2.0 * math.pi * freq * t))

    env = np.minimum(1.0, t / 0.008) * np.exp(-t * decay)
    gain_l = math.sqrt(0.5 * (1.0 - max(-1.0, min(1.0, pan))))
    gain_r = math.sqrt(0.5 * (1.0 + max(-1.0, min(1.0, pan))))
    buf_l[i0 : i0 + n] += sig * env * amp * gain_l
    buf_r[i0 : i0 + n] += sig * env * amp * gain_r


def _add_click(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    freq: float,
    amp: float,
    *,
    pan: float = 0.0,
) -> None:
    """Stamp a crisp brass escapement tick."""
    i0 = max(0, int(start_sec * SR))
    n = min(N_SAMPLES - i0, int(0.042 * SR))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * freq * t) * np.exp(-t * 95.0)
    gain_l = math.sqrt(0.5 * (1.0 - max(-1.0, min(1.0, pan))))
    gain_r = math.sqrt(0.5 * (1.0 + max(-1.0, min(1.0, pan))))
    buf_l[i0 : i0 + n] += sig * amp * gain_l
    buf_r[i0 : i0 + n] += sig * amp * gain_r


def _add_drone(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    end_sec: float,
    freqs: list[tuple[float, float]],
    amp: float,
    *,
    fade: float = 1.6,
) -> None:
    """Add a slow harmonic chord bed across ``[start_sec, end_sec]``."""
    i0 = max(0, int(start_sec * SR))
    i1 = min(N_SAMPLES, int(end_sec * SR))
    if i1 <= i0:
        return
    t = np.arange(i1 - i0, dtype=np.float64) / SR
    dur = (i1 - i0) / SR
    env = np.minimum(1.0, t / max(0.05, fade)) * np.minimum(1.0, (dur - t) / max(0.05, fade))
    sig_l = np.zeros_like(t)
    sig_r = np.zeros_like(t)
    for idx, (f, w) in enumerate(freqs):
        det = 0.25 if idx % 2 == 0 else -0.25
        sig_l += w * np.sin(2.0 * math.pi * (f - det) * t)
        sig_r += w * np.sin(2.0 * math.pi * (f + det) * t)
    buf_l[i0:i1] += sig_l * env * amp
    buf_r[i0:i1] += sig_r * env * amp


def build_soundscape(out_wav: Path) -> Path:
    """Synthesize and normalize ``primes_ford_butterfly.wav`` to -1.5 dBFS."""
    left = np.zeros(N_SAMPLES, dtype=np.float64)
    right = np.zeros(N_SAMPLES, dtype=np.float64)

    # Room tone across entire primer
    _add_drone(left, right, 0.0, DURATION, [(66.0, 0.6), (132.0, 0.25)], 0.055, fade=2.0)

    # --- Movement I (0–12s): Farey Mediant construction F_1 -> F_8 ---
    for q in range(1, 9):
        ts = 0.6 + (q - 1) * 1.38
        _add_click(left, right, ts, 900.0 + q * 110.0, 0.11, pan=-0.5 + (q - 1) / 7.0)
        _add_tone(
            left,
            right,
            ts + 0.04,
            1.4,
            198.0 * (1.0 + q * 0.125),
            0.13,
            kind="harp",
            pan=-0.35 + (q - 1) / 10.0,
            decay=3.2,
        )

    # --- Movement II (12–24s): Prime Comb 11 -> 12 (eclipse) -> 13 ---
    _add_tone(left, right, 12.4, 2.8, 528.0, 0.20, kind="bell", decay=1.8)
    _add_tone(left, right, 12.4, 2.6, 264.0, 0.14, kind="harp", decay=2.0)
    # Composite 12 eclipse dissonance at 16.4s
    for f, p in ((132.0, -0.3), (198.0, 0.3), (146.8, 0.0)):
        _add_tone(left, right, 16.4, 1.8, f, 0.19, kind="tri", pan=p, decay=3.2)
    for k in range(7):
        _add_click(left, right, 16.4 + k * 0.14, 540.0 + k * 40.0, 0.09, pan=-0.4 + k * 0.13)
    # Prime 13 unbroken emerald chime at 20.4s
    _add_tone(left, right, 20.4, 3.2, 528.0, 0.23, kind="bell", decay=1.6)
    _add_tone(left, right, 20.4, 3.0, 792.0, 0.12, kind="sine", decay=2.0)

    # --- Movement III (24–36s): Water drops & Harper 4sin² wave breathing ---
    _add_drone(
        left, right, 24.0, 36.0, [(132.0, 0.55), (198.0, 0.35), (264.0, 0.25)], 0.09, fade=1.5
    )
    for k in range(32):
        ts = 24.2 + k * 0.35
        f = 330.0 + 220.0 * (0.5 + 0.5 * math.sin(k * 0.55))
        _add_tone(
            left, right, ts, 0.45, f, 0.085, kind="sine", pan=math.sin(k * 0.4) * 0.6, decay=6.5
        )

    # --- Movement IV (36–50s): Hofstadter Butterfly F_36 band-splitting bells ---
    for mi, q_val in enumerate((4, 3, 5, 2, 5, 3, 4)):
        ts = 36.4 + mi * 1.92
        _add_click(left, right, ts, 1520.0 + q_val * 140.0, 0.08, pan=-0.45 + mi * 0.15)
        base_f = 264.0 if q_val % 2 == 1 else 330.0
        for b in range(q_val):
            ratio = 1.0 + (b / max(1, q_val - 1)) * 1.0
            _add_tone(
                left,
                right,
                ts + b * 0.055,
                1.8,
                base_f * ratio,
                0.12 / math.sqrt(q_val),
                kind="bell",
                pan=-0.5 + b / max(1, q_val - 1),
                decay=2.5,
            )
    _add_drone(
        left, right, 36.0, 50.0, [(132.0, 0.45), (264.0, 0.28), (396.0, 0.22)], 0.07, fade=1.4
    )

    # --- Movement V (50–62s): Apollonian & Poincaré conformal resonance ---
    _add_drone(
        left,
        right,
        50.0,
        62.0,
        [(110.0, 0.60), (165.0, 0.42), (220.0, 0.28), (330.0, 0.20)],
        0.10,
        fade=1.6,
    )
    for k in range(18):
        ts = 50.4 + k * 0.62
        _add_tone(
            left,
            right,
            ts,
            1.1,
            264.0 * (1.0 + (k % 5) * 0.25),
            0.09,
            kind="harp",
            pan=-0.5 + (k % 6) * 0.2,
            decay=3.6,
        )

    # --- Movement VI (62–72s): Quantum repulsion lock -> circumpunct decay ---
    for bi, f in enumerate((264.0, 330.0, 396.0, 528.0)):
        _add_tone(left, right, 62.4 + bi * 1.25, 2.4, f, 0.13, kind="bell", decay=2.0)
    _add_drone(
        left, right, 68.0, 72.0, [(264.0, 0.60), (396.0, 0.36), (528.0, 0.45)], 0.16, fade=1.2
    )

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-9)
    scale = (10.0 ** (-1.5 / 20.0)) / peak
    stereo = np.stack([left * scale, right * scale], axis=1)
    pcm = np.clip(stereo * 32767.0, -32768.0, 32767.0).astype("<i2")

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    return out_wav


if __name__ == "__main__":
    dest = Path(__file__).resolve().parent / "primes_ford_butterfly.wav"
    build_soundscape(dest)
    print(f"Synthesized {dest} ({DURATION:.1f}s @ {SR} Hz stereo)")
