"""Build clock-first timeline.js and 48 kHz stereo audio for PRIMER 00 · THE ONE RING (v2).

Single source of truth starting at ``0 -> 1``:
  - Rock-steady constant slow beat (``SLOW_BEAT_SEC >= 6.0s``) across ``n = 0..7`` with
    quarter-beat watchmaker sub-ticks (``TOCK · tick · tick · tick · TOCK``)
  - Isolated ``"Tap."`` clip trimmed of leading silence and placed dead-on prime downbeats
    ``2, 3, 5``; ``"Hold."`` placed immediately after composite strikes ``4, 6``
  - Steady medium beat (``2.0s``) across ``n = 8..13`` with half-beat sub-ticks
  - Smooth accelerating mandala across ``n = 14..60`` (~22 s)
  - Act V: split-and-unroll at ``0/1`` into true 1:1 Euclidean Ford circles, snapping
    ``12`` and ``13`` straight onto the narration timestamps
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
MED_BEAT_SEC = 2.0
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


def _extract_trimmed_clip(raw_voice: np.ndarray, start_sec: float, end_sec: float) -> np.ndarray:
    """Slice ``[start_sec, end_sec]``, trim leading/trailing silence, and apply 10 ms fades."""
    i0 = max(0, int(round(start_sec * SR)))
    i1 = min(raw_voice.shape[0], int(round(end_sec * SR)))
    clip = raw_voice[i0:i1].copy()
    if clip.size == 0:
        return clip
    peak = float(np.max(np.abs(clip)))
    if peak > 1e-5:
        thresh = 0.015 * peak
        active = np.flatnonzero(np.abs(clip) > thresh)
        if active.size > 0:
            pad = int(0.015 * SR)
            lo = max(0, int(active[0]) - pad)
            hi = min(clip.size, int(active[-1]) + pad)
            clip = clip[lo:hi].copy()
    fade = min(clip.size // 4, int(0.010 * SR))
    if fade > 0:
        ramp = np.linspace(0.0, 1.0, fade, dtype=np.float64)
        clip[:fade] *= ramp
        clip[-fade:] *= ramp[::-1]
    return clip


def _place_clip(
    buf: np.ndarray,
    clip: np.ndarray,
    start_sec: float,
    placements: list[dict[str, Any]],
    label: str,
) -> tuple[float, float]:
    """Mix a trimmed voice clip into ``buf`` at ``start_sec`` and record placement."""
    dst0 = max(0, int(round(start_sec * SR)))
    copy_n = min(clip.size, buf.shape[0] - dst0)
    if copy_n > 0:
        buf[dst0 : dst0 + copy_n] += clip[:copy_n]
    dur = clip.size / SR
    end_sec = start_sec + dur
    placements.append(
        {"label": label, "start": round(start_sec, 3), "end": round(end_sec, 3)}
    )
    return start_sec, end_sec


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
    *,
    pan: float = 0.0,
    decay: float = 72.0,
) -> None:
    """Stamp a crisp watchmaker metronome tick."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(0.036 * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * freq * t) * np.exp(-t * decay)
    p = max(-1.0, min(1.0, pan))
    buf_l[i0 : i0 + n] += sig * amp * math.sqrt(0.5 * (1.0 - p))
    buf_r[i0 : i0 + n] += sig * amp * math.sqrt(0.5 * (1.0 + p))


def _add_tap(buf_l: np.ndarray, buf_r: np.ndarray, start_sec: float, amp: float) -> None:
    """Stamp a warm woody finger-on-water prime launch tap (pure silence harmonically)."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(0.12 * SR)))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * 185.0 * t) * np.minimum(1.0, t / 0.004) * np.exp(-t * 26.0)
    gain = amp * math.sqrt(0.5)
    buf_l[i0 : i0 + n] += sig * gain
    buf_r[i0 : i0 + n] += sig * gain


def _add_rim_ping(
    buf_l: np.ndarray, buf_r: np.ndarray, start_sec: float, amp: float = 0.06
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
    amp: float = 0.25,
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
    """Build constant-tempo clock starting at ``0 -> 1``, emit timeline.js & master WAV."""
    nar_json = pkg_dir / "narration.json"
    nar_wav = pkg_dir / "narration.wav"
    if not nar_json.exists() or not nar_wav.exists():
        raise FileNotFoundError(f"Run `studio speak` first — missing {nar_json} or {nar_wav}")

    manifest = json.loads(nar_json.read_text(encoding="utf-8"))
    segs = manifest["segments"]
    if len(segs) != 5:
        raise ValueError(f"Expected 5 narration segments for one_ring, got {len(segs)}")

    expected_subs = [2, 2, 5, 2, 7]
    for i, exp in enumerate(expected_subs):
        got = len(segs[i].get("subsegments", []))
        if got != exp:
            raise ValueError(f"Segment {i}: expected {exp} subsegments, got {got}")

    raw_voice = _load_narration_48k(nar_wav)

    def clip_of(seg_idx: int, sub_idx: int) -> np.ndarray:
        sub = segs[seg_idx]["subsegments"][sub_idx]
        return _extract_trimmed_clip(raw_voice, float(sub["start_sec"]), float(sub["end_sec"]))

    intro_clips = [clip_of(0, 0), clip_of(0, 1)]
    tap_clip = clip_of(1, 0)
    hold_clip = clip_of(1, 1)
    travel_clips = [clip_of(2, i) for i in range(5)]
    twelve_clip = clip_of(3, 0)
    thirteen_clip = clip_of(3, 1)
    act5_clips = [clip_of(4, i) for i in range(7)]

    # Measure longest travel phrase so EVERY slow beat 0 -> 1 -> ... -> 7 is identical!
    max_travel_dur = max(c.size / SR for c in (*intro_clips, *travel_clips))
    slow_beat_sec = max(6.0, round(max_travel_dur + 1.8, 1))

    # Build exact variable-tempo beat table starting at n = 0!
    beat_times: dict[int, float] = {}
    for n in range(0, 8):
        beat_times[n] = round(n * slow_beat_sec, 3)

    # Steady medium beat across n = 8..13
    for n in range(8, 14):
        beat_times[n] = round(beat_times[7] + (n - 7) * MED_BEAT_SEC, 3)

    # Smooth accelerating mandala n = 14..60 (keep playhead gliding during "Thirteen...")
    n_accel = 60 - 13  # 47 intervals
    total_accel_sec = 25.0
    raw_weights = [math.pow(0.16 / 1.85, i / max(1, n_accel - 1)) for i in range(n_accel)]
    w_sum = sum(raw_weights)
    t_acc = beat_times[13]
    for i, n in enumerate(range(14, 61)):
        t_acc += total_accel_sec * (raw_weights[i] / w_sum)
        beat_times[n] = round(t_acc, 3)

    beats: list[dict[str, Any]] = []
    for n in range(0, 61):
        beats.append(
            {
                "n": n,
                "t": beat_times[n],
                "prime": _is_prime(n),
                "divs": _prime_divisors(n),
            }
        )

    # Quarter-beat watchmaker ticks (0..6) and half-beat ticks (7..12)
    sub_ticks: list[float] = []
    for n in range(0, 7):
        for q in (0.25, 0.50, 0.75):
            sub_ticks.append(round(beat_times[n] + q * slow_beat_sec, 3))
    for n in range(7, 13):
        sub_ticks.append(round(beat_times[n] + 0.50 * MED_BEAT_SEC, 3))

    # Schedule Act V clip starts cleanly after beat 60
    act5_t = beat_times[60] + 1.2
    a5_starts: list[float] = []
    a5_ends: list[float] = []
    for idx, clip in enumerate(act5_clips):
        a5_starts.append(round(act5_t, 3))
        end_t = act5_t + clip.size / SR
        a5_ends.append(round(end_t, 3))
        act5_t = end_t + (0.45 if idx < len(act5_clips) - 1 else 0.0)

    duration = round(a5_ends[-1] + TAIL_SEC, 3)
    n_samples = int(round(duration * SR))

    # Place every trimmed voice clip dead-on the beat clock!
    voice_master = np.zeros(n_samples, dtype=np.float64)
    placements: list[dict[str, Any]] = []
    _place_clip(voice_master, intro_clips[0], beat_times[0] + 0.45, placements, "intro_0_to_1")
    _place_clip(voice_master, intro_clips[1], beat_times[1] + 0.45, placements, "intro_1_to_2")

    # Dead-on downbeat "Tap." for primes 2, 3, 5; immediate "Hold." after strikes 4, 6
    _place_clip(voice_master, tap_clip, beat_times[2], placements, "tap_2")
    _place_clip(voice_master, travel_clips[0], beat_times[2] + 0.85, placements, "travel_2_to_3")
    _place_clip(voice_master, tap_clip, beat_times[3], placements, "tap_3")
    _place_clip(voice_master, travel_clips[1], beat_times[3] + 0.85, placements, "travel_3_to_4")
    _place_clip(voice_master, hold_clip, beat_times[4] + 0.30, placements, "hold_4")
    _place_clip(voice_master, travel_clips[2], beat_times[4] + 1.05, placements, "travel_4_to_5")
    _place_clip(voice_master, tap_clip, beat_times[5], placements, "tap_5")
    _place_clip(voice_master, travel_clips[3], beat_times[5] + 0.85, placements, "travel_5_to_6")
    _place_clip(voice_master, hold_clip, beat_times[6] + 0.30, placements, "hold_6")
    _place_clip(voice_master, travel_clips[4], beat_times[6] + 1.05, placements, "travel_6_to_7")

    _place_clip(voice_master, twelve_clip, beat_times[12] + 0.30, placements, "twelve")
    _place_clip(voice_master, thirteen_clip, beat_times[13] + 0.30, placements, "thirteen")

    for i, clip in enumerate(act5_clips):
        _place_clip(voice_master, clip, a5_starts[i], placements, f"act5_{i}")

    # Report any accidental clip overlap clearly
    placements_sorted = sorted(placements, key=lambda p: p["start"])
    overlaps = []
    for a, b in zip(placements_sorted, placements_sorted[1:], strict=False):
        if a["end"] > b["start"] + 0.02:
            overlaps.append((a["label"], b["label"], round(a["end"] - b["start"], 3)))
    if overlaps:
        print(f"[warn] voice overlaps detected: {overlaps}", flush=True)

    trip_start = round(a5_starts[0] + 0.55, 3)
    trip_end = round(a5_ends[0] - 0.35, 3)
    trip_rim_t = round(0.5 * (trip_start + trip_end), 3)
    bridge_12_t = round(a5_starts[1] + 0.38 * max(1.0, a5_ends[1] - a5_starts[1]), 3)
    bridge_13_t = round(a5_starts[2] + 0.25, 3)
    fade_ripples_start = round(a5_starts[2] + 0.52 * max(1.0, a5_ends[2] - a5_starts[2]), 3)

    act5 = {
        "phase_start": a5_starts[0],
        "bridge_one_start": a5_starts[0],
        "trip_start": trip_start,
        "trip_rim_t": trip_rim_t,
        "trip_end": trip_end,
        "bridge_many_start": a5_starts[1],
        "bridge_12_t": bridge_12_t,
        "bridge_13_t": bridge_13_t,
        "fade_ripples_start": fade_ripples_start,
        "unroll_start": a5_starts[3],
        "unroll_end": round(min(a5_ends[3], a5_starts[3] + 5.0), 3),
        "ford_bloom_start": a5_starts[4],
        "ford_12_t": round(a5_starts[5] + 0.25, 3),
        "ford_13_t": round(a5_starts[6] + 0.25, 3),
        "finale_start": round(max(a5_starts[6] + 3.0, a5_ends[6] - 1.0), 3),
    }

    rim_pings = [
        {"k": k, "t": round(_interpolate_beat_time(beats, 1.5 * k), 3)} for k in (2, 3, 5)
    ]
    thumb_sec = round(act5["unroll_start"] + 0.55 * (act5["unroll_end"] - act5["unroll_start"]), 3)

    timeline = {
        "film": "PRIMER 00 · THE ONE RING",
        "duration": duration,
        "thumb_sec": thumb_sec,
        "slow_beat_sec": slow_beat_sec,
        "med_beat_sec": MED_BEAT_SEC,
        "sub_ticks": sub_ticks,
        "beats": beats,
        "rim_pings": rim_pings,
        "act5": act5,
        "voice_cues": placements_sorted,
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

    # Separate drone bed & crisp event cues
    drone_l = np.zeros(n_samples, dtype=np.float64)
    drone_r = np.zeros(n_samples, dtype=np.float64)
    cue_l = np.zeros(n_samples, dtype=np.float64)
    cue_r = np.zeros(n_samples, dtype=np.float64)

    _add_drone(drone_l, drone_r, 0.0, duration, [(66.0, 0.55), (132.0, 0.22)], 0.04, fade=2.2)

    # Subtle quarter/half watchmaker sub-ticks
    for ts in sub_ticks:
        _add_tick(cue_l, cue_r, ts, 980.0, 0.06, decay=90.0)

    # Every integer beat downbeat (0..60)
    for beat in beats:
        n = int(beat["n"])
        ts = float(beat["t"])
        is_p = bool(beat["prime"])
        _add_tick(
            cue_l,
            cue_r,
            ts,
            1440.0 if is_p else 1220.0,
            0.145 if n <= 13 else 0.13,
            pan=0.08 if is_p else -0.08,
        )
        if is_p:
            _add_tap(cue_l, cue_r, ts, 0.18 if n <= 13 else 0.08)
        elif beat["divs"]:
            _add_return_chord(cue_l, cue_r, ts, beat["divs"], amp=0.27 if n <= 13 else 0.22)

    # Whisper-soft rim reflection pings on early tutorial bounces
    for rp in rim_pings:
        _add_rim_ping(cue_l, cue_r, float(rp["t"]), amp=0.06)

    # Act V bridge cues: single wave k=2 round trip + 5-wave 12/13 lock + unroll/Ford
    _add_tap(cue_l, cue_r, act5["trip_start"], 0.15)
    _add_rim_ping(cue_l, cue_r, act5["trip_rim_t"], amp=0.09)
    _add_return_chord(cue_l, cue_r, act5["trip_end"], [2], amp=0.25)
    _add_tick(cue_l, cue_r, act5["trip_end"], 1220.0, 0.11)

    _add_return_chord(cue_l, cue_r, act5["bridge_12_t"], [2, 3], amp=0.26)
    _add_tick(cue_l, cue_r, act5["bridge_12_t"], 1220.0, 0.12)
    _add_tick(cue_l, cue_r, act5["bridge_13_t"], 1440.0, 0.12)
    _add_tap(cue_l, cue_r, act5["bridge_13_t"], 0.12)

    _add_drone(
        drone_l,
        drone_r,
        act5["unroll_start"],
        act5["ford_12_t"],
        [(132.0, 0.45), (198.0, 0.30), (264.0, 0.22)],
        0.065,
        fade=1.1,
    )
    _add_return_chord(cue_l, cue_r, act5["ford_12_t"], [2, 3], amp=0.28)
    _add_tick(cue_l, cue_r, act5["ford_12_t"], 1220.0, 0.13)
    _add_tick(cue_l, cue_r, act5["ford_13_t"], 1440.0, 0.13)
    _add_tap(cue_l, cue_r, act5["ford_13_t"], 0.16)
    _add_drone(
        drone_l,
        drone_r,
        act5["finale_start"],
        duration,
        [(264.0, 0.58), (396.0, 0.35), (528.0, 0.42)],
        0.13,
        fade=1.0,
    )

    # Normalize voice and duck gently so metronome & taps ALWAYS stay crisp
    v_peak = max(float(np.max(np.abs(voice_master))), 1e-6)
    voice_master *= 0.88 / v_peak
    v_env = _voice_activity_env(voice_master)

    drone_gain = 1.0 - 0.65 * v_env
    cue_gain = 1.0 - 0.25 * v_env  # -2.5 dB max duck on ticks/taps/chords!
    mix_l = voice_master + drone_l * drone_gain * 0.55 + cue_l * cue_gain * 0.78
    mix_r = voice_master + drone_r * drone_gain * 0.55 + cue_r * cue_gain * 0.78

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
    print(
        f"Synthesized {dest} ({tl_data['duration']:.3f}s @ {SR} Hz stereo, "
        f"slow_beat={tl_data['slow_beat_sec']:.1f}s)"
    )
