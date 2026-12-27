"""Build frame-locked timeline.js and narrated 48 kHz stereo audio for THE PRIME MECHANISM (v3).

Single source of truth:
    narration.json + narration.wav -> timeline.js + motion.json + primes_mechanism.wav

Both ``mechanism.html`` and the procedural machine SFX read the exact same cue timestamps
emitted to ``timeline.js``, guaranteeing 0.000 s audio/visual drift while ducking ambient beds
cleanly under Argon III-C's narration.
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
    sq = voice * voice
    kernel = np.ones(win, dtype=np.float64) / win
    rms = np.sqrt(np.maximum(0.0, np.convolve(sq, kernel, mode="same")))
    peak_rms = max(float(np.percentile(rms, 95)), 1e-4)
    env = np.clip((rms - 0.06 * peak_rms) / (0.45 * peak_rms), 0.0, 1.0)
    smooth_win = max(1, int(SR * 0.14))
    smooth_k = np.ones(smooth_win, dtype=np.float64) / smooth_win
    return np.clip(np.convolve(env, smooth_k, mode="same") * 1.15, 0.0, 1.0)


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
    """Stamp a single enveloped harmonic note onto the stereo buffer."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    n = min(n_samples - i0, int(round(dur_sec * SR)))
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
    else:
        sig = (2.0 / np.pi) * np.arcsin(np.sin(2.0 * np.pi * freq * t))

    env = np.minimum(1.0, t / 0.008) * np.exp(-decay * t)
    env *= np.minimum(1.0, (dur_sec - t) / 0.025)
    sig *= amp * env
    p = max(-1.0, min(1.0, pan))
    gl = math.sqrt(0.5 * (1.0 - p))
    gr = math.sqrt(0.5 * (1.0 + p))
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
    """Stamp a short percussive woodblock / escapement / gear-ratchet tick."""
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
    """Add a soft stereo harmonic bed across ``[start_sec, end_sec]``."""
    n_samples = buf_l.shape[0]
    i0 = max(0, int(round(start_sec * SR)))
    i1 = min(n_samples, int(round(end_sec * SR)))
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n, dtype=np.float64) / SR
    dur = (i1 - i0) / SR
    f_eff = min(fade, max(0.05, dur * 0.45))
    env = np.minimum(1.0, t / f_eff) * np.minimum(1.0, (dur - t) / f_eff)
    sig_l = np.zeros(n, dtype=np.float64)
    sig_r = np.zeros(n, dtype=np.float64)
    for idx, (f, w) in enumerate(freqs):
        det = 0.35 if idx % 2 == 0 else -0.35
        sig_l += w * np.sin(2.0 * np.pi * (f + det) * t)
        sig_r += w * np.sin(2.0 * np.pi * (f - det) * t)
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
    if len(segs) != 8:
        raise ValueError(f"Expected 8 narration segments for prime_mechanism, got {len(segs)}")

    total_nar = float(manifest["total_duration_sec"])
    duration = round(total_nar + TAIL_SEC, 3)
    ids = [
        "01_sieve_to_ring",
        "02_ring_to_ford",
        "03_ford_butterfly",
        "04_stone_water",
        "05_disk_balance",
        "06_galaxies",
        "07_wheels_caustics",
        "08_unison",
    ]
    movements = []
    for i, seg in enumerate(segs):
        start_s = 0.0 if i == 0 else float(seg["start_sec"])
        end_s = duration if i == 7 else float(segs[i + 1]["start_sec"])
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

    s0, s1, s2, s3, s4, s5, s6, s7 = segs

    # Movement I: beats 2..11 across sub[0..1], 12 at sub[2], 13 at sub[3]
    m1_t12 = _sub_start(s0, 2, 0.58)
    m1_t13 = _sub_start(s0, 3, 0.78)
    m1_step = (m1_t12 - float(s0["start_sec"]) - 0.55) / 10.0
    m1_steps = [
        {"n": n, "t": round(float(s0["start_sec"]) + 0.12 + i * m1_step, 3)}
        for i, n in enumerate(range(2, 12))
    ]
    m1_steps.append({"n": 12, "t": round(m1_t12, 3)})
    m1_steps.append({"n": 13, "t": round(m1_t13, 3)})

    # Movement II: Ring -> Ford (12 at sub[1], 13 at sub[2])
    m2_t12 = _sub_start(s1, 1, 0.36)
    m2_t13 = _sub_start(s1, 2, 0.68)
    m2_span = max(1.0, m2_t13 - float(s1["start_sec"]))
    n_esc = max(12, int(m2_span / 0.42))
    m2_escapements = [
        round(float(s1["start_sec"]) + 0.15 + k * (m2_span / n_esc), 3) for k in range(n_esc)
    ]

    # Movement III: Ford <-> Butterfly (1/2 EXACTLY at sub[1].start_sec)
    m3_half_t = _sub_start(s2, 1, 0.38)
    m3_s2_t = _sub_start(s2, 2, 0.66)
    m3_end_t = float(movements[2]["end"])
    m3_pre_step = (m3_half_t - float(s2["start_sec"])) / 3.0
    m3_post_step = max(0.4, (m3_end_t - m3_s2_t) / 3.0)
    m3_milestones = [
        {"p": 1, "q": 4, "a": 0.25, "t": round(float(s2["start_sec"]), 3)},
        {
            "p": 1,
            "q": 3,
            "a": round(1.0 / 3.0, 6),
            "t": round(float(s2["start_sec"]) + m3_pre_step, 3),
        },
        {"p": 2, "q": 5, "a": 0.4, "t": round(float(s2["start_sec"]) + 2.0 * m3_pre_step, 3)},
        {"p": 1, "q": 2, "a": 0.5, "t": round(m3_half_t, 3)},
        {"p": 3, "q": 5, "a": 0.6, "t": round(m3_s2_t, 3)},
        {"p": 2, "q": 3, "a": round(2.0 / 3.0, 6), "t": round(m3_s2_t + m3_post_step, 3)},
        {"p": 3, "q": 4, "a": 0.75, "t": round(m3_s2_t + 2.0 * m3_post_step, 3)},
    ]

    # Movement IV: Stone & Water (113 at sub[0], 121 at sub[1], 127 at sub[2])
    m4_113 = _sub_start(s3, 0, 0.0)
    m4_121 = _sub_start(s3, 1, 0.36)
    m4_127 = _sub_start(s3, 2, 0.70)
    d_a = (m4_121 - m4_113) / 4.0
    d_b = (m4_127 - m4_121) / 3.0
    m4_beats = [
        {"n": 113, "t": round(m4_113, 3)},
        {"n": 115, "t": round(m4_113 + d_a, 3)},
        {"n": 117, "t": round(m4_113 + 2.0 * d_a, 3)},
        {"n": 119, "t": round(m4_113 + 3.0 * d_a, 3)},
        {"n": 121, "t": round(m4_121, 3)},
        {"n": 123, "t": round(m4_121 + d_b, 3)},
        {"n": 125, "t": round(m4_121 + 2.0 * d_b, 3)},
        {"n": 127, "t": round(m4_127, 3)},
    ]

    # Movement V: Disk & Balance
    m5_s0_start = _sub_start(s4, 0, 0.0)
    m5_s0_end = _sub_end(s4, 0, 0.36)
    m5_step = max(0.3, (m5_s0_end - m5_s0_start) / 7.0)
    m5_horocycles = [{"q": q, "t": round(m5_s0_start + (q - 1) * m5_step, 3)} for q in range(1, 8)]
    m5_pend_start = _sub_start(s4, 1, 0.36)
    m5_pend_end = float(movements[4]["end"]) - 0.15
    m5_pendulums: list[float] = []
    cur = m5_pend_start
    while cur < m5_pend_end:
        m5_pendulums.append(round(cur, 3))
        cur += 0.55

    # Movement VI: Galaxies
    m6_vogel_start = _sub_start(s5, 1, 0.50)
    m6_vogel_end = _sub_end(s5, 1, 0.96)
    m6_vogel_lock = round(max(m6_vogel_start + 1.0, m6_vogel_end - 0.6), 3)
    m6_pulsars: list[float] = []
    cur = float(s5["start_sec"]) + 0.12
    while cur < float(movements[5]["end"]) - 0.15:
        m6_pulsars.append(round(cur, 3))
        cur += 0.34

    # Movement VII: Wheels & Caustics
    m7_s0_start = _sub_start(s6, 0, 0.0)
    m7_s0_end = _sub_end(s6, 0, 0.38)
    m7_w_step = max(0.4, (m7_s0_end - m7_s0_start) / 3.0)
    m7_wheels = [
        {"M": 6, "t": round(m7_s0_start, 3)},
        {"M": 30, "t": round(m7_s0_start + m7_w_step, 3)},
        {"M": 210, "t": round(m7_s0_start + 2.0 * m7_w_step, 3)},
    ]
    m7_114_start = _sub_start(s6, 2, 0.62)
    m7_s2_end = _sub_end(s6, 2, 0.96)
    m7_113_back = round(m7_114_start + 0.58 * max(1.0, m7_s2_end - m7_114_start), 3)

    # Movement VIII: Unison -> Circumpunct
    m8_s0_start = _sub_start(s7, 0, 0.0)
    m8_s0_end = _sub_end(s7, 0, 0.62)
    m8_step = max(0.8, (m8_s0_end - m8_s0_start) / 4.0)
    m8_beats = [
        {"n": n, "t": round(m8_s0_start + bi * m8_step, 3)}
        for bi, n in enumerate((113, 115, 121, 127))
    ]
    m8_finale = round(_sub_start(s7, 1, 0.68), 3)

    return {
        "film": "THE PRIME MECHANISM",
        "duration": duration,
        "thumb_sec": round(m3_half_t + 0.35, 3),
        "movements": movements,
        "cues": {
            "m1_steps": m1_steps,
            "m1_t12": round(m1_t12, 3),
            "m1_t13": round(m1_t13, 3),
            "m2_t12": round(m2_t12, 3),
            "m2_t13": round(m2_t13, 3),
            "m2_escapements": m2_escapements,
            "m3_milestones": m3_milestones,
            "m4_beats": m4_beats,
            "m5_horocycles": m5_horocycles,
            "m5_pendulums": m5_pendulums,
            "m6_vogel_start": round(m6_vogel_start, 3),
            "m6_vogel_lock": m6_vogel_lock,
            "m6_pulsars": m6_pulsars,
            "m7_wheels": m7_wheels,
            "m7_114_start": round(m7_114_start, 3),
            "m7_113_back": m7_113_back,
            "m8_beats": m8_beats,
            "m8_finale_start": m8_finale,
        },
    }


def build_soundscape(pkg_dir: Path = PKG_DIR) -> Path:
    """Emit ``timeline.js``, update ``motion.json``, and render ``primes_mechanism.wav``."""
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

    # Write timeline.js (single source of truth for mechanism.html)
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

    # Separate drone bed and crisp event cue buffers
    rng = np.random.default_rng(113)
    drone_l = np.zeros(n_samples, dtype=np.float64)
    drone_r = np.zeros(n_samples, dtype=np.float64)
    cue_l = np.zeros(n_samples, dtype=np.float64)
    cue_r = np.zeros(n_samples, dtype=np.float64)

    # Subtle room-tone bed across entire film
    _add_drone(drone_l, drone_r, 0.0, duration, [(66.0, 0.6), (132.0, 0.25)], 0.055, fade=2.5)

    # Movement I: woodblocks + One Ring pulses locked to m1_steps
    for i, step in enumerate(cues["m1_steps"]):
        n = int(step["n"])
        ts = float(step["t"])
        if n == 12:
            _add_tone(cue_l, cue_r, ts, 1.0, 132.0, 0.30, pan=0.1, kind="tri", decay=4.0)
            _add_tone(cue_l, cue_r, ts, 1.0, 198.0, 0.24, pan=-0.1, kind="tri", decay=4.5)
            _add_tone(cue_l, cue_r, ts + 0.04, 0.75, 293.66, 0.16, pan=0.3, decay=5.5)
        elif n == 13:
            _add_tone(cue_l, cue_r, ts, 2.2, 528.0, 0.26, pan=0.0, kind="bell", decay=2.0)
        elif n in (2, 3, 5, 7, 11):
            _add_tone(
                cue_l,
                cue_r,
                ts,
                0.65,
                528.0 if n == 11 else 264.0 * (1.0 + i * 0.04),
                0.15,
                kind="bell",
                pan=-0.25,
            )
        else:
            _add_click(cue_l, cue_r, ts, 420.0, 0.17, pan=-0.35)
            _add_tone(cue_l, cue_r, ts, 0.28, 110.0, 0.15, pan=0.25, decay=11.0)

    # Movement II: brass escapements + 12 collision + 13 emerald bell
    for k, ts in enumerate(cues["m2_escapements"]):
        _add_click(
            cue_l,
            cue_r,
            float(ts),
            1480.0 + (k % 4) * 180.0,
            0.065,
            pan=-0.4 + 0.8 * (k % 5) / 4.0,
        )
    _add_tone(cue_l, cue_r, float(cues["m2_t12"]), 0.95, 98.0, 0.26, kind="tri", decay=4.8)
    _add_tone(cue_l, cue_r, float(cues["m2_t12"]), 0.85, 146.8, 0.18, kind="tri", decay=5.2)
    _add_tone(cue_l, cue_r, float(cues["m2_t13"]), 2.8, 528.0, 0.26, kind="bell", decay=1.8)
    _add_tone(cue_l, cue_r, float(cues["m2_t13"]), 2.6, 792.0, 0.13, kind="sine", decay=2.2)

    # Movement III: Ford <-> Butterfly Harper q-partial bells locked to m3_milestones
    _add_drone(
        drone_l,
        drone_r,
        float(movs[2]["start"]),
        float(movs[2]["end"]),
        [(132.0, 0.4), (264.0, 0.25), (396.0, 0.20)],
        0.06,
        fade=1.4,
    )
    for mi, ms in enumerate(cues["m3_milestones"]):
        ts = float(ms["t"])
        q_val = int(ms["q"])
        _add_click(cue_l, cue_r, ts, 1600.0 + q_val * 120.0, 0.08, pan=-0.4 + mi * 0.13)
        base_f = 264.0 if q_val % 2 == 1 else 330.0
        for b in range(q_val):
            ratio = 1.0 + (b / max(1, q_val - 1)) * 1.0
            _add_tone(
                cue_l,
                cue_r,
                ts + b * 0.04,
                1.5,
                base_f * ratio,
                0.11 / math.sqrt(q_val),
                kind="bell",
                pan=-0.5 + b / max(1, q_val - 1),
                decay=2.8,
            )

    # Movement IV: Stone & Water parabola harp locked to m4_beats
    harp_scale = [196.0, 220.0, 261.63, 293.66, 329.63, 392.0]
    for bi, beat in enumerate(cues["m4_beats"]):
        n = int(beat["n"])
        ts = float(beat["t"])
        if n in (113, 127):
            _add_tone(cue_l, cue_r, ts, 2.0, 528.0, 0.22, kind="bell", decay=2.0)
            _add_tone(cue_l, cue_r, ts, 1.9, 264.0, 0.14, kind="harp", decay=2.4)
        elif n == 121:
            _add_tone(cue_l, cue_r, ts, 1.6, 220.0, 0.24, kind="harp", decay=2.6)
            _add_tone(cue_l, cue_r, ts + 0.08, 1.5, 330.0, 0.17, kind="harp", decay=2.8)
        else:
            for j in range(3):
                f = harp_scale[(bi + j) % len(harp_scale)]
                _add_tone(
                    cue_l,
                    cue_r,
                    ts + j * 0.07,
                    0.9,
                    f,
                    0.12,
                    kind="harp",
                    pan=-0.4 + j * 0.4,
                    decay=3.8,
                )
            _add_click(cue_l, cue_r, ts, 720.0, 0.09, pan=0.35)
    i0, i1 = int(float(movs[3]["start"]) * SR), int(float(movs[3]["end"]) * SR)
    noise = rng.normal(0.0, 0.018, max(0, i1 - i0))
    if noise.size > 0:
        smooth = np.convolve(noise, np.ones(48) / 48.0, mode="same")
        t_m4 = np.arange(noise.size, dtype=np.float64) / SR
        rush_env = 0.55 + 0.45 * np.sin(2.0 * np.pi * 0.25 * t_m4)
        drone_l[i0:i1] += smooth * rush_env
        drone_r[i0:i1] += np.roll(smooth, 120) * rush_env

    # Movement V: Disk & Balance horocycle steps + Mertens pendulum ticks
    _add_drone(
        drone_l,
        drone_r,
        float(movs[4]["start"]),
        float(movs[4]["end"]),
        [(110.0, 0.7), (165.0, 0.42), (220.0, 0.18)],
        0.09,
        fade=1.5,
    )
    for hor in cues["m5_horocycles"]:
        _add_tone(
            cue_l,
            cue_r,
            float(hor["t"]),
            0.9,
            198.0 + int(hor["q"]) * 38.0,
            0.10,
            kind="sine",
            decay=4.2,
        )
    for k, ts in enumerate(cues["m5_pendulums"]):
        _add_click(
            cue_l,
            cue_r,
            float(ts),
            640.0 if k % 2 == 0 else 860.0,
            0.07,
            pan=-0.35 if k % 2 == 0 else 0.35,
        )

    # Movement VI: Galaxies pulsar arpeggio + golden lock swell
    arp = [264.0, 330.0, 396.0, 528.0, 660.0, 792.0]
    for k, ts in enumerate(cues["m6_pulsars"]):
        f = arp[k % len(arp)] * (1.0 if k % 8 != 7 else 1.5)
        _add_tone(
            cue_l,
            cue_r,
            float(ts),
            0.36,
            f,
            0.068,
            kind="sine",
            pan=math.sin(k * 0.45) * 0.65,
            decay=7.5,
        )
    _add_tone(cue_l, cue_r, float(cues["m6_vogel_lock"]), 2.2, 528.0, 0.18, kind="bell", decay=2.0)
    _add_drone(
        drone_l,
        drone_r,
        float(cues["m6_vogel_start"]),
        float(movs[5]["end"]),
        [(264.0, 0.5), (396.0, 0.35), (528.0, 0.28)],
        0.075,
        fade=1.6,
    )

    # Movement VII: Primorial wheel engagements + 114 fracture / 113 lock
    wheel_cfg = {6: (6, 980.0), 30: (12, 1240.0), 210: (18, 1520.0)}
    for wh in cues["m7_wheels"]:
        count, freq = wheel_cfg[int(wh["M"])]
        base_t = float(wh["t"])
        for j in range(count):
            _add_click(cue_l, cue_r, base_t + j * (1.1 / count), freq, 0.08, pan=-0.45)
    _add_drone(
        drone_l,
        drone_r,
        float(movs[6]["start"]),
        float(movs[6]["end"]),
        [(132.0, 0.65), (198.0, 0.45), (264.0, 0.38), (396.0, 0.28), (528.0, 0.16)],
        0.10,
        fade=1.8,
    )
    _add_drone(
        cue_l,
        cue_r,
        float(cues["m7_114_start"]),
        float(cues["m7_113_back"]),
        [(140.0, 0.45), (205.0, 0.35)],
        0.09,
        fade=0.25,
    )
    _add_tone(cue_l, cue_r, float(cues["m7_113_back"]), 1.8, 528.0, 0.18, kind="bell", decay=2.4)

    # Movement VIII: Unison beats + 528 Hz circumpunct tail decay
    for beat in cues["m8_beats"]:
        n = int(beat["n"])
        ts = float(beat["t"])
        if n in (113, 127):
            _add_tone(cue_l, cue_r, ts, 2.0, 264.0, 0.14, kind="harp", decay=2.0)
            _add_tone(cue_l, cue_r, ts, 2.2, 528.0, 0.22, kind="bell", decay=1.7)
            _add_tone(cue_l, cue_r, ts, 2.0, 792.0, 0.11, kind="sine", decay=2.1)
        else:
            _add_tone(cue_l, cue_r, ts, 0.85, 198.0, 0.16, kind="tri", decay=4.2)
    _add_drone(
        drone_l,
        drone_r,
        float(cues["m8_finale_start"]),
        duration,
        [(264.0, 0.6), (396.0, 0.35), (528.0, 0.45)],
        0.16,
        fade=1.0,
    )

    # Load voice, normalize voice peak, and duck beds cleanly around speech
    voice = _load_narration_48k(nar_wav, n_samples)
    v_peak = max(float(np.max(np.abs(voice))), 1e-6)
    voice *= 0.88 / v_peak
    v_env = _voice_activity_env(voice)

    drone_gain = 1.0 - 0.65 * v_env
    cue_gain = 1.0 - 0.33 * v_env
    bed_scale = 0.52
    cue_scale = 0.62

    mix_l = voice + drone_l * drone_gain * bed_scale + cue_l * cue_gain * cue_scale
    mix_r = voice + drone_r * drone_gain * bed_scale + cue_r * cue_gain * cue_scale

    peak = max(float(np.max(np.abs(mix_l))), float(np.max(np.abs(mix_r))), 1e-9)
    norm = (10.0 ** (-1.5 / 20.0)) / peak
    stereo = np.stack([mix_l * norm, mix_r * norm], axis=1)
    pcm = np.clip(stereo * 32767.0, -32768.0, 32767.0).astype("<i2")

    out_wav = pkg_dir / "primes_mechanism.wav"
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
