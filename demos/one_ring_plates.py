"""Generate GEOMETOR visual study plates & canonical Explorer SVGs for
Mac Baconai's "One Ring to Rule Them All".

Outputs:
  plates/model_pool_beat12.svg
  plates/model_pool_beat13.svg
  plates/model_phase_beat12.svg
  plates/model_phase_beat13.svg
  plates/plate_01_pool_evolution.png
  plates/plate_02_beat12_vs_beat13.png
  plates/plate_03_quadrance_polygons.png
  plates/plate_04_spacetime_observers.png
  plates/plate_05_blind_vs_silence.png
  plates/plate_06_R_anatomy.png
"""

from __future__ import annotations

import math
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib-one-ring")

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from geometor.explorer.render import write_model_svg
from geometor.model import Model
from matplotlib.lines import Line2D

# ---------------------------------------------------------------------------
# Output directories
# ---------------------------------------------------------------------------
PLATES_DIR = Path(__file__).resolve().parent / "output"
PLATES_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Official GEOMETOR Parchment Theme Palette (geometor-svg.css)
# ---------------------------------------------------------------------------
BG = "#f8f5ee"
PANEL_BG = "#fdfbf6"
INK = "#231f1a"
MUTED = "#6b6358"
BORDER = "#d6cbb8"
GOLD = "#b07f10"
GOLD_SOFT = "#f2e4bd"
TEAL = "#0e7490"
ROSE = "#9f1239"
ROSE_SOFT = "#f4dce2"
EMERALD = "#15803d"
EMERALD_SOFT = "#dcf0e2"
BLUE = "#1d4ed8"

plt.rcParams.update(
    {
        "figure.facecolor": BG,
        "axes.facecolor": PANEL_BG,
        "axes.edgecolor": BORDER,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
        "font.family": "serif",
        "font.serif": ["DejaVu Serif", "Georgia", "Times New Roman"],
        "mathtext.fontset": "dejavuserif",
        "savefig.facecolor": BG,
        "savefig.edgecolor": BG,
        "savefig.dpi": 220,
    }
)


# ---------------------------------------------------------------------------
# Exact Symbolic Helpers
# ---------------------------------------------------------------------------
def ripple_radius_exact(k: int, t: int) -> sp.Rational:
    """Exact rational radius r_k(t) in [0, 1/2] for pulse k at integer beat t."""
    rem = sp.Rational(t % k, k)
    return min(rem, 1 - rem)


def ripple_direction(k: int, t: int) -> str:
    """Return 'return', 'rim', 'outward', or 'inward' for pulse k at beat t."""
    m = t % k
    if m == 0:
        return "return"
    if 2 * m == k:
        return "rim"
    if 2 * m < k:
        return "outward"
    return "inward"


def phase_point_exact(k: int, t: int) -> tuple[sp.Expr, sp.Expr]:
    """Exact symbolic phase point z_k(t) = exp(2*pi*i*(t-k)/k)."""
    theta = 2 * sp.pi * sp.Rational(t - k, k)
    return (sp.simplify(sp.cos(theta)), sp.simplify(sp.sin(theta)))


def quadrance_exact(k: int, t: int) -> sp.Expr:
    """Exact symbolic quadrance Q = |1 - z_k(t)|^2 = 4*sin^2(pi*t/k)."""
    return sp.simplify(4 * sp.sin(sp.pi * sp.Rational(t, k)) ** 2)


def proper_divisors(n: int) -> list[int]:
    """Proper divisors k with 2 <= k <= n - 1."""
    return [k for k in range(2, n) if n % k == 0]


def prime_factors(n: int) -> list[int]:
    """Distinct prime factors of n strictly less than n."""
    return [p for p in range(2, n) if n % p == 0 and sp.isprime(p)]


def is_prime(n: int) -> bool:
    return bool(sp.isprime(n))


def fmt_rat(r: sp.Rational) -> str:
    if r.q == 1:
        return str(int(r.p))
    return f"{int(r.p)}/{int(r.q)}"


def draw_circumpunct(ax_or_fig, cx: float, cy: float, r: float, color: str = INK):
    """Draw a crisp circumpunct emblem (⊙) in figure coordinates."""
    circ = patches.Circle(
        (cx, cy), r, fill=False, edgecolor=color, linewidth=1.3, transform=ax_or_fig.transFigure
    )
    dot = patches.Circle(
        (cx, cy), r * 0.22, fill=True, facecolor=color, edgecolor="none", transform=ax_or_fig.transFigure
    )
    ax_or_fig.add_artist(circ)
    ax_or_fig.add_artist(dot)


def add_plate_header(fig, title: str, subtitle: str, y_title: float = 0.945):
    """Consistent GEOMETOR Press archival header with circumpunct emblem."""
    # Draw emblem centered above title using figure aspect ratio
    fw, fh = fig.get_size_inches()
    r_y = 0.014
    r_x = r_y * (fh / fw)
    # Use an axis-free ellipse so circle stays truly round in figure coords
    emblem = patches.Ellipse(
        (0.5, y_title + 0.028),
        width=2 * r_x,
        height=2 * r_y,
        fill=False,
        edgecolor=INK,
        linewidth=1.3,
        transform=fig.transFigure,
    )
    dot = patches.Ellipse(
        (0.5, y_title + 0.028),
        width=2 * r_x * 0.22,
        height=2 * r_y * 0.22,
        fill=True,
        facecolor=INK,
        edgecolor="none",
        transform=fig.transFigure,
    )
    fig.add_artist(emblem)
    fig.add_artist(dot)

    fig.text(
        0.5,
        y_title - 0.008,
        title,
        ha="center",
        va="top",
        fontsize=19,
        fontweight="bold",
        color=INK,
    )
    fig.text(
        0.5,
        y_title - 0.048,
        subtitle,
        ha="center",
        va="top",
        fontsize=10.8,
        style="italic",
        color=MUTED,
    )
    line = Line2D(
        [0.06, 0.94],
        [y_title - 0.075, y_title - 0.075],
        color=BORDER,
        linewidth=0.9,
        transform=fig.transFigure,
    )
    fig.add_artist(line)


# ---------------------------------------------------------------------------
# Part A: Canonical geometor.model + geometor.explorer.render SVGs
# ---------------------------------------------------------------------------
def build_pool_model(t: int) -> Model:
    model = Model(name=f"one_ring_pool_t{t}", auto_intersect=False)
    o = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    r_rim = model.given_point(sp.Rational(1, 2), sp.Integer(0), ID="R")
    model.construct_circle(o, r_rim, ID="rim", classes=["given"], intersect=False)

    seen_radii: set[sp.Rational] = set()
    for k in range(2, t):
        r = ripple_radius_exact(k, t)
        if r > 0 and r not in seen_radii:
            seen_radii.add(r)
            d = ripple_direction(k, t)
            pt = model.set_point(r, sp.Integer(0), ID=f"r_{k}", guide=True)
            model.construct_circle(
                o,
                pt,
                ID=f"w_{k}",
                classes=[d],
                guide=(d == "inward"),
                intersect=False,
            )
    return model


def build_phase_model(t: int) -> Model:
    model = Model(name=f"one_ring_phase_t{t}", auto_intersect=False)
    o = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    u = model.given_point(sp.Integer(1), sp.Integer(0), ID="1")
    model.construct_circle(o, u, ID="unit_ring", classes=["given"], intersect=False)

    for k in range(2, t):
        cx, cy = phase_point_exact(k, t)
        # Skip setting duplicate point on top of U = (1, 0) for segment check
        pz = model.set_point(cx, cy, ID=f"z_{k}")
        if pz != u:
            model.set_segment(u, pz, ID=f"q_{k}", classes=["quadrance"])
    return model


def export_canonical_svgs() -> list[Path]:
    out_paths: list[Path] = []
    for t in (12, 13):
        pool_model = build_pool_model(t)
        p_pool = PLATES_DIR / f"model_pool_beat{t}.svg"
        write_model_svg(
            pool_model,
            p_pool,
            theme="parchment",
            include_style=True,
            embed_model_json=True,
            smart_labels=True,
        )
        out_paths.append(p_pool)

        phase_model = build_phase_model(t)
        p_phase = PLATES_DIR / f"model_phase_beat{t}.svg"
        write_model_svg(
            phase_model,
            p_phase,
            theme="parchment",
            include_style=True,
            embed_model_json=True,
            smart_labels=True,
        )
        out_paths.append(p_phase)
    return out_paths


# ---------------------------------------------------------------------------
# Plate I: Pool Evolution (Beats 2-13)
# ---------------------------------------------------------------------------
def make_plate_01() -> Path:
    fig, axes = plt.subplots(3, 4, figsize=(16, 12.6))
    fig.subplots_adjust(left=0.04, right=0.96, top=0.835, bottom=0.085, wspace=0.14, hspace=0.26)
    add_plate_header(
        fig,
        "Plate I · The Architect’s Pool (Beats 2–13)",
        "Concentric ripples emitted at speed 1/k inside a disk of radius 1/2  ·  Prime beats emerge as silence at center O",
        y_title=0.948,
    )

    for idx, t in enumerate(range(2, 14)):
        ax = axes[idx // 4, idx % 4]
        prime = is_prime(t)
        divs = proper_divisors(t)

        ax.set_aspect("equal")
        ax.set_xlim(-0.62, 0.62)
        ax.set_ylim(-0.62, 0.62)
        ax.axis("off")

        # Subtle background card tint
        card_face = "#f6f9f3" if prime else "#fbf5f6"
        card_edge = EMERALD if prime else BORDER
        card = patches.FancyBboxPatch(
            (-0.60, -0.60),
            1.20,
            1.20,
            boxstyle="round,pad=0.0,rounding_size=0.06",
            facecolor=card_face,
            edgecolor=card_edge,
            linewidth=1.6 if prime else 0.9,
            zorder=0,
        )
        ax.add_patch(card)

        # Pool rim r = 1/2
        rim_fill = "#eef5f2" if prime else "#f8f4ee"
        pool_bg = patches.Circle((0, 0), 0.5, facecolor=rim_fill, edgecolor=INK, linewidth=1.6, zorder=1)
        ax.add_patch(pool_bg)

        # Active ripples k = 2 .. t-1
        for k in range(2, t):
            r = float(ripple_radius_exact(k, t))
            d = ripple_direction(k, t)
            if d == "return":
                continue
            elif d == "rim":
                c = patches.Circle(
                    (0, 0), 0.5, fill=False, edgecolor=GOLD, linewidth=2.8, alpha=0.85, zorder=2
                )
            elif d == "outward":
                c = patches.Circle(
                    (0, 0), r, fill=False, edgecolor=TEAL, linewidth=1.45, alpha=0.88, zorder=2
                )
            else:
                c = patches.Circle(
                    (0, 0),
                    r,
                    fill=False,
                    edgecolor=BLUE,
                    linewidth=1.25,
                    linestyle=(0, (3.2, 2.2)),
                    alpha=0.82,
                    zorder=2,
                )
            ax.add_patch(c)

        # Center event
        if prime:
            # Clean silence halo around O
            halo = patches.Circle(
                (0, 0), 0.065, facecolor=EMERALD_SOFT, edgecolor=GOLD, linewidth=1.2, alpha=0.95, zorder=4
            )
            ax.add_patch(halo)
            dot = patches.Circle((0, 0), 0.018, facecolor=EMERALD, edgecolor=BG, linewidth=0.8, zorder=5)
            ax.add_patch(dot)
            title_text = f"t = {t}  ·  SILENT (PRIME)"
            title_color = EMERALD
            sub = "0 returns"
        else:
            # Concentric crimson impact flare proportional to multiplicity
            for j in range(len(divs)):
                rr = 0.032 + j * 0.022
                flare = patches.Circle(
                    (0, 0), rr, fill=False, edgecolor=ROSE, linewidth=1.45, alpha=0.9 - 0.14 * j, zorder=4
                )
                ax.add_patch(flare)
            dot = patches.Circle((0, 0), 0.028, facecolor=ROSE, edgecolor=BG, linewidth=0.8, zorder=5)
            ax.add_patch(dot)
            title_text = f"t = {t}  ·  returns {{{', '.join(map(str, divs))}}}"
            title_color = ROSE
            sub = f"{len(divs)} return{'s' if len(divs) != 1 else ''}"

        ax.text(
            0,
            0.665,
            title_text,
            ha="center",
            va="bottom",
            fontsize=10.5,
            fontweight="bold",
            color=title_color,
        )
        ax.text(0, -0.545, sub, ha="center", va="center", fontsize=8.3, color=MUTED, style="italic")

    legend_handles = [
        Line2D([0], [0], color=TEAL, lw=1.8, label="Outward ripple  (0 < τ mod 1 < ½)"),
        Line2D([0], [0], color=BLUE, lw=1.5, ls=(0, (3.2, 2.2)), label="Inward reflection  (½ < τ mod 1 < 1)"),
        Line2D([0], [0], color=GOLD, lw=3.0, label="Rim reflection  (r = ½)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=ROSE, markeredgecolor=ROSE, markersize=8, label="Composite center return  (k | t)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=EMERALD, markeredgecolor=GOLD, markeredgewidth=1.4, markersize=9, label="Prime silence at center O"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="lower center",
        ncol=5,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=9.1,
        bbox_to_anchor=(0.5, 0.018),
    )

    out = PLATES_DIR / "plate_01_pool_evolution.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Plate II: Beat 12 vs Beat 13 — Pool & Phase Ring
# ---------------------------------------------------------------------------
def draw_detailed_pool(ax, t: int):
    prime = is_prime(t)
    divs = proper_divisors(t)
    ax.set_aspect("equal")
    ax.set_xlim(-0.82, 0.82)
    ax.set_ylim(-0.80, 0.80)
    ax.axis("off")

    pool_face = "#f3f7f2" if prime else "#fbf5f6"
    pool = patches.Circle((0, 0), 0.5, facecolor=pool_face, edgecolor=INK, linewidth=2.0, zorder=1)
    ax.add_patch(pool)

    # Subtle reference crosshairs
    ax.plot([-0.5, 0.5], [0, 0], color=BORDER, lw=0.7, ls=":", zorder=0.8)
    ax.plot([0, 0], [-0.5, 0.5], color=BORDER, lw=0.7, ls=":", zorder=0.8)

    # Collect active waves sorted by radius ascending
    waves = []
    for k in range(2, t):
        r_ex = ripple_radius_exact(k, t)
        d = ripple_direction(k, t)
        if d != "return":
            waves.append((float(r_ex), r_ex, k, d))
    waves.sort(key=lambda x: (x[0], x[2]))

    for r_f, _, k, d in waves:
        if d == "rim":
            c = patches.Circle((0, 0), 0.5, fill=False, edgecolor=GOLD, lw=3.6, alpha=0.88, zorder=2)
        elif d == "outward":
            c = patches.Circle((0, 0), r_f, fill=False, edgecolor=TEAL, lw=1.65, alpha=0.92, zorder=2)
        else:
            c = patches.Circle(
                (0, 0), r_f, fill=False, edgecolor=BLUE, lw=1.45, ls=(0, (4, 2.5)), alpha=0.88, zorder=2
            )
        ax.add_patch(c)

    # Center event
    if prime:
        halo = patches.Circle((0, 0), 0.052, facecolor=EMERALD_SOFT, edgecolor=GOLD, lw=1.5, zorder=5)
        ax.add_patch(halo)
        dot = patches.Circle((0, 0), 0.015, facecolor=EMERALD, edgecolor=BG, lw=0.8, zorder=6)
        ax.add_patch(dot)
        ax.text(0, 0.695, "Beat 13 — Circular Pool  ·  SILENT (PRIME)", ha="center", va="bottom",
                fontsize=12.2, fontweight="bold", color=EMERALD)
        ax.text(0, -0.685, "0 ripples reach O  ·  all 11 active waves are in transit",
                ha="center", va="top", fontsize=9.4, color=MUTED, style="italic")
    else:
        for j in range(len(divs)):
            flare = patches.Circle(
                (0, 0), 0.025 + j * 0.018, fill=False, edgecolor=ROSE, lw=1.6, alpha=0.92 - 0.14 * j, zorder=5
            )
            ax.add_patch(flare)
        dot = patches.Circle((0, 0), 0.020, facecolor=ROSE, edgecolor=BG, lw=0.8, zorder=6)
        ax.add_patch(dot)
        ax.text(0, 0.695, "Beat 12 — Circular Pool  ·  4 COLLISIONS", ha="center", va="bottom",
                fontsize=12.2, fontweight="bold", color=ROSE)
        ax.text(0, -0.685, "Returning at O:  k ∈ {2, 3, 4, 6}   (all proper divisors of 12)",
                ha="center", va="top", fontsize=9.4, color=MUTED, style="italic")

    # Place labels cleanly around outer ring with thin leader lines
    n_w = len(waves)
    if t == 12:
        # 6 active waves -> spread beautifully around full circle
        angles_deg = [30, 145, -145, -35, 95, -90]
    else:
        # 11 active waves -> place in clean ascending radial order left & right
        angles_deg = [18, 46, 74, 106, 134, 162, -162, -134, -106, -70, -32]

    for (r_f, r_ex, k, d), ang_d in zip(waves, angles_deg):
        ang = math.radians(ang_d)
        px, py = r_f * math.cos(ang), r_f * math.sin(ang)
        tx, ty = 0.61 * math.cos(ang), 0.59 * math.sin(ang)
        col = GOLD if d == "rim" else (TEAL if d == "outward" else BLUE)
        arrow = "↻" if d == "rim" else ("→" if d == "outward" else "←")
        ax.plot([px, tx * 0.90], [py, ty * 0.90], color=col, lw=0.75, alpha=0.65, zorder=3)
        ax.scatter([px], [py], s=20, color=col, edgecolor=BG, linewidth=0.6, zorder=4)
        ha = "left" if math.cos(ang) >= 0.15 else ("right" if math.cos(ang) <= -0.15 else "center")
        lbl = f"k={k} ({fmt_rat(r_ex)}) {arrow}"
        ax.text(
            tx,
            ty,
            lbl,
            ha=ha,
            va="center",
            fontsize=8.2,
            color=INK,
            fontweight="bold" if d == "rim" else "normal",
            bbox=dict(boxstyle="round,pad=0.18", facecolor=PANEL_BG, edgecolor=BORDER, lw=0.6, alpha=0.95),
            zorder=7,
        )


def draw_detailed_phase(ax, t: int):
    prime = is_prime(t)
    divs = proper_divisors(t)
    ax.set_aspect("equal")
    ax.set_xlim(-1.48, 1.62)
    ax.set_ylim(-1.48, 1.48)
    ax.axis("off")

    # Unit circle
    ring = patches.Circle((0, 0), 1.0, facecolor=PANEL_BG, edgecolor=INK, linewidth=2.0, zorder=1)
    ax.add_patch(ring)
    ax.plot([-1.08, 1.08], [0, 0], color=BORDER, lw=0.75, ls=":", zorder=0.8)
    ax.plot([0, 0], [-1.08, 1.08], color=BORDER, lw=0.75, ls=":", zorder=0.8)
    ax.scatter([0], [0], s=18, color=MUTED, zorder=2)

    # Group waves by identical position so overlapping dots get stacked labels cleanly
    groups: dict[tuple[int, int], list[int]] = {}
    coords_map: dict[tuple[int, int], tuple[float, float]] = {}
    for k in range(2, t):
        cx, cy = phase_point_exact(k, t)
        fx, fy = float(sp.N(cx, 15)), float(sp.N(cy, 15))
        key = (round(fx * 10000), round(fy * 10000))
        groups.setdefault(key, []).append(k)
        coords_map[key] = (fx, fy)

    # Draw chords from (1, 0) to every non-returning z_k
    for key, ks in groups.items():
        fx, fy = coords_map[key]
        q_val = (1.0 - fx) ** 2 + fy**2
        if q_val < 1e-8:
            continue
        col = TEAL if q_val >= 1.5 else (GOLD if q_val >= 0.5 else ROSE)
        ax.plot([1.0, fx], [0.0, fy], color=col, lw=1.35, alpha=0.68, zorder=2.2)

    # Reference apex 1 = (1, 0)
    if prime:
        apex_halo = patches.Circle((1.0, 0.0), 0.11, facecolor=EMERALD_SOFT, edgecolor=GOLD, lw=1.6, zorder=4)
        ax.add_patch(apex_halo)
        ax.scatter([1.0], [0.0], s=70, color=EMERALD, edgecolor=BG, linewidth=1.2, zorder=5)
        ax.text(1.16, 0.0, "1 = (1, 0)\nclear (Q > 0)", ha="left", va="center",
                fontsize=8.3, fontweight="bold", color=EMERALD,
                bbox=dict(boxstyle="round,pad=0.22", facecolor=EMERALD_SOFT, edgecolor=EMERALD, lw=0.8))
    else:
        apex_halo = patches.Circle((1.0, 0.0), 0.125, facecolor=ROSE_SOFT, edgecolor=ROSE, lw=1.8, zorder=4)
        ax.add_patch(apex_halo)
        ax.scatter([1.0], [0.0], s=85, color=ROSE, edgecolor=BG, linewidth=1.2, zorder=5)
        ret_str = ",".join(map(str, divs))
        ax.text(1.16, 0.0, f"z_{{{ret_str}}} = 1\nQ = 0", ha="left", va="center",
                fontsize=8.5, fontweight="bold", color=ROSE,
                bbox=dict(boxstyle="round,pad=0.22", facecolor=ROSE_SOFT, edgecolor=ROSE, lw=0.9))

    # Plot points & non-overlapping labels
    # Sort non-apex groups by angle
    non_apex = []
    for key, ks in groups.items():
        fx, fy = coords_map[key]
        if (1.0 - fx) ** 2 + fy**2 < 1e-8:
            continue
        ang = math.atan2(fy, fx)
        non_apex.append((ang, fx, fy, ks))
    non_apex.sort(key=lambda item: item[0])

    for i, (ang, fx, fy, ks) in enumerate(non_apex):
        q_val = (1.0 - fx) ** 2 + fy**2
        pt_col = TEAL if q_val >= 1.5 else (GOLD if q_val >= 0.5 else ROSE)
        ax.scatter([fx], [fy], s=58, color=pt_col, edgecolor=BG, linewidth=1.0, zorder=5)
        r_lbl = 1.21
        # Slight radial stagger for tightly spaced points near (1, 0) on beat 13
        if t == 13 and abs(ang) < 0.85:
            r_lbl = 1.27 if i % 2 == 0 else 1.15
        lx, ly = r_lbl * math.cos(ang), r_lbl * math.sin(ang)
        ax.plot([fx, lx * 0.94], [fy, ly * 0.94], color=MUTED, lw=0.65, alpha=0.55, zorder=2.5)
        lbl = ",".join(f"z$_{{{k}}}$" for k in ks)
        ha = "left" if lx > 0.25 else ("right" if lx < -0.25 else "center")
        ax.text(lx, ly, lbl, ha=ha, va="center", fontsize=8.4, color=INK, fontweight="bold", zorder=6)

    if prime:
        R_val = math.prod(4.0 * math.sin(math.pi * t / k) ** 2 for k in range(2, t))
        ax.text(0, 1.33, "Beat 13 — Phase Ring  z_k(13) = e^{2πi(13−k)/k}",
                ha="center", va="bottom", fontsize=11.8, fontweight="bold", color=EMERALD)
        ax.text(0, -1.33, f"R(13) = ∏ 4 sin²(13π/k) ≈ {R_val:.2f}  >  0   (no chord vanishes)",
                ha="center", va="top", fontsize=9.6, color=EMERALD, fontweight="bold")
    else:
        ax.text(0, 1.33, "Beat 12 — Phase Ring  z_k(12) = e^{2πi(12−k)/k}",
                ha="center", va="bottom", fontsize=11.8, fontweight="bold", color=ROSE)
        ax.text(0, -1.33, "R(12) = ∏ 4 sin²(12π/k) = 0   (four chords collapse to Q = 0)",
                ha="center", va="top", fontsize=9.6, color=ROSE, fontweight="bold")


def make_plate_02() -> Path:
    fig, axes = plt.subplots(2, 2, figsize=(15.4, 13.4))
    fig.subplots_adjust(left=0.04, right=0.96, top=0.835, bottom=0.06, wspace=0.08, hspace=0.14)
    add_plate_header(
        fig,
        "Plate II · Beat 12 vs. Beat 13 — A Mathematician and an Architect",
        "Dual view: physical ripple pool (top, exact rational radii r_k ∈ Q) paired with Euler phase ring (bottom, chord quadrance Q = |1 − z_k|²)",
        y_title=0.952,
    )

    draw_detailed_pool(axes[0, 0], 12)
    draw_detailed_pool(axes[0, 1], 13)
    draw_detailed_phase(axes[1, 0], 12)
    draw_detailed_phase(axes[1, 1], 13)

    # Subtle vertical divider between Beat 12 column and Beat 13 column
    div_line = Line2D([0.5, 0.5], [0.06, 0.855], color=BORDER, lw=1.0, ls="--", transform=fig.transFigure)
    fig.add_artist(div_line)

    # Chord legend strip at bottom
    handles = [
        Line2D([0], [0], color=TEAL, lw=2.0, label="Chord Q ≥ 1.5"),
        Line2D([0], [0], color=GOLD, lw=2.0, label="Chord 0.5 ≤ Q < 1.5"),
        Line2D([0], [0], color=ROSE, lw=2.0, label="Near-return chord Q < 0.5 / collision Q = 0"),
    ]
    fig.legend(
        handles=handles,
        loc="lower center",
        ncol=3,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=9.2,
        bbox_to_anchor=(0.5, 0.012),
    )

    out = PLATES_DIR / "plate_02_beat12_vs_beat13.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Plate III: Regular k-gons & Exact Symbolic Quadrance Chords
# ---------------------------------------------------------------------------
def make_plate_03() -> Path:
    fig, axes = plt.subplots(2, 3, figsize=(15.4, 11.2))
    fig.subplots_adjust(left=0.03, right=0.97, top=0.815, bottom=0.04, wspace=0.07, hspace=0.22)
    add_plate_header(
        fig,
        "Plate III · Regular k-gons & Quadrance Chords on the One Ring",
        "Each wave k steps around the vertices of a regular k-gon; Theorem 2’s factor 4 sin²(πt/k) is the exact Rational Trigonometry quadrance Q = |1 − z_k|²",
        y_title=0.948,
    )

    ks = [2, 3, 4, 5, 6, 8]
    exact_q_labels = {
        2: {1: "4"},
        3: {1: "3", 2: "3"},
        4: {1: "2", 2: "4", 3: "2"},
        5: {
            1: r"$\frac{5-\sqrt{5}}{2}$",
            2: r"$\frac{5+\sqrt{5}}{2}$",
            3: r"$\frac{5+\sqrt{5}}{2}$",
            4: r"$\frac{5-\sqrt{5}}{2}$",
        },
        6: {1: "1", 2: "3", 3: "4", 4: "3", 5: "1"},
        8: {
            1: r"$2-\sqrt{2}$",
            2: "2",
            3: r"$2+\sqrt{2}$",
            4: "4",
            5: r"$2+\sqrt{2}$",
            6: "2",
            7: r"$2-\sqrt{2}$",
        },
    }

    for idx, k in enumerate(ks):
        ax = axes[idx // 3, idx % 3]
        ax.set_aspect("equal")
        ax.set_xlim(-1.62, 1.62)
        ax.set_ylim(-1.62, 1.66)
        ax.axis("off")

        ring = patches.Circle((0, 0), 1.0, facecolor=PANEL_BG, edgecolor=MUTED, lw=1.2, ls="--", zorder=1)
        ax.add_patch(ring)

        verts = [(math.cos(2 * math.pi * m / k), math.sin(2 * math.pi * m / k)) for m in range(k)]
        if k >= 3:
            poly = patches.Polygon(
                verts, closed=True, facecolor=GOLD_SOFT, edgecolor=INK, lw=1.6, alpha=0.55, zorder=2
            )
            ax.add_patch(poly)
        else:
            ax.plot([verts[0][0], verts[1][0]], [verts[0][1], verts[1][1]], color=INK, lw=1.8, zorder=2)

        # Chords from vertex 0 = (1, 0)
        for m in range(1, k):
            vx, vy = verts[m]
            q_num = 4.0 * math.sin(math.pi * m / k) ** 2
            col = TEAL if q_num >= 2.5 else (GOLD if q_num >= 1.2 else ROSE)
            ax.plot([1.0, vx], [0.0, vy], color=col, lw=1.8, alpha=0.85, zorder=3)
            ax.scatter([vx], [vy], s=55, color=col, edgecolor=BG, linewidth=1.0, zorder=5)

            ang = 2 * math.pi * m / k
            lx, ly = 1.28 * math.cos(ang), 1.24 * math.sin(ang)
            q_str = exact_q_labels[k][m]
            ax.text(
                lx,
                ly,
                f"Q={q_str}",
                ha="center",
                va="center",
                fontsize=8.3 if k in (5, 8) else 8.8,
                color=INK,
                bbox=dict(boxstyle="round,pad=0.16", facecolor=BG, edgecolor=BORDER, lw=0.55, alpha=0.92),
                zorder=6,
            )

        # Return singularity apex (1, 0)
        apex_halo = patches.Circle((1.0, 0.0), 0.095, facecolor=ROSE_SOFT, edgecolor=ROSE, lw=1.3, zorder=4)
        ax.add_patch(apex_halo)
        ax.scatter([1.0], [0.0], s=62, color=ROSE, edgecolor=BG, lw=1.0, zorder=5)
        ax.text(1.13, -0.17, "Q = 0\n(k | t)", ha="left", va="top", fontsize=7.6, color=ROSE, fontweight="bold")

        # Title & product of nonzero quadrances = k^2 identity!
        ax.text(0, 1.46, f"k = {k}   (regular {k}-gon)", ha="center", va="bottom",
                fontsize=12.0, fontweight="bold", color=INK)
        ax.text(0, -1.48, f"∏ Q = k² = {k*k}", ha="center", va="top",
                fontsize=9.0, color=MUTED, style="italic")

    out = PLATES_DIR / "plate_03_quadrance_polygons.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Plate IV: Spacetime Wave Lattice & The Four Observers (t = 1..31)
# ---------------------------------------------------------------------------
def make_plate_04() -> Path:
    T_MAX = 31
    fig, (ax_top, ax_bot) = plt.subplots(
        2, 1, figsize=(16, 10.2), sharex=True, gridspec_kw={"height_ratios": [3.0, 1.35]}
    )
    fig.subplots_adjust(left=0.065, right=0.935, top=0.835, bottom=0.085, hspace=0.14)
    add_plate_header(
        fig,
        "Plate IV · Spacetime Wave Lattice & The Four Observers  (t = 1 … 31)",
        "Top: radial worldlines r_k(t) bouncing between center O (r = 0) and rim (r = 1/2)  ·  Bottom: Observer 4’s prime-counting clock N(T) = π(T)",
        y_title=0.950,
    )

    primes = [t for t in range(2, T_MAX + 1) if is_prime(t)]

    # Vertical pale-gold silence columns spanning both panels
    for p in primes:
        ax_top.axvspan(p - 0.24, p + 0.24, color=GOLD_SOFT, alpha=0.52, zorder=0)
        ax_bot.axvspan(p - 0.24, p + 0.24, color=GOLD_SOFT, alpha=0.52, zorder=0)

    # Triangle wave worldlines for k = 2..30
    for k in range(2, T_MAX):
        # Vertices occur every k/2 starting at t = k
        ts = []
        rs = []
        step = 0
        while True:
            t_cur = k + step * (k / 2.0)
            if t_cur >= T_MAX:
                if t_cur > T_MAX:
                    # Interpolate end point at T_MAX
                    rem = (T_MAX % k) / k
                    r_end = min(rem, 1.0 - rem)
                    ts.append(T_MAX)
                    rs.append(r_end)
                else:
                    ts.append(t_cur)
                    rs.append(0.5 if step % 2 == 1 else 0.0)
                break
            ts.append(t_cur)
            rs.append(0.5 if step % 2 == 1 else 0.0)
            step += 1

        if k <= 6:
            col, lw, alpha = TEAL if k % 2 == 0 else BLUE, 1.55, 0.80
        elif k <= 12:
            col, lw, alpha = "#506a78", 1.05, 0.50
        else:
            col, lw, alpha = MUTED, 0.65, 0.28
        ax_top.plot(ts, rs, color=col, lw=lw, alpha=alpha, zorder=2)

    # Rim line
    ax_top.axhline(0.5, color=INK, lw=1.4, zorder=3)
    ax_top.axhline(0.0, color=INK, lw=1.4, zorder=3)
    ax_top.text(1.15, 0.514, "rim  r = ½", fontsize=8.8, color=INK, style="italic", va="bottom")
    ax_top.text(1.15, -0.025, "center O  r = 0", fontsize=8.8, color=INK, style="italic", va="top")

    # Composite return markers along r = 0
    for t in range(2, T_MAX + 1):
        divs = proper_divisors(t)
        if divs:
            ax_top.scatter(
                [t],
                [0.0],
                s=22 + 24 * len(divs),
                color=ROSE,
                edgecolor=BG,
                linewidth=0.7,
                zorder=5,
            )
        else:
            ax_top.scatter(
                [t],
                [0.0],
                marker="D",
                s=76,
                color=EMERALD,
                edgecolor=GOLD,
                linewidth=1.3,
                zorder=6,
            )
            ax_top.text(
                t,
                0.042,
                str(t),
                ha="center",
                va="bottom",
                fontsize=8.8,
                fontweight="bold",
                color=EMERALD,
                bbox=dict(boxstyle="round,pad=0.14", facecolor=BG, edgecolor=EMERALD, lw=0.65, alpha=0.92),
                zorder=7,
            )

    ax_top.set_ylim(-0.06, 0.555)
    ax_top.set_yticks([0.0, 0.25, 0.5])
    ax_top.set_yticklabels(["0", "¼", "½"])
    ax_top.set_ylabel("Radial distance r", fontsize=11, fontweight="bold")
    ax_top.set_title("Observers 1, 2 & 3  —  Beats t, Wave Worldlines r_k(t), and Silent Singularities",
                     fontsize=11, loc="left", color=INK, pad=6)

    # Bottom panel: N(T) = pi(T) staircase + returning ripple counts
    ts_int = list(range(1, T_MAX + 1))
    pi_vals = []
    ret_counts = []
    c = 0
    for t in ts_int:
        if t >= 2 and is_prime(t):
            c += 1
        pi_vals.append(c)
        ret_counts.append(len(proper_divisors(t)) if t >= 2 else 0)

    ax_bot_r = ax_bot.twinx()
    ax_bot_r.bar(ts_int, ret_counts, width=0.46, color=ROSE, alpha=0.35, edgecolor=ROSE, linewidth=0.6, zorder=2,
                 label="Returns τ(t) − 2")
    ax_bot_r.set_ylabel("Returning ripples  τ(t) − 2", fontsize=10, color=ROSE, fontweight="bold")
    ax_bot_r.set_ylim(0, 7.6)
    ax_bot_r.tick_params(axis="y", colors=ROSE)
    ax_bot_r.spines["top"].set_visible(False)

    ax_bot.step(ts_int, pi_vals, where="post", color=EMERALD, lw=2.4, zorder=4, label="N(T) = π(T)")
    for p in primes:
        idx = ts_int.index(p)
        ax_bot.scatter([p], [pi_vals[idx]], s=42, color=EMERALD, edgecolor=GOLD, lw=1.0, zorder=5)

    # Annotate the twin/prime gap of 6 between 23 and 29
    ax_bot.annotate(
        "gap = 6\n(23 → 29)",
        xy=(26, 9),
        xytext=(25.5, 6.3),
        ha="center",
        fontsize=8.3,
        color=INK,
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor=BORDER, lw=0.7),
        arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.9),
    )

    ax_bot.set_ylabel("Prime count  N(T) = π(T)", fontsize=10.5, color=EMERALD, fontweight="bold")
    ax_bot.set_ylim(0, 12.6)
    ax_bot.tick_params(axis="y", colors=EMERALD)
    ax_bot.set_xlabel("Observer 1 beat  t", fontsize=11, fontweight="bold")
    ax_bot.set_xlim(0.4, T_MAX + 0.6)
    ax_bot.set_xticks(range(2, T_MAX + 1, 2))
    ax_bot.grid(axis="x", color=BORDER, lw=0.5, alpha=0.5)
    ax_bot.set_title("Observer 4  —  Prime-Counting Staircase N(T) Overlaid with Composite Return Multiplicity",
                     fontsize=11, loc="left", color=INK, pad=6)

    ax_top.spines["top"].set_visible(False)
    ax_top.spines["right"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)

    # Legend for top panel
    top_legend = [
        Line2D([0], [0], color=TEAL, lw=1.8, label="Even low waves (k=2,4,6)"),
        Line2D([0], [0], color=BLUE, lw=1.8, label="Odd low waves (k=3,5)"),
        Line2D([0], [0], color=MUTED, lw=1.0, alpha=0.6, label="Higher waves (k=7…30)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=ROSE, markersize=8, label="Composite collision (size ∝ τ(t)−2)"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor=EMERALD, markeredgecolor=GOLD, markeredgewidth=1.2, markersize=8, label="Prime silence"),
    ]
    ax_top.legend(
        handles=top_legend, loc="upper right", ncol=3, fontsize=8.4, facecolor=BG, edgecolor=BORDER, framealpha=0.95
    )

    out = PLATES_DIR / "plate_04_spacetime_observers.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Plate V: Blind Emission vs Silence-Triggered Eratosthenes
# ---------------------------------------------------------------------------
def make_plate_05() -> Path:
    T_MAX = 31
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 9.6), sharex=True)
    fig.subplots_adjust(left=0.065, right=0.955, top=0.825, bottom=0.085, hspace=0.22)
    add_plate_header(
        fig,
        "Plate V · Two Architectures — Blind Emission vs. Silence-Triggered Eratosthenes",
        "Both pools produce the exact same silent beats (primes), but count different arithmetic invariants at composite returns",
        y_title=0.950,
    )

    ts = np.arange(2, T_MAX + 1)
    primes = [t for t in range(2, T_MAX + 1) if is_prime(t)]

    blind_counts = [len(proper_divisors(int(t))) for t in ts]
    prime_counts = [len(prime_factors(int(t))) for t in ts]

    def draw_panel(ax, counts, title, ylabel, bar_color, active_waves_label, annotations):
        for p in primes:
            ax.axvspan(p - 0.25, p + 0.25, color=GOLD_SOFT, alpha=0.52, zorder=0)
        bars = ax.bar(ts, counts, width=0.58, color=bar_color, edgecolor=INK, linewidth=0.65, alpha=0.86, zorder=3)

        # Prime silence diamonds on baseline y = 0
        for p in primes:
            ax.scatter([p], [0.0], marker="D", s=64, color=EMERALD, edgecolor=GOLD, linewidth=1.2, zorder=5)
            ax.text(p, -0.45, str(p), ha="center", va="top", fontsize=8.3, fontweight="bold", color=EMERALD)

        for t_val, label, dy in annotations:
            idx = t_val - 2
            y_val = counts[idx]
            ax.annotate(
                label,
                xy=(t_val, y_val),
                xytext=(t_val, y_val + dy),
                ha="center",
                va="bottom",
                fontsize=8.3,
                color=INK,
                fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor=bar_color, lw=0.8),
                arrowprops=dict(arrowstyle="-|>", color=bar_color, lw=1.0),
                zorder=6,
            )

        ax.text(
            0.014,
            0.93,
            active_waves_label,
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=9.1,
            fontweight="bold",
            color=INK,
            bbox=dict(boxstyle="round,pad=0.30", facecolor=BG, edgecolor=BORDER, lw=0.8),
        )
        ax.set_title(title, fontsize=11.8, fontweight="bold", loc="left", color=INK, pad=8)
        ax.set_ylabel(ylabel, fontsize=10.5, fontweight="bold")
        ax.set_ylim(-0.95, 8.2)
        ax.set_yticks(range(0, 8))
        ax.axhline(0, color=INK, lw=1.0, zorder=2)
        ax.grid(axis="y", color=BORDER, lw=0.5, alpha=0.6)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    draw_panel(
        ax1,
        blind_counts,
        "A.  Mac’s Blind Emission  —  Touch the water on EVERY integer k = 2 … 30  (Full Trial Division)",
        "Proper divisors  τ(t) − 2",
        ROSE,
        "Active emitters: 29 waves  (all integers 2–30)",
        [
            (12, "t = 12: 4 returns\n{2, 3, 4, 6}", 1.15),
            (24, "t = 24: 6 returns\n{2,3,4,6,8,12}", 0.9),
            (30, "t = 30: 6 returns\n{2,3,5,6,10,15}", 0.9),
        ],
    )

    draw_panel(
        ax2,
        prime_counts,
        "B.  Silence-Triggered Emission  —  Touch the water ONLY on silent beats  (Self-Generating Eratosthenes)",
        "Distinct prime factors  ω(t)",
        TEAL,
        "Active emitters: 10 waves  (primes 2–29 only)",
        [
            (12, "t = 12: 2 returns\n{2, 3}", 1.55),
            (24, "t = 24: 2 returns\n{2, 3}", 1.55),
            (30, "t = 30: 3 returns\n{2, 3, 5}", 1.35),
        ],
    )

    ax2.set_xlabel("Beat  t  (emerald diamonds mark identical prime silences in both architectures)", fontsize=11, fontweight="bold")
    ax2.set_xlim(1.2, T_MAX + 0.8)
    ax2.set_xticks(range(2, T_MAX + 1, 1))
    ax2.tick_params(axis="x", labelsize=8.5)

    out = PLATES_DIR / "plate_05_blind_vs_silence.png"
    fig.savefig(out)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Plate VI: Anatomy of the Silence Product R(p)
# ---------------------------------------------------------------------------
def make_plate_06() -> Path:
    fig, (ax_l, ax_r) = plt.subplots(1, 2, figsize=(15.6, 6.9))
    fig.subplots_adjust(left=0.06, right=0.96, top=0.79, bottom=0.12, wspace=0.22)
    add_plate_header(
        fig,
        "Plate VI · Anatomy of the Silence Product  R(t) = ∏ 4 sin²(πt/k)",
        "Exact positivity holds for every prime, yet R(p) reverses growth after p = 67 and decays exponentially toward zero",
        y_title=0.945,
    )

    # Left panel: ln R(p) for primes p <= 500
    primes = list(sp.primerange(2, 504))
    log_rs = []
    for p in primes:
        lr = sum(math.log(4.0 * math.sin(math.pi * p / k) ** 2) for k in range(2, p))
        log_rs.append(lr)

    ax_l.axhspan(0, 16, color=GOLD_SOFT, alpha=0.45, zorder=0, label="R(p) > 1")
    ax_l.axhspan(-46, 0, color=ROSE_SOFT, alpha=0.42, zorder=0, label="0 < R(p) < 1  (decay regime)")
    ax_l.axhline(0, color=INK, lw=1.2, ls="--", zorder=2)

    ax_l.plot(primes, log_rs, color=TEAL, lw=1.15, alpha=0.7, zorder=3)
    colors_pts = [EMERALD if lr >= 0 else ROSE for lr in log_rs]
    ax_l.scatter(primes, log_rs, s=20, color=colors_pts, edgecolor=BG, linewidth=0.35, zorder=4)

    # Key annotations (computed directly from log_rs so text always matches data)
    idx_67 = primes.index(67)
    ax_l.annotate(
        f"Peak  p = 67\nln R ≈ +{log_rs[idx_67]:.2f}  (R ≈ {math.exp(log_rs[idx_67]):,.0f})",
        xy=(67, log_rs[idx_67]),
        xytext=(125, 11.1),
        fontsize=8.4,
        fontweight="bold",
        color=EMERALD,
        bbox=dict(boxstyle="round,pad=0.24", facecolor=BG, edgecolor=EMERALD, lw=0.8),
        arrowprops=dict(arrowstyle="-|>", color=EMERALD, lw=1.0),
    )

    idx_167 = primes.index(167)
    ax_l.annotate(
        f"First below 1: p = 167\nln R ≈ {log_rs[idx_167]:.2f}",
        xy=(167, log_rs[idx_167]),
        xytext=(245, 5.2),
        fontsize=8.2,
        color=INK,
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG, edgecolor=BORDER, lw=0.8),
        arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0),
    )

    idx_503 = primes.index(503)
    ax_l.annotate(
        f"p = 503\nln R ≈ {log_rs[idx_503]:.2f}\nR ≈ 1.24 × 10⁻¹⁷",
        xy=(503, log_rs[idx_503]),
        xytext=(275, -40.8),
        fontsize=8.2,
        fontweight="bold",
        color=ROSE,
        bbox=dict(boxstyle="round,pad=0.24", facecolor=BG, edgecolor=ROSE, lw=0.8),
        arrowprops=dict(arrowstyle="-|>", color=ROSE, lw=1.0),
    )

    ax_l.text(
        0.03,
        0.06,
        "IEEE-754 float64 underflows to 0.0\nwell before p = 10,000 → false composites\nif evaluated numerically without logs/exactness.",
        transform=ax_l.transAxes,
        fontsize=8.0,
        color=ROSE,
        bbox=dict(boxstyle="round,pad=0.28", facecolor=BG, edgecolor=ROSE, lw=0.75, alpha=0.95),
    )

    ax_l.set_title("A.  Logarithm of Silence Product ln R(p)  for Primes p ≤ 503", fontsize=11.3, fontweight="bold", loc="left", pad=8)
    ax_l.set_xlabel("Prime  p", fontsize=10.5, fontweight="bold")
    ax_l.set_ylabel("ln R(p)", fontsize=10.5, fontweight="bold")
    ax_l.set_xlim(-5, 520)
    ax_l.set_ylim(-46, 15.5)
    ax_l.grid(color=BORDER, lw=0.5, alpha=0.55)
    ax_l.legend(loc="upper right", fontsize=8.3, facecolor=BG, edgecolor=BORDER)
    ax_l.spines["top"].set_visible(False)
    ax_l.spines["right"].set_visible(False)

    # Right panel: Individual factor profile 4 sin^2(97*pi/k) for k = 2..96
    p0 = 97
    ks = np.arange(2, p0)
    factors = 4.0 * np.sin(math.pi * p0 / ks) ** 2

    tail_start = (5 * p0) / 6.0  # 80.83 -> k >= 81
    ax_r.axvspan(tail_start, p0 - 0.5, color=ROSE_SOFT, alpha=0.65, zorder=0, label="Upper tail k > 5p/6  (every factor < 1)")
    ax_r.axhline(1.0, color=INK, lw=1.2, ls="--", zorder=2, label="Neutral factor  4 sin² = 1")
    ax_r.axhline(4.0, color=BORDER, lw=0.9, ls=":", zorder=1)

    pts_col = [ROSE if k > tail_start else (TEAL if f >= 1.0 else GOLD) for k, f in zip(ks, factors)]
    ax_r.vlines(ks, 0, factors, color=pts_col, lw=0.9, alpha=0.55, zorder=2)
    ax_r.scatter(ks, factors, s=26, color=pts_col, edgecolor=BG, linewidth=0.35, zorder=4)

    ax_r.annotate(
        "Tail compresses\nas 4π²(p−k)²/p² → 0",
        xy=(91, 4.0 * math.sin(math.pi * 97 / 91) ** 2),
        xytext=(77, 3.05),
        fontsize=8.1,
        fontweight="bold",
        color=ROSE,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.24", facecolor=BG, edgecolor=ROSE, lw=0.8),
        arrowprops=dict(arrowstyle="-|>", color=ROSE, lw=1.0),
    )

    ax_r.set_title("B.  Individual Factors  4 sin²(97π/k)  for Prime p = 97", fontsize=11.3, fontweight="bold", loc="left", pad=8)
    ax_r.set_xlabel("Wave index  k  (2 ≤ k ≤ 96)", fontsize=10.5, fontweight="bold")
    ax_r.set_ylabel("Factor quadrance  Q_k(97)", fontsize=10.5, fontweight="bold")
    ax_r.set_xlim(0, 99)
    ax_r.set_ylim(-0.1, 4.35)
    ax_r.grid(color=BORDER, lw=0.5, alpha=0.55)
    ax_r.legend(loc="upper left", fontsize=8.3, facecolor=BG, edgecolor=BORDER)
    ax_r.spines["top"].set_visible(False)
    ax_r.spines["right"].set_visible(False)

    out = PLATES_DIR / "plate_06_R_anatomy.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def main() -> None:
    print("Exporting canonical geometor.explorer SVGs...")
    svgs = export_canonical_svgs()
    for p in svgs:
        print(f"  SVG: {p.name} ({p.stat().st_size:,} bytes)")

    print("Rendering 6 editorial parchment plates...")
    for fn in (make_plate_01, make_plate_02, make_plate_03, make_plate_04, make_plate_05, make_plate_06):
        p = fn()
        print(f"  PNG: {p.name} ({p.stat().st_size:,} bytes)")

    print("Done.")


if __name__ == "__main__":
    main()
