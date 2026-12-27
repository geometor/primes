"""Build frame-locked timeline.js and narrated 48 kHz stereo audio for PRIMER 01.

Single source of truth:
    narration.json + narration.wav -> timeline.js + motion.json + primes_ford_butterfly.wav

Both ``primer.html`` and the procedural machine SFX read the exact same cue timestamps emitted
to ``timeline.js``, guaranteeing 0.000 s audio/visual drift while ducking ambient beds cleanly
under Argon III-C's narration.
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
TAIL_SEC = 1.8
PKG_DIR = Path(__file__).resolve().parent


def _load_narration_48k(wav_path: Path, n_samples: int) -> np.ndarray:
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
    arr = np.frombuffer(proc.stdout, dtype="<f4").astype(np.float64)
    out = np.zeros(n_samples, dtype=np.float64)
    copy_n = min(n_samples, arr.shape[0])
    out[:copy_n] = arr[:copy_n]
    return out


def _voice_activity_env(voice: np.ndarray, win_ms: float = 80.0) -> np.ndarray:
    """Compute a smooth [0, 1] voice-activity envelope for clean bed ducking."""
    win = max(1, int(SR * win_ms / 1000.0))
    rms = np.sqrt(np.maximum(0.0, np.convolve(voice * voice, np.ones(win) / win, mode="same")))
    peak_rms = max(float(np.percentile(rms, 95)), 1e-4)
    env = np.clip((rms - 0.06 * peak_rms) / (0.45 * peak_rms), 0.0, 1.0)
    smooth_win = max(1, int(SR * 0.14))
    return np.clip(np.convolve(env, np.ones(smooth_win) / smooth_win, mode="same") * 1.15, 0.0, 1.0)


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
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(dur_sec * SR)))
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
    p = max(-1.0, min(1.0, pan))
    gain_l = math.sqrt(0.5 * (1.0 - p))
    gain_r = math.sqrt(0.5 * (1.0 + p))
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
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(0.042 * SR))
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    sig = np.sin(2.0 * math.pi * freq * t) * np.exp(-t * 95.0)
    p = max(-1.0, min(1.0, pan))
    gain_l = math.sqrt(0.5 * (1.0 - p))
    gain_r = math.sqrt(0.5 * (1.0 + p))
    buf_l[i0 : i0 + n] += sig * amp * gain_l
    buf_r[i0 : i0 + n] += sig * amp * gain_r


def _fold_freq(k: int) -> float:
    """Fold ``1760 / k`` Hz into ``[110, 880]`` Hz — exact PRIMER 00 One Ring tuning."""
    f = 1760.0 / max(1, k)
    while f < 110.0:
        f *= 2.0
    while f > 880.0:
        f /= 2.0
    return f


def _add_one_ring_chord(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    divisors: list[int],
    amp: float = 0.22,
    *,
    dur_sec: float = 1.45,
) -> None:
    """Stamp the octave-folded ``1760/k`` composite return chord shared with PRIMER 00."""
    if not divisors:
        return
    scale = amp / math.sqrt(len(divisors))
    for i, k in enumerate(divisors):
        pan = -0.35 + (0.70 * i / max(1, len(divisors) - 1)) if len(divisors) > 1 else 0.0
        _add_tone(
            buf_l,
            buf_r,
            start_sec,
            dur_sec,
            _fold_freq(k),
            scale,
            pan=pan,
            kind="sine",
            decay=2.9,
        )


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


def _sub_start(seg: dict[str, Any], idx: int, frac: float = 0.0) -> float:
    """Safely read a subsegment start timestamp, falling back to segment interpolation."""
    subs = seg.get("subsegments", [])
    if idx < len(subs):
        return float(subs[idx]["start_sec"])
    return float(seg["start_sec"]) + frac * (float(seg["end_sec"]) - float(seg["start_sec"]))


def _sub_end(seg: dict[str, Any], idx: int, frac: float = 1.0) -> float:
    """Safely read a subsegment end timestamp, falling back to segment interpolation."""
    subs = seg.get("subsegments", [])
    if idx < len(subs):
        return float(subs[idx]["end_sec"])
    return float(seg["start_sec"]) + frac * (float(seg["end_sec"]) - float(seg["start_sec"]))


def build_timeline(manifest: dict[str, Any]) -> dict[str, Any]:
    """Derive exact frame-locked movement boundaries and cues from ``narration.json``."""
    segs = manifest["segments"]
    if len(segs) != 6:
        raise ValueError(f"Expected 6 narration segments for ford_butterfly, got {len(segs)}")

    total_nar = float(manifest["total_duration_sec"])
    duration = round(total_nar + TAIL_SEC, 3)
    ids = [
        "01_farey_mediants",
        "02_prime_comb",
        "03_water_harper",
        "04_butterfly",
        "05_apollonian_poincare",
        "06_gue_repulsion",
    ]
    movements = []
    for i, seg in enumerate(segs):
        start_s = 0.0 if i == 0 else float(seg["start_sec"])
        end_s = duration if i == 5 else float(segs[i + 1]["start_sec"])
        movements.append(
            {
                "id": ids[i],
                "start": round(start_s, 3),
                "end": round(end_s, 3),
                "subs": [
                    {
                        "start": round(float(sub["start_sec"]), 3),
                        "end": round(float(sub["end_sec"]), 3),
                        "text": str(sub.get("text", "")),
                    }
                    for sub in seg.get("subsegments", [])
                ],
            }
        )

    s0, s1, s2, s3, s4, s5 = segs

    # Movement I: Start on q=1 (0/1 & 1/1), birth q=2 (1/2) at sub[1], then q=3..8
    m1_s1 = _sub_start(s0, 1, 0.30)
    m1_end = float(movements[0]["end"]) - 0.8
    m1_rest_step = max(0.8, (m1_end - m1_s1) / 7.0)
    m1_farey = [
        {"q": 1, "t": round(float(s0["start_sec"]) + 0.15, 3)},
        {"q": 2, "t": round(m1_s1, 3)},
    ] + [
        {"q": q, "t": round(m1_s1 + (q - 2) * m1_rest_step, 3)}
        for q in range(3, 9)
    ]

    # Movement II: Prime Comb 11 -> 12 eclipse -> 13 unbroken
    m2_comb = [
        {"n": 11, "t": round(_sub_start(s1, 0, 0.0), 3)},
        {"n": 12, "t": round(_sub_start(s1, 1, 0.34), 3)},
        {"n": 13, "t": round(_sub_start(s1, 2, 0.68), 3)},
    ]

    # Movement III: Water Drops & Harper 4sin² (12 at sub[1], 13 at sub[2])
    m3_t12 = _sub_start(s2, 1, 0.36)
    m3_t13 = _sub_start(s2, 2, 0.72)
    m3_drops: list[float] = []
    cur = float(s2["start_sec"]) + 0.18
    while cur < float(movements[2]["end"]) - 0.15:
        m3_drops.append(round(cur, 3))
        cur += 0.42

    # Movement IV: Hofstadter Butterfly F_36 — bloom on 1/2 at sub[1], then sweep sub[2]
    m4_half_t = _sub_start(s3, 1, 0.34)
    m4_s2_t = _sub_start(s3, 2, 0.62)
    m4_end_t = float(movements[3]["end"]) - 0.8
    sweep_fracs = [
        (1, 4, 0.25),
        (1, 3, round(1.0 / 3.0, 6)),
        (2, 5, 0.4),
        (3, 5, 0.6),
        (2, 3, round(2.0 / 3.0, 6)),
        (3, 4, 0.75),
    ]
    sweep_step = max(0.8, (m4_end_t - m4_s2_t) / len(sweep_fracs))
    m4_milestones = [
        {"p": 1, "q": 2, "a": 0.5, "t": round(float(s3["start_sec"]), 3), "bloom": True},
        {"p": 1, "q": 2, "a": 0.5, "t": round(m4_half_t, 3), "bloom": False},
    ] + [
        {"p": p, "q": q, "a": a, "t": round(m4_s2_t + i * sweep_step, 3), "bloom": False}
        for i, (p, q, a) in enumerate(sweep_fracs)
    ]

    # Movement V: Apollonian strip & Poincaré disk
    m5_span = max(1.0, float(movements[4]["end"]) - float(s4["start_sec"]) - 0.6)
    bends = [8, 16, 28, 42, 58, 76, 98, 120]
    m5_bends = [
        {
            "b": bends[i],
            "q": i + 2,
            "t": round(float(s4["start_sec"]) + 0.15 + i * (m5_span / len(bends)), 3),
        }
        for i in range(len(bends))
    ]

    # Movement VI: GUE repulsion -> Circumpunct
    m6_s0_start = _sub_start(s5, 0, 0.0)
    m6_s0_end = _sub_end(s5, 0, 0.62)
    m6_step = max(0.6, (m6_s0_end - m6_s0_start) / 4.0)
    m6_gue = [round(m6_s0_start + i * m6_step, 3) for i in range(4)]
    m6_finale = round(_sub_start(s5, 1, 0.68), 3)

    return {
        "film": "PRIMER 01 · FORD & BUTTERFLY",
        "duration": duration,
        "thumb_sec": round(m4_half_t + 1.2, 3),
        "movements": movements,
        "cues": {
            "m1_farey": m1_farey,
            "m2_comb": m2_comb,
            "m3_t12": round(m3_t12, 3),
            "m3_t13": round(m3_t13, 3),
            "m3_drops": m3_drops,
            "m4_milestones": m4_milestones,
            "m5_bends": m5_bends,
            "m6_gue_steps": m6_gue,
            "m6_finale_start": m6_finale,
        },
    }


def build_soundscape(pkg_dir: Path = PKG_DIR) -> Path:
    """Emit ``timeline.js``, update ``motion.json``, and render ``primes_ford_butterfly.wav``."""
    nar_json = pkg_dir / "narration.json"
    nar_wav = pkg_dir / "narration.wav"
    if not nar_json.exists() or not nar_wav.exists():
        raise FileNotFoundError(f"Run `studio speak` first — missing {nar_json} or {nar_wav}")

    manifest = json.loads(nar_json.read_text(encoding="utf-8"))
    tl = build_timeline(manifest)
    duration = float(tl["duration"])
    n_samples = int(round(duration * SR))
    cues = tl["cues"]
    movs = tl["movements"]

    # Write timeline.js (single source of truth for primer.html)
    tl_js = pkg_dir / "timeline.js"
    tl_js.write_text(
        f"window.GEOMETOR_TIMELINE = {json.dumps(tl, indent=2)};\n",
        encoding="utf-8",
    )

    # Update motion.json duration & thumb_sec
    motion_path = pkg_dir / "motion.json"
    motion = json.loads(motion_path.read_text(encoding="utf-8"))
    motion["duration_sec"] = duration
    motion["thumb_sec"] = float(tl["thumb_sec"])
    motion_path.write_text(json.dumps(motion, indent=2) + "\n", encoding="utf-8")

    drone_l = np.zeros(n_samples, dtype=np.float64)
    drone_r = np.zeros(n_samples, dtype=np.float64)
    cue_l = np.zeros(n_samples, dtype=np.float64)
    cue_r = np.zeros(n_samples, dtype=np.float64)

    _add_drone(drone_l, drone_r, 0.0, duration, [(66.0, 0.6), (132.0, 0.25)], 0.055, fade=2.0)

    # Movement I: Farey mediant construction F_1 -> F_8
    for i, item in enumerate(cues["m1_farey"]):
        q = int(item["q"])
        ts = float(item["t"])
        _add_click(cue_l, cue_r, ts, 900.0 + q * 110.0, 0.11, pan=-0.5 + i / 7.0)
        _add_tone(
            cue_l,
            cue_r,
            ts + 0.03,
            1.4,
            198.0 * (1.0 + q * 0.125),
            0.13,
            kind="harp",
            pan=-0.35 + i / 10.0,
            decay=3.2,
        )

    # Movement II: Prime Comb 11 -> 12 eclipse (PRIMER 00 1760/k chord!) -> 13 unbroken
    for item in cues["m2_comb"]:
        n = int(item["n"])
        ts = float(item["t"])
        if n == 11:
            _add_tone(cue_l, cue_r, ts, 2.5, 528.0, 0.18, kind="bell", decay=1.8)
            _add_tone(cue_l, cue_r, ts, 2.3, 264.0, 0.12, kind="harp", decay=2.0)
        elif n == 12:
            _add_one_ring_chord(cue_l, cue_r, ts, [2, 3, 4, 6], amp=0.25, dur_sec=1.6)
            for k in range(7):
                _add_click(
                    cue_l,
                    cue_r,
                    ts + 0.12 + k * 0.16,
                    560.0 - k * 28.0,
                    0.085,
                    pan=-0.45 + k * 0.15,
                )
        else:
            # Pure silence beat first, then gentle emerald bloom shimmer
            _add_tone(cue_l, cue_r, ts + 0.35, 2.8, 528.0, 0.18, kind="bell", decay=1.6)
            _add_tone(cue_l, cue_r, ts + 0.35, 2.6, 792.0, 0.10, kind="sine", decay=2.0)

    # Movement III: Water drops & Harper 4sin² breathing
    _add_drone(
        drone_l,
        drone_r,
        float(movs[2]["start"]),
        float(movs[2]["end"]),
        [(132.0, 0.55), (198.0, 0.35), (264.0, 0.25)],
        0.080,
        fade=1.5,
    )
    for k, ts in enumerate(cues["m3_drops"]):
        f = 330.0 + 220.0 * (0.5 + 0.5 * math.sin(k * 0.55))
        _add_tone(
            cue_l,
            cue_r,
            float(ts),
            0.42,
            f,
            0.068,
            kind="sine",
            pan=math.sin(k * 0.4) * 0.6,
            decay=6.8,
        )
    _add_one_ring_chord(cue_l, cue_r, float(cues["m3_t12"]), [2, 3, 4, 6], amp=0.26, dur_sec=1.55)
    _add_tone(cue_l, cue_r, float(cues["m3_t13"]) + 0.30, 2.6, 528.0, 0.19, kind="bell", decay=1.8)

    # Movement IV: Hofstadter Butterfly F_36 band-splitting bells
    _add_drone(
        drone_l,
        drone_r,
        float(movs[3]["start"]),
        float(movs[3]["end"]),
        [(132.0, 0.45), (264.0, 0.28), (396.0, 0.22)],
        0.065,
        fade=1.4,
    )
    for mi, ms in enumerate(cues["m4_milestones"]):
        ts = float(ms["t"])
        q_val = int(ms["q"])
        _add_click(cue_l, cue_r, ts, 1520.0 + q_val * 140.0, 0.08, pan=-0.45 + mi * 0.15)
        base_f = 264.0 if q_val % 2 == 1 else 330.0
        for b in range(q_val):
            ratio = 1.0 + (b / max(1, q_val - 1)) * 1.0
            _add_tone(
                cue_l,
                cue_r,
                ts + b * 0.045,
                1.8,
                base_f * ratio,
                0.12 / math.sqrt(q_val),
                kind="bell",
                pan=-0.5 + b / max(1, q_val - 1),
                decay=2.5,
            )

    # Movement V: Apollonian & Poincaré conformal resonance
    _add_drone(
        drone_l,
        drone_r,
        float(movs[4]["start"]),
        float(movs[4]["end"]),
        [(110.0, 0.60), (165.0, 0.42), (220.0, 0.28), (330.0, 0.20)],
        0.09,
        fade=1.6,
    )
    for k, item in enumerate(cues["m5_bends"]):
        _add_tone(
            cue_l,
            cue_r,
            float(item["t"]),
            1.1,
            264.0 * (1.0 + (k % 5) * 0.25),
            0.095,
            kind="harp",
            pan=-0.5 + (k % 6) * 0.2,
            decay=3.6,
        )

    # Movement VI: Quantum repulsion lock -> 528 Hz circumpunct decay
    for bi, f in enumerate((264.0, 330.0, 396.0, 528.0)):
        _add_tone(
            cue_l, cue_r, float(cues["m6_gue_steps"][bi]), 2.2, f, 0.13, kind="bell", decay=2.0
        )
    _add_drone(
        drone_l,
        drone_r,
        float(cues["m6_finale_start"]),
        duration,
        [(264.0, 0.60), (396.0, 0.36), (528.0, 0.45)],
        0.16,
        fade=1.0,
    )

    voice = _load_narration_48k(nar_wav, n_samples)
    v_peak = max(float(np.max(np.abs(voice))), 1e-6)
    voice *= 0.88 / v_peak
    v_env = _voice_activity_env(voice)

    drone_gain = 1.0 - 0.65 * v_env
    cue_gain = 1.0 - 0.33 * v_env
    mix_l = voice + drone_l * drone_gain * 0.52 + cue_l * cue_gain * 0.62
    mix_r = voice + drone_r * drone_gain * 0.52 + cue_r * cue_gain * 0.62

    peak = max(float(np.max(np.abs(mix_l))), float(np.max(np.abs(mix_r))), 1e-9)
    norm = (10.0 ** (-1.5 / 20.0)) / peak
    stereo = np.stack([mix_l * norm, mix_r * norm], axis=1)
    pcm = np.clip(stereo * 32767.0, -32768.0, 32767.0).astype("<i2")

    out_wav = pkg_dir / "primes_ford_butterfly.wav"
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
