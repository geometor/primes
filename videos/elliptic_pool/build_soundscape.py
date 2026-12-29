"""Build frame-locked timeline.js and narrated 48 kHz stereo audio for PRIMER 02.

Single source of truth:
    narration.json + narration.wav -> timeline.js + motion.json + primes_elliptic_pool.wav

Shares PRIMER 00's exact octave-folded 1760/k Hz composite chord vocabulary so all three
primers form one cohesive acoustic observatory.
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


def _fold_freq(k: int) -> float:
    """Fold ``1760 / k`` Hz into ``[110, 880]`` Hz — exact PRIMER 00 One Ring tuning."""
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


def _add_one_ring_chord(
    buf_l: np.ndarray,
    buf_r: np.ndarray,
    start_sec: float,
    divisors: list[int],
    amp: float = 0.22,
    *,
    dur_sec: float = 1.5,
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
    subs = seg.get("subsegments", [])
    if idx < len(subs):
        return float(subs[idx]["start_sec"])
    return float(seg["start_sec"]) + frac * (float(seg["end_sec"]) - float(seg["start_sec"]))


def _sub_end(seg: dict[str, Any], idx: int, frac: float = 1.0) -> float:
    subs = seg.get("subsegments", [])
    if idx < len(subs):
        return float(subs[idx]["end_sec"])
    return float(seg["start_sec"]) + frac * (float(seg["end_sec"]) - float(seg["start_sec"]))


def build_timeline(manifest: dict[str, Any]) -> dict[str, Any]:
    """Derive exact frame-locked movement boundaries and cues from ``narration.json``."""
    segs = manifest["segments"]
    if len(segs) != 6:
        raise ValueError(f"Expected 6 narration segments for elliptic_pool, got {len(segs)}")

    total_nar = float(manifest["total_duration_sec"])
    duration = round(total_nar + TAIL_SEC, 3)
    ids = [
        "01_split_center",
        "02_nested_sieves",
        "03_hyperbolic_caustics",
        "04_eccentricity_sweep",
        "05_point_to_edge",
        "06_flatland_synthesis",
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

    # Movement I: Split circle -> ellipse -> optical ray focus
    m1_split_t = round(_sub_start(s0, 1, 0.33), 3)
    m1_opt_t = round(_sub_start(s0, 2, 0.64), 3)

    # Movement II: t = 6 (sub[1]), t = 12 (sub[1] mid), t = 13 (sub[2])
    m2_s1_start = _sub_start(s1, 1, 0.35)
    m2_s1_end = _sub_end(s1, 1, 0.68)
    m2_t6 = round(m2_s1_start, 3)
    m2_t12 = round(m2_s1_start + 0.42 * (m2_s1_end - m2_s1_start), 3)
    m2_t13 = round(_sub_start(s1, 2, 0.72), 3)
    m2_beats = [
        {"t_val": 6, "t": m2_t6},
        {"t_val": 12, "t": m2_t12},
        {"t_val": 13, "t": m2_t13},
    ]

    # Movement III: Confocal hyperbolic butterfly caustics
    m3_span = max(1.0, float(movements[2]["end"]) - float(s2["start_sec"]) - 0.6)
    m3_steps = [
        round(float(s2["start_sec"]) + 0.25 + i * (m3_span / 4.0), 3)
        for i in range(4)
    ]

    # Movement IV: Eccentricity sweep at t = 29
    m4_s1 = _sub_start(s3, 1, 0.34)
    m4_s2 = _sub_start(s3, 2, 0.56)
    m4_end = float(movements[3]["end"])
    m4_span = max(2.0, m4_end - m4_s2 - 0.6)
    m4_ecc_stops = [
        {"e": 0.0, "t": round(m4_s1, 3), "label": "CIRCLE"},
        {"e": 0.5, "t": round(m4_s2, 3), "label": "VESICA 1/2"},
        {"e": 0.6, "t": round(m4_s2 + 0.32 * m4_span, 3), "label": "3-4-5"},
        {"e": 0.82, "t": round(m4_s2 + 0.68 * m4_span, 3), "label": "FLAT 0.82"},
        {"e": 0.6, "t": round(m4_end - 1.4, 3), "label": "3-4-5"},
    ]

    # Movement V: Point -> Edge R(t1)*R(t2) + twin-focus ellipse ((11,13) right at sub[2])
    m5_s0 = _sub_start(s4, 0, 0.0)
    m5_s1 = _sub_start(s4, 1, 0.34)
    m5_s2 = _sub_start(s4, 2, 0.64)
    m5_end = float(movements[4]["end"])
    m5_pairs = [
        {"p1": 3, "p2": 5, "t": round(m5_s0 + 0.2, 3)},
        {"p1": 5, "p2": 7, "t": round(m5_s1, 3)},
        {"p1": 11, "p2": 13, "t": round(m5_s2, 3)},
        {"p1": 17, "p2": 19, "t": round(m5_s2 + 0.42 * (m5_end - m5_s2), 3)},
        {"p1": 29, "p2": 31, "t": round(m5_s2 + 0.78 * (m5_end - m5_s2), 3)},
    ]

    # Movement VI: Dimensional ladder -> circumpunct
    m6_s0_start = _sub_start(s5, 0, 0.0)
    m6_s0_end = _sub_end(s5, 0, 0.62)
    m6_step = max(0.6, (m6_s0_end - m6_s0_start) / 4.0)
    m6_ladder = [round(m6_s0_start + i * m6_step, 3) for i in range(4)]
    m6_finale = round(_sub_start(s5, 1, 0.68), 3)

    return {
        "film": "PRIMER 02 · THE ELLIPTIC POOL",
        "duration": duration,
        "thumb_sec": round(m5_s2 + 1.0, 3),
        "movements": movements,
        "cues": {
            "m1_split_t": m1_split_t,
            "m1_opt_t": m1_opt_t,
            "m2_beats": m2_beats,
            "m3_steps": m3_steps,
            "m4_ecc_stops": m4_ecc_stops,
            "m5_pairs": m5_pairs,
            "m6_ladder_steps": m6_ladder,
            "m6_finale_start": m6_finale,
        },
    }


def build_soundscape(pkg_dir: Path = PKG_DIR) -> Path:
    """Emit ``timeline.js``, update ``motion.json``, and render ``primes_elliptic_pool.wav``."""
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

    (pkg_dir / "timeline.js").write_text(
        f"window.GEOMETOR_TIMELINE = {json.dumps(tl, indent=2)};\n",
        encoding="utf-8",
    )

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

    # Movement I: Circle -> split foci -> optical convergence bell
    _add_click(cue_l, cue_r, float(cues["m1_split_t"]), 1120.0, 0.12)
    _add_tone(cue_l, cue_r, float(cues["m1_split_t"]), 2.2, 264.0, 0.14, pan=-0.35, kind="harp")
    _add_tone(cue_l, cue_r, float(cues["m1_split_t"]), 2.2, 396.0, 0.14, pan=0.35, kind="harp")
    _add_tone(cue_l, cue_r, float(cues["m1_opt_t"]), 2.6, 528.0, 0.18, kind="bell", decay=2.0)

    # Movement II: 6 & 12 pronic/composite 1760/k chords, 13 pure silence -> emerald shimmer
    for item in cues["m2_beats"]:
        tv = int(item["t_val"])
        ts = float(item["t"])
        if tv == 6:
            _add_one_ring_chord(cue_l, cue_r, ts, [2, 3], amp=0.22, dur_sec=1.5)
        elif tv == 12:
            _add_one_ring_chord(cue_l, cue_r, ts, [2, 3, 4, 6], amp=0.26, dur_sec=1.65)
        else:
            _add_tone(cue_l, cue_r, ts + 0.35, 2.8, 528.0, 0.19, kind="bell", decay=1.7)
            _add_tone(cue_l, cue_r, ts + 0.35, 2.4, 792.0, 0.10, kind="sine", decay=2.1)

    # Movement III: Confocal hyperbolic caustic harp pulses
    _add_drone(
        drone_l,
        drone_r,
        float(movs[2]["start"]),
        float(movs[2]["end"]),
        [(110.0, 0.55), (165.0, 0.38), (220.0, 0.25)],
        0.08,
        fade=1.4,
    )
    for i, ts in enumerate(cues["m3_steps"]):
        _add_tone(
            cue_l,
            cue_r,
            float(ts),
            2.1,
            264.0 * (1.0 + i * 0.25),
            0.11,
            kind="harp",
            pan=-0.4 + i * 0.27,
            decay=2.9,
        )

    # Movement IV: Eccentricity sweep clicks & golden peaks at 0.50 / 0.60
    for i, stop in enumerate(cues["m4_ecc_stops"]):
        ts = float(stop["t"])
        e_val = float(stop["e"])
        _add_click(cue_l, cue_r, ts, 980.0 + i * 130.0, 0.095)
        if 0.49 <= e_val <= 0.61:
            _add_tone(cue_l, cue_r, ts + 0.04, 2.0, 396.0, 0.13, kind="bell", decay=2.3)

    # Movement V: Point -> Edge twin prime pairs
    _add_drone(
        drone_l,
        drone_r,
        float(movs[4]["start"]),
        float(movs[4]["end"]),
        [(132.0, 0.5), (198.0, 0.35), (264.0, 0.25)],
        0.075,
        fade=1.4,
    )
    for i, pr in enumerate(cues["m5_pairs"]):
        ts = float(pr["t"])
        f_base = 330.0 + i * 44.0
        _add_click(cue_l, cue_r, ts, 1480.0, 0.085, pan=-0.3)
        _add_tone(cue_l, cue_r, ts + 0.02, 1.8, f_base, 0.11, pan=-0.35, kind="bell", decay=2.6)
        _add_tone(
            cue_l,
            cue_r,
            ts + 0.10,
            1.8,
            f_base * 1.125,
            0.11,
            pan=0.35,
            kind="bell",
            decay=2.6,
        )

    # Movement VI: 0D -> 1D -> 2D -> 3D ladder -> warm circumpunct chord
    for bi, f in enumerate((264.0, 330.0, 396.0, 528.0)):
        _add_tone(
            cue_l, cue_r, float(cues["m6_ladder_steps"][bi]), 2.2, f, 0.13, kind="bell", decay=2.0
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

    out_wav = pkg_dir / "primes_elliptic_pool.wav"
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
