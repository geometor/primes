"""Synthesize the 110-second 48 kHz stereo machine soundscape for THE PRIME MECHANISM (v2).

Pure ``numpy`` + stdlib ``wave`` procedural synthesis matching each movement's
exact mechanical timbre and timestamps in ``mechanism.html``:
  - I    (00–14s): Eratosthenes woodblock strikes + One Ring water pulses
  - II   (14–28s): Brass watch escapements + Ford water drops -> 12 clunk -> 13 bell
  - III  (28–42s): Quantum Butterfly Harper bell chords splitting into q partials
  - IV   (42–58s): Plucked parabola harp chords + river hush plateaus on 113 & 127
  - V    (58–72s): Gyroscopic hum + Mertens balance pendulum ticks
  - VI   (72–88s): Pulsar arpeggio across coprime galaxy arms + phase-lock swells
  - VII  (88–102s): Primorial gear ratchets (6 -> 30 -> 210) + caustic organ drone
  - VIII (102–110s): Six-voice unison lock -> 528 Hz circumpunct decay
"""

from __future__ import annotations

import math
import wave
from pathlib import Path

import numpy as np

SR = 48_000
DURATION = 110.0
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
    decay: float = 4.5,
) -> None:
    """Stamp a single enveloped harmonic note onto the stereo master buffer."""
    i0 = max(0, int(start_sec * SR))
    n = min(N_SAMPLES - i0, int(dur_sec * SR))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    if kind == "sine":
        sig = np.sin(2.0 * np.pi * freq * t)
    elif kind == "bell":
        sig = (
            np.sin(2.0 * np.pi * freq * t)
            + 0.42 * np.sin(2.0 * np.pi * freq * 2.0 * t)
            + 0.16 * np.sin(2.0 * np.pi * freq * 3.01 * t)
        )
    elif kind == "harp":
        sig = (
            np.sin(2.0 * np.pi * freq * t)
            + 0.50 * np.sin(2.0 * np.pi * freq * 2.0 * t) * np.exp(-2.2 * t)
            + 0.25 * np.sin(2.0 * np.pi * freq * 3.0 * t) * np.exp(-4.0 * t)
        )
    else:  # triangle / brass tick
        sig = (2.0 / np.pi) * np.arcsin(np.sin(2.0 * np.pi * freq * t))

    env = np.minimum(1.0, t / 0.008) * np.exp(-decay * t)
    env *= np.minimum(1.0, (dur_sec - t) / 0.025)
    sig *= amp * env
    gl = math.sqrt(0.5 * (1.0 - pan))
    gr = math.sqrt(0.5 * (1.0 + pan))
    buf_l[i0 : i0 + n] += sig * gl
    buf_r[i0 : i0 + n] += sig * gr


def _add_click(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    freq: float,
    amp: float,
    pan: float = 0.0,
) -> None:
    """Short percussive woodblock / escapement / gear-ratchet tick."""
    _add_tone(
        buf_l,
        buf_r,
        start_sec,
        0.065,
        freq,
        amp,
        pan=pan,
        kind="tri",
        decay=48.0,
    )


def _add_drone(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    end_sec: float,
    freqs: list[tuple[float, float]],
    amp: float,
    *,
    fade: float = 1.2,
) -> None:
    """Soft stereo harmonic bed across a movement."""
    i0 = max(0, int(start_sec * SR))
    i1 = min(N_SAMPLES, int(end_sec * SR))
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    dur = end_sec - start_sec
    env = np.minimum(1.0, t / fade) * np.minimum(1.0, (dur - t) / fade)
    sig_l = np.zeros(n, dtype=np.float64)
    sig_r = np.zeros(n, dtype=np.float64)
    for idx, (f, w) in enumerate(freqs):
        det = 0.35 if idx % 2 == 0 else -0.35
        sig_l += w * np.sin(2.0 * np.pi * (f + det) * t)
        sig_r += w * np.sin(2.0 * np.pi * (f - det) * t)
    buf_l[i0:i1] += sig_l * env * amp
    buf_r[i0:i1] += sig_r * env * amp


def build_soundscape(out_wav: Path) -> Path:
    """Render the full 96-second machine soundscape to a 48 kHz 16-bit stereo WAV."""
    rng = np.random.default_rng(113)
    left = np.zeros(N_SAMPLES, dtype=np.float64)
    right = np.zeros(N_SAMPLES, dtype=np.float64)

    # Subtle room-tone bed across entire film
    _add_drone(left, right, 0.0, 110.0, [(66.0, 0.6), (132.0, 0.25)], 0.055, fade=2.5)

    # --- Movement I (0–14s): Eratosthenes woodblock + One Ring water pulses ---
    for i, n in enumerate(range(2, 12)):
        ts = i * 0.72 + 0.15
        is_p = n in (2, 3, 5, 7, 11)
        if is_p:
            _add_tone(
                left,
                right,
                ts,
                0.65,
                528.0 if n == 11 else 264.0 * (1 + i * 0.04),
                0.16,
                kind="bell",
                pan=-0.25,
            )
        else:
            _add_click(left, right, ts, 420.0, 0.18, pan=-0.35)
            _add_tone(left, right, ts, 0.28, 110.0, 0.16, pan=0.25, decay=11.0)
    # Composite 12 collision at t=10.0s (2 & 3 crash!)
    _add_tone(left, right, 10.0, 1.0, 132.0, 0.28, pan=0.1, kind="tri", decay=4.0)
    _add_tone(left, right, 10.0, 1.0, 198.0, 0.22, pan=-0.1, kind="tri", decay=4.5)
    _add_tone(left, right, 10.05, 0.75, 293.66, 0.14, pan=0.3, kind="sine", decay=5.5)
    # Prime 13 stillness chime at t=12.6s
    _add_tone(left, right, 12.6, 2.0, 528.0, 0.24, pan=0.0, kind="bell", decay=2.2)

    # --- Movement II (14–28s): Brass watch escapement + Ford water drops ---
    for k in range(36):
        ts = 14.2 + k * 0.34
        _add_click(left, right, ts, 1480.0 + (k % 4) * 180.0, 0.085, pan=-0.4 + 0.8 * (k % 5) / 4.0)
    # Crash at t=12 (14 + 0.25*14 = 17.5s)
    _add_tone(left, right, 17.5, 0.9, 98.0, 0.24, kind="tri", decay=5.0)
    _add_tone(left, right, 17.5, 0.8, 146.8, 0.16, kind="tri", decay=5.5)
    # Prime 13 emerald bell (14 + 0.72*14 = 24.08s)
    _add_tone(left, right, 24.1, 3.0, 528.0, 0.24, kind="bell", decay=1.8)
    _add_tone(left, right, 24.1, 3.0, 792.0, 0.12, kind="sine", decay=2.2)

    # --- Movement III (28–42s): Quantum Butterfly Harper bell chords + Farey ticks ---
    flux_qs = (4, 3, 5, 2, 5, 3, 4)
    for mi, q_val in enumerate(flux_qs):
        ts = 28.4 + mi * 1.95
        _add_click(left, right, ts, 1600.0 + q_val * 120.0, 0.075, pan=-0.4 + mi * 0.13)
        base_f = 264.0 if q_val % 2 == 1 else 330.0
        for b in range(q_val):
            ratio = 1.0 + (b / max(1, q_val - 1)) * 1.0
            _add_tone(
                left,
                right,
                ts + b * 0.05,
                1.5,
                base_f * ratio,
                0.10 / math.sqrt(q_val),
                kind="bell",
                pan=-0.5 + b / max(1, q_val - 1),
                decay=2.8,
            )
    _add_drone(
        left, right, 28.0, 42.0, [(132.0, 0.4), (264.0, 0.25), (396.0, 0.20)], 0.065, fade=1.4
    )

    # --- Movement IV (42–58s): Plucked parabola harp + river hush plateaus ---
    odd_beats = [113, 115, 117, 119, 121, 123, 125, 127]
    harp_scale = [196.0, 220.0, 261.63, 293.66, 329.63, 392.0]
    for bi, n in enumerate(odd_beats):
        ts = 42.0 + bi * 2.0
        if n in (113, 127):
            _add_tone(left, right, ts, 1.9, 528.0, 0.20, kind="bell", decay=2.0)
            _add_tone(left, right, ts, 1.8, 264.0, 0.14, kind="harp", decay=2.4)
        elif n == 121:
            _add_tone(left, right, ts, 1.5, 220.0, 0.22, kind="harp", decay=2.6)
            _add_tone(left, right, ts + 0.08, 1.4, 330.0, 0.16, kind="harp", decay=2.8)
        else:
            for j in range(3):
                f = harp_scale[(bi + j) % len(harp_scale)]
                _add_tone(
                    left,
                    right,
                    ts + j * 0.08,
                    0.9,
                    f,
                    0.14,
                    kind="harp",
                    pan=-0.4 + j * 0.4,
                    decay=3.8,
                )
            _add_click(left, right, ts, 720.0, 0.10, pan=0.35)
    # Filtered river-rush shimmer during composite intervals
    i0, i1 = int(42.0 * SR), int(58.0 * SR)
    noise = rng.normal(0.0, 0.025, i1 - i0)
    kernel = np.ones(48) / 48.0
    smooth = np.convolve(noise, kernel, mode="same")
    t_m3 = np.arange(i1 - i0, dtype=np.float64) / SR
    rush_env = 0.55 + 0.45 * np.sin(2.0 * np.pi * 0.25 * t_m3)
    left[i0:i1] += smooth * rush_env
    right[i0:i1] += np.roll(smooth, 120) * rush_env

    # --- Movement V (58–72s): Gyroscopic hum + balance pendulum ticks ---
    _add_drone(
        left, right, 58.0, 72.0, [(110.0, 0.7), (165.0, 0.42), (220.0, 0.18)], 0.11, fade=1.5
    )
    for k in range(28):
        ts = 58.2 + k * 0.48
        _add_click(
            left,
            right,
            ts,
            640.0 if k % 2 == 0 else 860.0,
            0.09,
            pan=-0.35 if k % 2 == 0 else 0.35,
        )

    # --- Movement VI (72–88s): Pulsar arpeggio + golden phase-lock swell ---
    arp = [264.0, 330.0, 396.0, 528.0, 660.0, 792.0]
    for k in range(64):
        ts = 72.1 + k * 0.24
        f = arp[k % len(arp)] * (1.0 if k % 8 != 7 else 1.5)
        _add_tone(
            left,
            right,
            ts,
            0.38,
            f,
            0.085,
            kind="sine",
            pan=math.sin(k * 0.45) * 0.65,
            decay=7.5,
        )
    _add_drone(
        left, right, 82.0, 88.0, [(264.0, 0.5), (396.0, 0.35), (528.0, 0.28)], 0.08, fade=2.0
    )

    # --- Movement VII (88–102s): Primorial gear ratchets + caustic organ drone ---
    for ts_base, count, freq in ((88.3, 6, 980.0), (90.7, 12, 1240.0), (93.4, 24, 1520.0)):
        for j in range(count):
            _add_click(left, right, ts_base + j * (1.9 / count), freq, 0.095, pan=-0.45)
    _add_drone(
        left,
        right,
        88.5,
        102.0,
        [(132.0, 0.65), (198.0, 0.45), (264.0, 0.38), (396.0, 0.28), (528.0, 0.16)],
        0.13,
        fade=2.2,
    )
    # Brief tension dissonance during N=114 composite fracture (97.5–99.2s)
    _add_drone(left, right, 97.5, 99.2, [(140.0, 0.4), (205.0, 0.3)], 0.08, fade=0.35)

    # --- Movement VIII (102–110s): Six-voice unison lock -> circumpunct stillness ---
    for bi, n in enumerate((113, 115, 121, 127)):
        ts = 102.1 + bi * 1.4
        if n in (113, 127):
            _add_tone(left, right, ts, 2.2, 264.0, 0.15, kind="harp", decay=1.8)
            _add_tone(left, right, ts, 2.4, 528.0, 0.22, kind="bell", decay=1.5)
            _add_tone(left, right, ts, 2.2, 792.0, 0.11, kind="sine", decay=1.9)
        else:
            _add_tone(left, right, ts, 0.8, 198.0, 0.15, kind="tri", decay=4.5)
    # Final glowing circumpunct chord decay
    _add_drone(
        left, right, 107.4, 110.0, [(264.0, 0.6), (396.0, 0.35), (528.0, 0.42)], 0.16, fade=1.2
    )

    # Normalize cleanly to -1.5 dBFS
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
    dest = Path(__file__).resolve().parent / "primes_mechanism.wav"
    build_soundscape(dest)
    print(f"Synthesized {dest} ({DURATION:.1f}s @ {SR} Hz stereo)")
