"""Render an HD MP4 animation + synthesized subharmonic bell audio of
Mac Baconai's "One Ring to Rule Them All" concentric ripples & Euler phase ring.

Outputs:
  scratch/one_ring_audio.wav
  plates/one_ring_ripples.mp4  (1600x900, 30fps, H.264 + AAC, 34.0s)
"""

from __future__ import annotations

import math
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
OUT_DIR = Path(__file__).resolve().parent / "output"
OUT_DIR.mkdir(parents=True, exist_ok=True)

WAV_PATH = OUT_DIR / "one_ring_audio.wav"
MP4_PATH = OUT_DIR / "one_ring_ripples.mp4"

# ---------------------------------------------------------------------------
# Video & Audio Specs
# ---------------------------------------------------------------------------
OUT_W, OUT_H = 1600, 900
SS = 1.5
W, H = int(OUT_W * SS), int(OUT_H * SS)  # 2400 x 1350 supersampled
FPS = 30
TOTAL_SECONDS = 34.0
TOTAL_FRAMES = int(round(TOTAL_SECONDS * FPS))  # 1020 frames
SAMPLE_RATE = 44100

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
PRIME_SET = set(PRIMES)

# ---------------------------------------------------------------------------
# GEOMETOR Studio Broadcast Dark Theme Palette (#0b0e15)
# ---------------------------------------------------------------------------
BG = (11, 14, 21)             # #0b0e15
PANEL_BG = (18, 22, 33)       # #121621
INK = (232, 227, 216)         # #e8e3d8
MUTED = (148, 163, 184)       # #94a3b8
BORDER = (44, 52, 70)         # #2c3446
GOLD = (232, 184, 90)         # #e8b85a
GOLD_SOFT = (46, 39, 25)
TEAL = (56, 189, 248)         # #38bdf8
BLUE = (96, 165, 250)         # #60a5fa
EMERALD = (94, 194, 126)      # #5ec27e
EMERALD_SOFT = (20, 46, 34)
ROSE = (251, 113, 133)        # #fb7185
ROSE_SOFT = (54, 22, 33)

# ---------------------------------------------------------------------------
# Fonts (DejaVu)
# ---------------------------------------------------------------------------
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def load_font(name: str, size_px: float) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), max(8, int(round(size_px * SS))))


F_TITLE_LG = load_font("DejaVuSerif-Bold.ttf", 48)
F_TITLE_SUB = load_font("DejaVuSerif-Italic.ttf", 22)
F_TITLE_META = load_font("DejaVuSans.ttf", 16)

F_HDR = load_font("DejaVuSerif-Bold.ttf", 26)
F_HDR_SUB = load_font("DejaVuSerif-Italic.ttf", 15)
F_PANEL = load_font("DejaVuSerif-Bold.ttf", 20)
F_BADGE = load_font("DejaVuSerif-Bold.ttf", 17)
F_MONO_LG = load_font("DejaVuSansMono-Bold.ttf", 18)
F_MONO = load_font("DejaVuSansMono.ttf", 15)
F_MONO_SM = load_font("DejaVuSansMono.ttf", 13)
F_MONO_SM_B = load_font("DejaVuSansMono-Bold.ttf", 13)
F_LEGEND = load_font("DejaVuSans.ttf", 14)


def proper_divisors(n: int) -> list[int]:
    return [k for k in range(2, n) if n % k == 0]


def lerp_color(c1: tuple[int, int, int], c2: tuple[int, int, int], a: float) -> tuple[int, int, int]:
    a = max(0.0, min(1.0, a))
    return (
        int(round(c1[0] + (c2[0] - c1[0]) * a)),
        int(round(c1[1] + (c2[1] - c1[1]) * a)),
        int(round(c1[2] + (c2[2] - c1[2]) * a)),
    )


def draw_dashed_circle(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    r: float,
    color: tuple[int, int, int],
    width: int,
    dash_px: float = 10.0,
    gap_px: float = 7.0,
) -> None:
    if r < 2:
        return
    circumference = 2.0 * math.pi * r
    seg_px = (dash_px + gap_px) * SS
    n_seg = max(8, int(round(circumference / seg_px)))
    step_deg = 360.0 / n_seg
    dash_deg = step_deg * (dash_px / (dash_px + gap_px))
    bbox = [cx - r, cy - r, cx + r, cy + r]
    for i in range(n_seg):
        a0 = i * step_deg
        draw.arc(bbox, start=a0, end=a0 + dash_deg, fill=color, width=width)


def draw_dashed_line(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    color: tuple[int, int, int],
    width: int,
    dash: float = 7.0,
    gap: float = 6.0,
) -> None:
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    ux, uy = dx / dist, dy / dist
    d_s, g_s = dash * SS, gap * SS
    pos = 0.0
    while pos < dist:
        end = min(dist, pos + d_s)
        draw.line(
            [(x0 + ux * pos, y0 + uy * pos), (x0 + ux * end, y0 + uy * end)],
            fill=color,
            width=width,
        )
        pos += d_s + g_s


def draw_circumpunct(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, color: tuple[int, int, int]) -> None:
    w = max(2, int(round(2.0 * SS)))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=w)
    dr = r * 0.22
    draw.ellipse([cx - dr, cy - dr, cx + dr, cy + dr], fill=color)


def draw_diamond(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    r: float,
    fill: tuple[int, int, int],
    outline: tuple[int, int, int],
    width: int,
) -> None:
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    draw.polygon(pts, fill=fill, outline=outline)
    draw.line(pts + [pts[0]], fill=outline, width=width)


def text_center(draw: ImageDraw.ImageDraw, cx: float, cy: float, text: str, font, fill) -> None:
    draw.text((cx, cy), text, font=font, fill=fill, anchor="mm")


# ---------------------------------------------------------------------------
# Audio Synthesis: Subharmonic Bell Chords on Composites, Silence on Primes
# ---------------------------------------------------------------------------
def synthesize_audio() -> None:
    n_samples = int(round(TOTAL_SECONDS * SAMPLE_RATE))
    stereo = np.zeros((n_samples, 2), dtype=np.float64)

    for beat in range(2, 32):
        divs = proper_divisors(beat)
        if not divs:
            # Prime beat: pure acoustic silence!
            continue

        start_idx = int(round(beat * SAMPLE_RATE))
        dur_sec = 1.6
        dur_len = min(int(round(dur_sec * SAMPLE_RATE)), n_samples - start_idx)
        if dur_len <= 0:
            continue

        tt = np.arange(dur_len, dtype=np.float64) / SAMPLE_RATE
        # Smooth attack (6 ms) + exponential bell decay
        attack = np.minimum(1.0, tt / 0.006)
        env = attack * np.exp(-tt / 0.55)
        amp_scale = 0.30 / math.sqrt(len(divs))

        for idx, k in enumerate(divs):
            f0 = 1760.0 / k
            voice = (
                np.sin(2.0 * math.pi * f0 * tt)
                + 0.25 * np.sin(2.0 * math.pi * 2.0 * f0 * tt) * np.exp(-tt / 0.30)
                + 0.08 * np.sin(2.0 * math.pi * 3.0 * f0 * tt) * np.exp(-tt / 0.18)
            ) * env * amp_scale

            # Gentle stereo pan across L/R
            if len(divs) == 1:
                pan = 0.0
            else:
                pan = -0.58 + 1.16 * (idx / (len(divs) - 1))
            gain_l = math.cos((pan + 1.0) * math.pi / 4.0)
            gain_r = math.sin((pan + 1.0) * math.pi / 4.0)
            stereo[start_idx : start_idx + dur_len, 0] += voice * gain_l
            stereo[start_idx : start_idx + dur_len, 1] += voice * gain_r

    # Soft normalize to -2 dBFS (~0.79)
    peak = float(np.max(np.abs(stereo)))
    if peak > 1e-9:
        stereo = stereo * (0.79 / peak)

    # Gentle fade out over final 0.5s
    fade_len = int(0.5 * SAMPLE_RATE)
    stereo[-fade_len:, :] *= np.linspace(1.0, 0.0, fade_len)[:, None]

    pcm = np.clip(stereo * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(str(WAV_PATH), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())
    print(f"Audio synthesized: {WAV_PATH.name} ({WAV_PATH.stat().st_size:,} bytes)")


# ---------------------------------------------------------------------------
# Frame Renderers
# ---------------------------------------------------------------------------
def render_title_card() -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    cx, cy = W / 2, H / 2

    # Decorative outer hairline frame
    pad = 48 * SS
    draw.rectangle([pad, pad, W - pad, H - pad], outline=BORDER, width=int(2 * SS))

    # Concentric faint parchment rings behind title
    for rr in (200, 265, 330):
        rp = rr * SS
        draw.ellipse([cx - rp, cy - rp, cx + rp, cy + rp], outline=GOLD_SOFT, width=int(2 * SS))

    draw_circumpunct(draw, cx, cy - 135 * SS, 30 * SS, INK)
    text_center(draw, cx, cy - 42 * SS, "One Ring to Rule Them All", F_TITLE_LG, INK)
    text_center(draw, cx, cy + 16 * SS, "Ripples, Phase Chords & the Emergence of Prime Silence", F_TITLE_SUB, MUTED)

    # Hairline rule
    draw.line([(cx - 190 * SS, cy + 56 * SS), (cx + 190 * SS, cy + 56 * SS)], fill=BORDER, width=int(1.5 * SS))

    text_center(
        draw,
        cx,
        cy + 94 * SS,
        "Mac Baconai  ·  GEOMETOR Exact Study  ·  Audio: subharmonic bell at 1760/k Hz (primes = silence)",
        F_TITLE_META,
        MUTED,
    )
    return img


def render_studio_frame(t: float, hold_progress: float = 0.0) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Coordinates (in supersampled px)
    header_h = 104 * SS
    timeline_h = 132 * SS
    stage_top = header_h
    stage_bot = H - timeline_h
    stage_mid_y = (stage_top + stage_bot) * 0.5 + 14 * SS

    pool_cx = W * 0.275
    phase_cx = W * 0.725
    R = 238 * SS

    # Header bar
    draw.rectangle([0, 0, W, header_h], fill=PANEL_BG)
    draw.line([(0, header_h), (W, header_h)], fill=BORDER, width=int(1.5 * SS))
    draw_circumpunct(draw, 54 * SS, 52 * SS, 18 * SS, INK)
    draw.text((88 * SS, 39 * SS), "One Ring to Rule Them All · Ripples & Prime Silence", font=F_HDR, fill=INK, anchor="lm")
    draw.text((88 * SS, 70 * SS), "Pool speed 1/k (disk radius ½)  ·  Phase ring zₖ(t) = e^{2πi(t−k)/k}  ·  Silent beat ⇔ Prime", font=F_HDR_SUB, fill=MUTED, anchor="lm")

    # Determine nearest integer beat event (for crisp pulses)
    # Trigger pulse right on beat and decay over 0.72s forward (and gentle approach 0.14s before)
    last_n = int(math.floor(t))
    next_n = last_n + 1
    ev_n = None
    ev_strength = 0.0
    ev_age = 0.0
    if 2 <= last_n <= 31 and (t - last_n) < 0.76:
        ev_n = last_n
        ev_age = t - last_n
        ev_strength = math.exp(-ev_age / 0.28)
    elif 2 <= next_n <= 31 and (next_n - t) < 0.10:
        ev_n = next_n
        ev_age = 0.0
        ev_strength = max(0.0, 1.0 - (next_n - t) / 0.10) * 0.55

    ev_divs = proper_divisors(ev_n) if ev_n is not None else []
    ev_prime = (ev_n is not None) and (len(ev_divs) == 0)

    # Top-right live beat badge
    badge_x1, badge_x2 = W - 460 * SS, W - 38 * SS
    badge_y1, badge_y2 = 24 * SS, 80 * SS
    if ev_n is not None and ev_strength > 0.16:
        if ev_prime:
            b_fill = lerp_color(PANEL_BG, EMERALD_SOFT, min(1.0, ev_strength * 1.3))
            b_edge = EMERALD
            b_txt = f"BEAT t = {ev_n:2d}  ·  SILENT (PRIME)"
            b_col = EMERALD
        else:
            b_fill = lerp_color(PANEL_BG, ROSE_SOFT, min(1.0, ev_strength * 1.3))
            b_edge = ROSE
            div_str = ",".join(map(str, ev_divs[:5]))
            if len(ev_divs) > 5:
                div_str += "…"
            b_txt = f"BEAT t = {ev_n:2d}  ·  {len(ev_divs)} RETURN{'S' if len(ev_divs) != 1 else ''} {{{div_str}}}"
            b_col = ROSE
    else:
        b_fill = BG
        b_edge = BORDER
        b_txt = f"BEAT t = {t:5.2f}  ·  in transit"
        b_col = MUTED

    draw.rounded_rectangle([badge_x1, badge_y1, badge_x2, badge_y2], radius=10 * SS, fill=b_fill, outline=b_edge, width=int(2 * SS))
    text_center(draw, (badge_x1 + badge_x2) * 0.5, (badge_y1 + badge_y2) * 0.5, b_txt, F_BADGE, b_col)

    # Vertical dashed divider between Pool & Phase Ring
    draw_dashed_line(draw, W * 0.5, stage_top + 28 * SS, W * 0.5, stage_bot - 22 * SS, BORDER, int(1.5 * SS), dash=7, gap=6)

    # Panel titles
    text_center(draw, pool_cx, stage_top + 38 * SS, "I.  The Architect’s Pool  (radius ½)", F_PANEL, INK)
    text_center(draw, phase_cx, stage_top + 38 * SS, "II.  Euler Phase Ring  (quadrance Qₖ = |1 − zₖ|²)", F_PANEL, INK)

    # Active waves k = 2 .. floor(t)
    k_max = min(31, int(math.floor(t)))
    active_ks = list(range(2, k_max + 1))

    # --- LEFT STAGE: ARCHITECT'S POOL ---
    if ev_prime and ev_strength > 0.05:
        pool_bg = lerp_color(PANEL_BG, EMERALD_SOFT, ev_strength * 0.55)
    elif (ev_n is not None and not ev_prime) and ev_strength > 0.05:
        pool_bg = lerp_color(PANEL_BG, ROSE_SOFT, ev_strength * 0.45)
    else:
        pool_bg = PANEL_BG

    draw.ellipse([pool_cx - R, stage_mid_y - R, pool_cx + R, stage_mid_y + R], fill=pool_bg)
    # Crosshairs
    draw_dashed_line(draw, pool_cx - R, stage_mid_y, pool_cx + R, stage_mid_y, BORDER, int(1 * SS), dash=3, gap=5)
    draw_dashed_line(draw, pool_cx, stage_mid_y - R, pool_cx, stage_mid_y + R, BORDER, int(1 * SS), dash=3, gap=5)

    any_rim_hit = False
    for k in active_ks:
        tau = (t - k) / k
        frac = tau - math.floor(tau)
        r_norm = min(frac, 1.0 - frac)  # [0, 0.5]
        outward = frac < 0.5
        if abs(frac - 0.5) < 0.025:
            any_rim_hit = True
        rad_px = (r_norm / 0.5) * R
        if rad_px < 2.0 * SS:
            continue

        # Fade gently for high k while keeping pool crisp on dark water
        alpha = max(0.34, 1.0 - (k - 2) / 38.0)
        lw = int(round((2.1 if k <= 6 else 1.4) * SS))
        if outward:
            col = lerp_color(pool_bg, TEAL, alpha)
            draw.ellipse([pool_cx - rad_px, stage_mid_y - rad_px, pool_cx + rad_px, stage_mid_y + rad_px], outline=col, width=lw)
        else:
            col = lerp_color(pool_bg, BLUE, alpha * 0.92)
            draw_dashed_circle(draw, pool_cx, stage_mid_y, rad_px, col, lw, dash_px=9.0, gap_px=6.5)

    # Rim circle (gold shimmer on bounce)
    rim_col = GOLD if any_rim_hit else INK
    rim_w = int(round((4.2 if any_rim_hit else 2.5) * SS))
    draw.ellipse([pool_cx - R, stage_mid_y - R, pool_cx + R, stage_mid_y + R], outline=rim_col, width=rim_w)

    # Center O event bloom
    if ev_prime and ev_strength > 0.03:
        bloom_r = (14 + min(1.0, ev_age / 0.65) * 44) * SS
        halo_fill = lerp_color(pool_bg, EMERALD_SOFT, ev_strength)
        halo_edge = lerp_color(pool_bg, GOLD, ev_strength)
        draw.ellipse([pool_cx - bloom_r, stage_mid_y - bloom_r, pool_cx + bloom_r, stage_mid_y + bloom_r],
                     fill=halo_fill, outline=halo_edge, width=int(2.4 * SS))
        dr = 6.5 * SS
        draw.ellipse([pool_cx - dr, stage_mid_y - dr, pool_cx + dr, stage_mid_y + dr], fill=EMERALD, outline=PANEL_BG, width=int(1.2 * SS))
    elif (ev_n is not None and not ev_prime) and ev_strength > 0.03:
        for j in range(min(len(ev_divs), 6)):
            sr = (8 + j * 9 + min(1.0, ev_age / 0.65) * 34) * SS
            ring_col = lerp_color(pool_bg, ROSE, ev_strength * max(0.2, 1.0 - j * 0.14))
            draw.ellipse([pool_cx - sr, stage_mid_y - sr, pool_cx + sr, stage_mid_y + sr], outline=ring_col, width=int(2.2 * SS))
        dr = 7.5 * SS
        draw.ellipse([pool_cx - dr, stage_mid_y - dr, pool_cx + dr, stage_mid_y + dr], fill=ROSE, outline=PANEL_BG, width=int(1.2 * SS))
    else:
        dr = 4.2 * SS
        draw.ellipse([pool_cx - dr, stage_mid_y - dr, pool_cx + dr, stage_mid_y + dr], fill=MUTED)

    # Pool legend caption below disk
    text_center(
        draw,
        pool_cx,
        stage_mid_y + R + 32 * SS,
        f"Active ripples: {len(active_ks)}   (teal outward · blue dashed inward · gold rim bounce)",
        F_LEGEND,
        MUTED,
    )

    # --- RIGHT STAGE: EULER PHASE RING ---
    draw.ellipse([phase_cx - R, stage_mid_y - R, phase_cx + R, stage_mid_y + R], fill=PANEL_BG, outline=INK, width=int(2.4 * SS))
    draw_dashed_line(draw, phase_cx - R, stage_mid_y, phase_cx + R, stage_mid_y, BORDER, int(1 * SS), dash=3, gap=5)
    draw_dashed_line(draw, phase_cx, stage_mid_y - R, phase_cx, stage_mid_y + R, BORDER, int(1 * SS), dash=3, gap=5)

    apex_x = phase_cx + R
    apex_y = stage_mid_y
    log_r = 0.0
    zero_hit = False

    # Draw chords first, then dots
    dots_to_draw = []
    for k in active_ks:
        theta = 2.0 * math.pi * ((t - k) / k)
        zx = phase_cx + R * math.cos(theta)
        zy = stage_mid_y - R * math.sin(theta)
        q = 4.0 * math.sin(math.pi * t / k) ** 2
        if q > 1e-8:
            log_r += math.log(q)
        else:
            zero_hit = True

        base_col = TEAL if q >= 1.5 else (GOLD if q >= 0.45 else ROSE)
        alpha = max(0.34, 1.0 - (k - 2) / 36.0)
        chord_col = lerp_color(PANEL_BG, base_col, alpha * 0.78)
        lw = int(round((2.2 if q < 0.25 else 1.45) * SS))
        draw.line([(apex_x, apex_y), (zx, zy)], fill=chord_col, width=lw)
        dots_to_draw.append((zx, zy, base_col, 6.2 if k <= 8 else 4.5))

    for zx, zy, col, dr_base in dots_to_draw:
        dr = dr_base * SS
        draw.ellipse([zx - dr, zy - dr, zx + dr, zy + dr], fill=col, outline=PANEL_BG, width=int(1.2 * SS))

    # Reference apex (1, 0)
    if ev_prime and ev_strength > 0.03:
        hr = (14 + ev_strength * 10) * SS
        draw.ellipse([apex_x - hr, apex_y - hr, apex_x + hr, apex_y + hr],
                     fill=lerp_color(PANEL_BG, EMERALD_SOFT, ev_strength),
                     outline=lerp_color(PANEL_BG, GOLD, ev_strength), width=int(2.2 * SS))
        apex_col = EMERALD
    elif (ev_n is not None and not ev_prime) and ev_strength > 0.03:
        hr = (14 + ev_strength * 12) * SS
        draw.ellipse([apex_x - hr, apex_y - hr, apex_x + hr, apex_y + hr],
                     fill=lerp_color(PANEL_BG, ROSE_SOFT, ev_strength),
                     outline=lerp_color(PANEL_BG, ROSE, ev_strength), width=int(2.4 * SS))
        apex_col = ROSE
    else:
        apex_col = GOLD
    dr = 7.5 * SS
    draw.ellipse([apex_x - dr, apex_y - dr, apex_x + dr, apex_y + dr], fill=apex_col, outline=PANEL_BG, width=int(1.4 * SS))

    # Label apex clearly (cleared past peak pulse halo radius ~26px)
    draw.text((apex_x + 32 * SS, apex_y), "1 = (1,0)", font=F_MONO_SM_B, fill=apex_col, anchor="lm")

    # Live R(t) readout below Phase Ring
    if ev_n is not None and not ev_prime and ev_strength > 0.16:
        r_txt = f"R({ev_n}) = ∏ 4 sin²({ev_n}π/k) = 0   (chord collision Q = 0)"
        r_col = ROSE
    elif ev_n is not None and ev_prime and ev_strength > 0.16:
        # Compute exact R(ev_n)
        lr_exact = sum(math.log(4.0 * math.sin(math.pi * ev_n / k) ** 2) for k in range(2, ev_n))
        r_val = math.exp(lr_exact)
        r_str = f"{r_val:,.1f}" if r_val < 1e4 else f"{r_val:,.0f}"
        r_txt = f"R({ev_n}) = ∏ 4 sin²({ev_n}π/k) ≈ {r_str} > 0"
        r_col = EMERALD
    else:
        if zero_hit:
            r_txt = "R(t) = 0"
        else:
            r_val = math.exp(min(30.0, max(-30.0, log_r)))
            r_str = f"{r_val:.1f}" if 0.01 <= r_val < 1e5 else f"{r_val:.2e}"
            r_txt = f"R(t) ≈ {r_str}"
        r_col = MUTED
    text_center(draw, phase_cx, stage_mid_y + R + 32 * SS, r_txt, F_MONO, r_col)

    # --- BOTTOM TIMELINE: OBSERVER 4 (t = 1 .. 31) ---
    draw.rectangle([0, stage_bot, W, H], fill=PANEL_BG)
    draw.line([(0, stage_bot), (W, stage_bot)], fill=BORDER, width=int(1.5 * SS))

    pad_l = 64 * SS
    pad_r = 196 * SS
    axis_y = stage_bot + 54 * SS

    def x_for(val: float) -> float:
        return pad_l + ((val - 1.0) / 30.5) * (W - pad_l - pad_r)

    # Horizontal axis
    draw.line([(x_for(1.0), axis_y), (x_for(31.4), axis_y)], fill=BORDER, width=int(2.2 * SS))
    draw.line([(x_for(1.0), axis_y), (x_for(min(t, 31.4)), axis_y)], fill=GOLD, width=int(3.6 * SS))

    pi_count = 0
    for n in range(2, 32):
        xn = x_for(float(n))
        passed = t >= n - 0.02
        if n in PRIME_SET:
            if passed:
                pi_count += 1
            d_fill = EMERALD if passed else PANEL_BG
            d_edge = GOLD if passed else MUTED
            draw_diamond(draw, xn, axis_y, 9.0 * SS, d_fill, d_edge, int(2 * SS))
            text_center(draw, xn, axis_y + 28 * SS, str(n), F_MONO_SM_B if passed else F_MONO_SM, EMERALD if passed else MUTED)
        else:
            cnt = len(proper_divisors(n))
            rr = (3.0 + 0.85 * cnt) * SS
            c_fill = ROSE if passed else BORDER
            draw.ellipse([xn - rr, axis_y - rr, xn + rr, axis_y + rr], fill=c_fill)

    # Playhead
    px = x_for(min(t, 31.4))
    draw.line([(px, axis_y - 24 * SS), (px, axis_y + 14 * SS)], fill=GOLD, width=int(2.6 * SS))
    draw.polygon([(px - 6 * SS, axis_y - 28 * SS), (px + 6 * SS, axis_y - 28 * SS), (px, axis_y - 18 * SS)], fill=GOLD)

    # Observer 4 caption + counter
    draw.text((pad_l, stage_bot + 16 * SS), "OBSERVER 4  ·  SILENT BEATS (PRIMES)", font=F_MONO_SM_B, fill=MUTED, anchor="lm")
    if hold_progress > 0.0:
        # Subtle final summary note
        text_center(draw, W * 0.5, H - 18 * SS, "11 silent beats in t = 2…31  ·  Primes emerge without ever testing for primality", F_HDR_SUB, EMERALD)

    # Right counter box
    cnt_x = W - 100 * SS
    draw.rounded_rectangle([cnt_x - 74 * SS, stage_bot + 24 * SS, cnt_x + 74 * SS, stage_bot + 104 * SS],
                           radius=10 * SS, fill=EMERALD_SOFT, outline=EMERALD, width=int(1.8 * SS))
    text_center(draw, cnt_x, stage_bot + 47 * SS, "N(T) = π(T)", F_MONO_SM, EMERALD)
    text_center(draw, cnt_x, stage_bot + 79 * SS, str(pi_count), F_HDR, EMERALD)

    return img


def main() -> None:
    synthesize_audio()

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{OUT_W}x{OUT_H}",
        "-r", str(FPS),
        "-i", "-",
        "-i", str(WAV_PATH),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "19",
        "-preset", "fast",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        str(MP4_PATH),
    ]

    print(f"Encoding {TOTAL_FRAMES} frames ({TOTAL_SECONDS:.1f}s @ {FPS}fps) -> {MP4_PATH.name}...")
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    title_img = render_title_card()

    try:
        for fi in range(TOTAL_FRAMES):
            sec = fi / FPS
            if sec < 1.15:
                frame_hi = title_img
            elif sec < 1.5:
                alpha = (sec - 1.15) / 0.35
                studio_first = render_studio_frame(1.5)
                frame_hi = Image.blend(title_img, studio_first, alpha)
            elif sec <= 32.0:
                frame_hi = render_studio_frame(sec)
            else:
                hold_p = min(1.0, (sec - 32.0) / 2.0)
                frame_hi = render_studio_frame(31.02 + 0.001 * hold_p, hold_progress=hold_p)

            frame_out = frame_hi.resize((OUT_W, OUT_H), Image.Resampling.BILINEAR)
            proc.stdin.write(frame_out.tobytes())

            if (fi + 1) % 150 == 0 or fi == TOTAL_FRAMES - 1:
                print(f"  rendered frame {fi + 1}/{TOTAL_FRAMES} ({sec:.1f}s)")
    finally:
        proc.stdin.close()

    stderr_out = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    ret = proc.wait()
    if ret != 0:
        print("ffmpeg FAILED:\n", stderr_out, file=sys.stderr)
        sys.exit(ret)

    print(f"Done: {MP4_PATH} ({MP4_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
