"""Build frame-locked timeline.js and 48 kHz stereo audio for PRIMER 00 · THE ONE RING.

Single source of truth:
    narration.json + narration.wav -> timeline.js + motion.json + primes_one_ring.wav

Acoustic grammar matches the original interactive One Ring instrument:
  - Light watchmaker metronome tick on every integer beat (1..60) + 3-tick count-in
  - Soft woody finger-tap ONLY on prime beats (pure harmonic silence!)
  - Whisper-soft 1760 Hz rim-reflection ping on early tutorial bounces (k = 2, 3, 5)
  - Octave-folded subharmonic bell chords (1760 / k folded into [110, 880] Hz)
    on every composite return beat, matching returning prime divisors k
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
COUNT_IN_SEC = 2.4
INTERLUDE_SEC = 22.0
TAIL_SEC = 2.0
PKG_DIR = Path(__file__).resolve().parent


def _is_prime(n: int) -> bool:
    """Return True if ``n`` is prime."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def _prime_divisors(n: int) -> list[int]:
    """Return sorted distinct prime divisors ``k < n`` of composite ``n``."""
    out: list[int] = []
    if n < 2 or _is_prime(n):
        return out
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            out.append(d)
            while x % d == 0:
                x //= d
        d += 1 if d == 2 else 2
    if x > 1 and x < n:
        out.append(x)
    return out


def _fold_freq(k: int) -> float:
    """Fold ``1760 / k`` Hz into ``[110, 880]`` Hz by powers of two."""
    f = 1760.0 / max(1, k)
    while f < 110.0:
        f *= 2.0
    while f > 880.0:
        f /= 2.0
    return f


def _load_narration_48k(wav_path: Path) -> np.ndarray:
    """Decode and resample ``narration.wav`` (24 kHz mono) to 48 kHz float64."""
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
    return np.frombuffer(proc.stdout, dtype="<f4").astype(np.float64)


def _voice_activity_env(voice: np.ndarray, win_ms: float = 80.0) -> np.ndarray:
    """Compute a smooth [0, 1] voice-activity envelope for clean bed ducking."""
    win = max(1, int(SR * win_ms / 1000.0))
    rms = np.sqrt(np.maximum(0.0, np.convolve(voice * voice, np.ones(win) / win, mode="same")))
    peak_rms = max(float(np.percentile(rms, 95)), 1e-4)
    env = np.clip((rms - 0.06 * peak_rms) / (0.45 * peak_rms), 0.0, 1.0)
    smooth_win = max(1, int(SR * 0.14))
    return np.clip(np.convolve(env, np.ones(smooth_win) / smooth_win, mode="same") * 1.15, 0.0, 1.0)


def _add_tick(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    freq: float,
    amp: float,
    pan: float = 0.0,
) -> None:
    """Stamp a crisp watchmaker metronome tick."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(0.032 * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * freq * t) * np.exp(-t * 75.0)
    p = max(-1.0, min(1.0, pan))
    buf_l[i0 : i0 + n] += sig * amp * math.sqrt(0.5 * (1.0 - p))
    buf_r[i0 : i0 + n] += sig * amp * math.sqrt(0.5 * (1.0 + p))


def _add_tap(buf_l: np.ndarray, buf_r: np.ndarray, start_sec: float, amp: float) -> None:
    """Stamp a warm woody finger-on-water prime launch tap (no bell tone)."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(0.11 * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * 190.0 * t) * np.minimum(1.0, t / 0.005) * np.exp(-t * 28.0)
    gain = amp * math.sqrt(0.5)
    buf_l[i0 : i0 + n] += sig * gain
    buf_r[i0 : i0 + n] += sig * gain


def _add_rim_ping(
    buf_l: np.ndarray, buf_r: np.ndarray, start_sec: float, amp: float = 0.055
) -> None:
    """Stamp a whisper-soft 1760 Hz glass ping on early tutorial rim reflections."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(0.28 * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * 1760.0 * t) * np.minimum(1.0, t / 0.004) * np.exp(-t * 16.0)
    gain = amp * math.sqrt(0.5)
    buf_l[i0 : i0 + n] += sig * gain
    buf_r[i0 : i0 + n] += sig * gain


def _add_return_chord(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    divs: list[int],
    amp: float = 0.24,
) -> None:
    """Stamp the original One Ring octave-folded subharmonic chord for returning divisors."""
    if not divs:
        return
    picked = divs[:8]
    scale = amp / math.sqrt(len(picked))
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(0.62 * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    env = np.minimum(1.0, t / 0.007) * np.exp(-t * 6.8)
    for idx, k in enumerate(picked):
        f0 = _fold_freq(k)
        tri2 = (2.0 / math.pi) * np.arcsin(np.sin(2.0 * math.pi * (2.0 * f0) * t))
        sig = (np.sin(2.0 * math.pi * f0 * t) + 0.14 * tri2) * env * scale
        pan = 0.0 if len(picked) == 1 else (idx / (len(picked) - 1)) * 1.1 - 0.55
        pan = max(-1.0, min(1.0, pan))
        buf_l[i0 : i0 + n] += sig * math.sqrt(0.5 * (1.0 - pan))
        buf_r[i0 : i0 + n] += sig * math.sqrt(0.5 * (1.0 + pan))


def _add_drone(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    end_sec: float,
    freqs: list[tuple[float, float]],
    amp: float,
    *,
    fade: float = 1.4,
) -> None:
    """Add a soft stereo harmonic bed across ``[start_sec, end_sec]``."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    i1 = min(n_samples, int(round(end_sec * SR)))
    if i1 <= i0:
        return
    t = np.arange(i1 - i0, dtype=np.float64) / SR
    dur = (i1 - i0) / SR
    f_eff = min(fade, max(0.05, dur * 0.45))
    env = np.minimum(1.0, t / f_eff) * np.minimum(1.0, (dur - t) / f_eff)
    sig_l = np.zeros_like(t)
    sig_r = np.zeros_like(t)
    for idx, (f, w) in enumerate(freqs):
        det = 0.25 if idx % 2 == 0 else -0.25
        sig_l += w * np.sin(2.0 * math.pi * (f - det) * t)
        sig_r += w * np.sin(2.0 * math.pi * (f + det) * t)
    buf_l[i0:i1] += sig_l * env * amp
    buf_r[i0:i1] += sig_r * env * amp


def _interpolate_beat_time(beats: list[dict[str, Any]], t_math: float) -> float:
    """Map continuous beat ``t_math`` onto master seconds via piecewise linear interpolation."""
    if t_math <= float(beats[0]["n"]):
        return float(beats[0]["t"])
    for i in range(len(beats) - 1):
        a = beats[i]
        b = beats[i + 1]
        if t_math <= float(b["n"]):
            u = (t_math - float(a["n"])) / max(1e-6, float(b["n"]) - float(a["n"]))
            return float(a["t"]) + u * (float(b["t"]) - float(a["t"]))
    return float(beats[-1]["t"])


def build_soundscape(pkg_dir: Path = PKG_DIR) -> Path:
    """Place narration, emit ``timeline.js`` & ``motion.json``, and write master WAV."""
    nar_json = pkg_dir / "narration.json"
    nar_wav = pkg_dir / "narration.wav"
    if not nar_json.exists() or not nar_wav.exists():
        raise FileNotFoundError(f"Run `studio speak` first — missing {nar_json} or {nar_wav}")

    manifest = json.loads(nar_json.read_text(encoding="utf-8"))
    segs = manifest["segments"]
    if len(segs) != 5:
        raise ValueError(f"Expected 5 narration segments for one_ring, got {len(segs)}")

    raw_voice = _load_narration_48k(nar_wav)

    # Compute master placement offsets (count-in before seg0, 22s mandala between seg3 and seg4)
    placed_segs: list[dict[str, Any]] = []
    offsets: list[float] = []
    cur_t = COUNT_IN_SEC
    for idx, seg in enumerate(segs):
        s_start = float(seg["start_sec"])
        s_end = float(seg["end_sec"])
        dur = s_end - s_start
        delta = cur_t - s_start
        offsets.append(delta)
        placed_segs.append(
            {
                "index": idx,
                "start": round(cur_t, 3),
                "end": round(cur_t + dur, 3),
                "subs": [
                    {
                        "start": round(float(sub["start_sec"]) + delta, 3),
                        "end": round(float(sub["end_sec"]) + delta, 3),
                        "text": str(sub.get("text", "")),
                    }
                    for sub in seg.get("subsegments", [])
                ],
            }
        )
        cur_t += dur
        if idx == 3:
            cur_t += INTERLUDE_SEC

    duration = round(cur_t + TAIL_SEC, 3)
    n_samples = int(round(duration * SR))

    # Build master voice buffer cleanly from placed slices
    voice_master = np.zeros(n_samples, dtype=np.float64)
    for seg, placed in zip(segs, placed_segs, strict=True):
        rs0 = max(0, int(round(float(seg["start_sec"]) * SR)))
        rs1 = min(raw_voice.shape[0], int(round(float(seg["end_sec"]) * SR)))
        dst0 = max(0, int(round(float(placed["start"]) * SR)))
        copy_n = min(rs1 - rs0, n_samples - dst0)
        if copy_n > 0:
            voice_master[dst0 : dst0 + copy_n] = raw_voice[rs0 : rs0 + copy_n]

    p0, p1, p2, p3, p4 = placed_segs

    # Exact variable-tempo beat table (n = 1..60)
    beats: list[dict[str, Any]] = []
    beat_times: dict[int, float] = {1: float(p0["start"])}

    # Act II: one narrated beat per subsegment (2, 3, 4, 5, 6)
    for i, n in enumerate((2, 3, 4, 5, 6)):
        sub = p1["subs"][min(i, len(p1["subs"]) - 1)]
        beat_times[n] = float(sub["start"]) + 0.35

    # Act III: beats 7..11 evenly across sub[0], 12 at sub[1], 13 at sub[2]
    b7_start = float(p2["subs"][0]["start"]) + 0.30
    b12_t = float(p2["subs"][1]["start"]) + 0.35
    b13_t = float(p2["subs"][2]["start"]) + 0.35
    span_7_12 = max(1.0, b12_t - b7_start)
    for i, n in enumerate((7, 8, 9, 10, 11)):
        beat_times[n] = b7_start + i * (span_7_12 / 5.0)
    beat_times[12] = b12_t
    beat_times[13] = b13_t

    # Act IV: smooth exponential acceleration (n = 14..60 across 22s mandala interlude)
    acc_start = float(p3["end"]) + 0.25
    acc_end = float(p4["start"]) - 0.80
    n_steps = 60 - 13  # 47 intervals
    raw_weights = [math.pow(0.16 / 0.90, i / max(1, n_steps - 1)) for i in range(n_steps)]
    w_sum = sum(raw_weights)
    t_acc = acc_start
    for i, n in enumerate(range(14, 61)):
        dt = (acc_end - acc_start) * (raw_weights[i] / w_sum)
        t_acc += dt
        beat_times[n] = t_acc

    for n in range(1, 61):
        divs = _prime_divisors(n)
        beats.append(
            {
                "n": n,
                "t": round(beat_times[n], 3),
                "prime": _is_prime(n),
                "divs": divs,
            }
        )

    # Act V: Wire-free split & unroll into 1:1 Euclidean Ford circles
    phase_start = float(p4["subs"][0]["start"])
    unroll_start = float(p4["subs"][1]["start"])
    unroll_dur = min(5.0, max(2.8, float(p4["subs"][1]["end"]) - unroll_start))
    unroll_end = unroll_start + unroll_dur
    ford_bloom_start = float(p4["subs"][2]["start"])
    ford_12_t = ford_bloom_start + 0.52 * max(
        1.5, float(p4["subs"][2]["end"]) - ford_bloom_start
    )
    ford_13_t = float(p4["subs"][3]["start"]) + 0.35
    finale_start = max(ford_13_t + 2.0, float(p4["subs"][3]["end"]) - 1.2)

    act5 = {
        "phase_start": round(phase_start, 3),
        "unroll_start": round(unroll_start, 3),
        "unroll_end": round(unroll_end, 3),
        "ford_bloom_start": round(ford_bloom_start, 3),
        "ford_12_t": round(ford_12_t, 3),
        "ford_13_t": round(ford_13_t, 3),
        "finale_start": round(finale_start, 3),
    }

    count_in_ticks = [0.0, 0.8, 1.6]
    rim_pings = [
        {"k": k, "t": round(_interpolate_beat_time(beats, 1.5 * k), 3)} for k in (2, 3, 5)
    ]

    thumb_sec = round(unroll_start + 0.55 * (unroll_end - unroll_start), 3)
    timeline = {
        "film": "PRIMER 00 · THE ONE RING",
        "duration": duration,
        "thumb_sec": thumb_sec,
        "count_in_ticks": count_in_ticks,
        "acts": placed_segs,
        "beats": beats,
        "rim_pings": rim_pings,
        "act5": act5,
    }

    (pkg_dir / "timeline.js").write_text(
        f"window.GEOMETOR_TIMELINE = {json.dumps(timeline, indent=2)};\n",
        encoding="utf-8",
    )
    motion_cfg = {
        "prefix": "primes_one_ring",
        "mode": "motion",
        "html": "one_ring.html",
        "duration_sec": duration,
        "fps": 30,
        "warmup_frames": 3,
        "scale_factor": 1.0,
        "audio_wav": "primes_one_ring.wav",
        "wide_mp4": "primes_one_ring_qhd.mp4",
        "wide_thumb": "primes_one_ring_thumb.png",
        "thumb_sec": thumb_sec,
        "render_short": False,
    }
    (pkg_dir / "motion.json").write_text(json.dumps(motion_cfg, indent=2) + "\n", encoding="utf-8")

    # Separate drone & crisp event cue buffers
    drone_l = np.zeros(n_samples, dtype=np.float64)
    drone_r = np.zeros(n_samples, dtype=np.float64)
    cue_l = np.zeros(n_samples, dtype=np.float64)
    cue_r = np.zeros(n_samples, dtype=np.float64)

    # Very gentle observatory room tone across entire film
    _add_drone(drone_l, drone_r, 0.0, duration, [(66.0, 0.55), (132.0, 0.22)], 0.045, fade=2.5)

    # 3 calm watchmaker count-in ticks on the empty circle
    for ti, ts in enumerate(count_in_ticks):
        _add_tick(cue_l, cue_r, ts, 1440.0 if ti == 0 else 1220.0, 0.11)

    # Every integer beat (1..60): metronome tick + prime silent tap OR composite return chord
    for beat in beats:
        n = int(beat["n"])
        ts = float(beat["t"])
        is_p = bool(beat["prime"])
        in_accel = n >= 7
        tick_amp = 0.135 if in_accel else 0.095
        tick_freq = 1440.0 if is_p else 1220.0
        _add_tick(cue_l, cue_r, ts, tick_freq, tick_amp, pan=0.08 if is_p else -0.08)
        if is_p:
            # Prime beat = pure harmonic silence + soft woody finger tap
            _add_tap(cue_l, cue_r, ts, 0.14 if n <= 13 else 0.065)
        elif beat["divs"]:
            # Composite beat = octave-folded 1760/k return bell chord!
            _add_return_chord(cue_l, cue_r, ts, beat["divs"], amp=0.26 if n <= 13 else 0.22)

    # Whisper-soft rim-reflection pings on early tutorial waves k = 2, 3, 5
    for rp in rim_pings:
        _add_rim_ping(cue_l, cue_r, float(rp["t"]), amp=0.055)

    # Act V: crystalline unroll shimmer, 12 chord, 13 pure silence, finale 528 Hz fade
    _add_drone(
        drone_l,
        drone_r,
        unroll_start,
        ford_12_t,
        [(132.0, 0.45), (198.0, 0.30), (264.0, 0.22)],
        0.065,
        fade=1.2,
    )
    _add_return_chord(cue_l, cue_r, ford_12_t, [2, 3], amp=0.28)
    _add_tick(cue_l, cue_r, ford_12_t, 1220.0, 0.11)
    # t = 13: pure silence + soft emerald tick/tap!
    _add_tick(cue_l, cue_r, ford_13_t, 1440.0, 0.11)
    _add_tap(cue_l, cue_r, ford_13_t, 0.13)
    # Gentle circumpunct tail chord
    _add_drone(
        drone_l,
        drone_r,
        finale_start,
        duration,
        [(264.0, 0.58), (396.0, 0.35), (528.0, 0.42)],
        0.13,
        fade=1.0,
    )

    # Normalize voice prominently and duck beds gently beneath Argon III-C
    v_peak = max(float(np.max(np.abs(voice_master))), 1e-6)
    voice_master *= 0.88 / v_peak
    v_env = _voice_activity_env(voice_master)

    drone_gain = 1.0 - 0.65 * v_env
    cue_gain = 1.0 - 0.32 * v_env
    mix_l = voice_master + drone_l * drone_gain * 0.55 + cue_l * cue_gain * 0.72
    mix_r = voice_master + drone_r * drone_gain * 0.55 + cue_r * cue_gain * 0.72

    peak = max(float(np.max(np.abs(mix_l))), float(np.max(np.abs(mix_r))), 1e-9)
    norm = (10.0 ** (-1.5 / 20.0)) / peak
    stereo = np.stack([mix_l * norm, mix_r * norm], axis=1)
    pcm = np.clip(stereo * 32767.0, -32768.0, 32767.0).astype("<i2")

    out_wav = pkg_dir / "primes_one_ring.wav"
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    return out_wav


if __name__ == "__main__":
    dest = build_soundscape(PKG_DIR)
    tl_data = json.loads(
        (PKG_DIR / "timeline.js").read_text(encoding="utf-8").split("=", 1)[1].strip().rstrip(";")
    )
    print(f"Synthesized {dest} ({tl_data['duration']:.3f}s @ {SR} Hz stereo)")
