"""Generate canonical Explorer SVG and 3 archival bridge plates for Crossroads."""

from __future__ import annotations

import math
import os
import sys
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib-primes-bridges")

REPO_ROOT = Path(__file__).resolve().parents[1]
_SRC_DIR = str(REPO_ROOT / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.patches as patches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from geometor.explorer.render import write_model_svg  # noqa: E402

from geometor.primes.bridges import (  # noqa: E402
    build_hyperbola_triad_model,
    divisor_hyperbola_pairs,
    franel_discrepancy,
)
from geometor.primes.one_ring import ripple_radius_exact  # noqa: E402
from geometor.primes.spectral import RIEMANN_ZEROS_30  # noqa: E402

CROSSROADS_DIR = REPO_ROOT / "docsrc" / "catalog" / "crossroads"
CROSSROADS_DIR.mkdir(parents=True, exist_ok=True)

BG = "#f8f5ee"
PANEL_BG = "#fdfbf6"
INK = "#231f1a"
MUTED = "#6b6358"
BORDER = "#d6cbb8"
GOLD = "#b07f10"
GOLD_SOFT = "#f2e4bd"
TEAL = "#0e7490"
TEAL_SOFT = "#d6eef5"
ROSE = "#9f1239"
ROSE_SOFT = "#f4dce2"
EMERALD = "#15803d"
EMERALD_SOFT = "#dcf0e2"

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
        "savefig.dpi": 200,
    }
)


def _header(fig: plt.Figure, kicker: str, title: str, subtitle: str) -> None:
    """Draw canonical GEOMETOR circumpunct plate header."""
    fig.text(
        0.5,
        0.955,
        f"⊙   {kicker.upper()}",
        ha="center",
        va="center",
        fontsize=8.5,
        color=GOLD,
        fontweight="bold",
    )
    fig.text(
        0.5,
        0.914,
        title,
        ha="center",
        va="center",
        fontsize=14.6,
        color=INK,
        fontweight="bold",
    )
    fig.text(
        0.5,
        0.873,
        subtitle,
        ha="center",
        va="center",
        fontsize=9.0,
        color=MUTED,
        style="italic",
    )


def _footer(fig: plt.Figure, note: str) -> None:
    """Draw archival footer note."""
    fig.text(0.5, 0.025, note, ha="center", va="center", fontsize=7.6, color=MUTED)


def build_svg() -> None:
    """Export exact symbolic hyperbola triad Explorer SVG at n = 12."""
    model = build_hyperbola_triad_model(12)
    write_model_svg(
        model,
        CROSSROADS_DIR / "hyperbola_triad_12.svg",
        theme="parchment",
        include_style=True,
        embed_model_json=True,
        smart_labels=True,
    )


def build_bridge_01_hyperbola_triad() -> None:
    """Bridge 1: One Ring (P.1) <-> Parabola Sieve (P.5) <-> ATG Hyperbola (P.13)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13.2, 5.1))
    fig.subplots_adjust(left=0.05, right=0.97, top=0.79, bottom=0.14, wspace=0.25)
    _header(
        fig,
        "GEOMETOR Primes · Crossroads Bridge 1",
        "The Divisor Hyperbola Triad: P.1 ↔ P.5 ↔ P.13",
        "One Ring (n/k mod 1), Parabola Sieve (x = y²), and ATG Solid (z = km) "
        "all slice the same hyperbola km = n",
    )

    # Panel 1: One Ring pool at t = 12
    rim = patches.Circle((0, 0), 0.5, fill=False, edgecolor=INK, linewidth=1.6, zorder=3)
    ax1.add_patch(rim)
    for k in range(2, 12):
        r = float(ripple_radius_exact(k, 12))
        if r > 0:
            c = patches.Circle(
                (0, 0), r, fill=False, edgecolor=TEAL, linewidth=0.9, alpha=0.65, zorder=2
            )
            ax1.add_patch(c)
    ax1.plot(0, 0, "o", color=ROSE, markersize=9.5, zorder=5)
    ax1.text(
        0,
        -0.59,
        "4 returns at O: k ∈ {2, 3, 4, 6}",
        ha="center",
        va="top",
        fontsize=7.6,
        color=ROSE,
        fontweight="bold",
    )
    ax1.set_xlim(-0.62, 0.62)
    ax1.set_ylim(-0.68, 0.58)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("P.1 · Periodic View (One Ring, t = 12)", fontsize=9.8, pad=8)

    # Panel 2: Parabola Sieve x = y^2 showing chords hitting x = 12 vs untouched x = 13
    ys = np.linspace(-6.3, 6.3, 300)
    ax2.plot(ys * ys, ys, color=TEAL, linewidth=1.6, zorder=2)
    ax2.axhline(0, color=INK, linewidth=1.0, zorder=2)
    for i, j in divisor_hyperbola_pairs(12):
        ax2.plot([i * i, j * j], [-i, j], color=ROSE, linewidth=1.7, zorder=3)
        ax2.plot([i * i, j * j], [-i, j], "o", color=GOLD, markersize=4.5, zorder=4)
    ax2.plot(12, 0, "x", color=ROSE, markersize=8.5, markeredgewidth=2.0, zorder=5)
    ax2.plot(13, 0, "o", color=EMERALD, markersize=7.0, zorder=5)
    ax2.text(
        12,
        -1.05,
        "12",
        ha="center",
        va="top",
        fontsize=8.2,
        color=ROSE,
        fontweight="bold",
        bbox={"facecolor": PANEL_BG, "edgecolor": "none", "pad": 0.6, "alpha": 0.85},
    )
    ax2.text(
        13.5,
        1.05,
        "13 (prime)",
        ha="left",
        va="bottom",
        fontsize=7.8,
        color=EMERALD,
        fontweight="bold",
        bbox={"facecolor": PANEL_BG, "edgecolor": "none", "pad": 0.6, "alpha": 0.85},
    )
    ax2.set_xlim(-1, 39)
    ax2.set_ylim(-6.8, 6.8)
    ax2.set_xlabel("x = i·j")
    ax2.set_ylabel("y")
    ax2.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax2.set_title("P.5 · Projective View (Parabola x = y²)", fontsize=9.8, pad=8)

    # Panel 3: ATG Hyperbola slice km = 12 vs km = 13 in k-m plane
    ks = np.linspace(1.6, 4.2, 200)
    ax3.plot(ks, ks, color=GOLD, linestyle="--", linewidth=1.2, label="Birth diagonal k = m")
    ax3.plot(ks, 12.0 / ks, color=ROSE, linewidth=1.8, label="Composite km = 12")
    ax3.plot(ks, 13.0 / ks, color=EMERALD, linewidth=1.6, linestyle=":", label="Prime km = 13")
    for k_i in range(2, 5):
        for m_i in range(k_i, 8):
            ax3.plot(k_i, m_i, "o", color=BORDER, markersize=4.0, zorder=1)
    for k_c, m_c in divisor_hyperbola_pairs(12):
        ax3.plot(k_c, m_c, "o", color=ROSE, markersize=7.5, zorder=5)
        ax3.text(
            k_c + 0.12,
            m_c + 0.16,
            f"({k_c}, {m_c})",
            fontsize=7.8,
            color=ROSE,
            fontweight="bold",
        )
    ax3.set_xlim(1.5, 4.4)
    ax3.set_ylim(1.5, 7.6)
    ax3.set_xlabel("Short side k")
    ax3.set_ylabel("Long side m")
    ax3.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax3.legend(
        loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.2
    )
    ax3.set_title("P.13 · Volumetric Slice (ATG km = n)", fontsize=9.8, pad=8)

    _footer(
        fig,
        "geometor.primes.bridges · Composite 12 hits (2,6) & (3,4) in all three models; "
        "prime 13 leaves every view untouched",
    )
    fig.savefig(CROSSROADS_DIR / "bridge_01_hyperbola_triad.png")
    plt.close(fig)


def build_bridge_02_sqrt_clock() -> None:
    """Bridge 2: Sacks spiral turns <-> Legendre/Andrica <-> ATG roof collapses."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.8, 5.5), gridspec_kw={"width_ratios": [1.0, 1.35]}
    )
    fig.subplots_adjust(left=0.06, right=0.96, top=0.79, bottom=0.15, wspace=0.22)
    _header(
        fig,
        "GEOMETOR Primes · Crossroads Bridge 2",
        "The Square-Root Clock: P.8 ↔ P.9–P.10 ↔ P.13",
        "Each Sacks turn Δ√n = 1 aligns Legendre’s square interval, Andrica’s ceiling, "
        "and ATG column births / roof collapses",
    )

    # Left panel: Sacks spiral annulus r in [10, 13]
    ts = np.linspace(10.0, 13.0, 900)
    ax1.plot(ts * np.cos(2 * np.pi * ts), ts * np.sin(2 * np.pi * ts), color=BORDER, lw=1.0)
    ax1.plot([9.6, 13.6], [0, 0], color=GOLD, linestyle="--", linewidth=1.3, zorder=2)

    # Highlight Andrica arc 113 -> 127
    t_arc = np.linspace(math.sqrt(113), math.sqrt(127), 200)
    ax1.plot(
        t_arc * np.cos(2 * np.pi * t_arc),
        t_arc * np.sin(2 * np.pi * t_arc),
        color=ROSE,
        linewidth=2.4,
        zorder=3,
        label="Gap 113 → 127 (0.639 turns)",
    )
    for n in range(100, 170):
        r = math.sqrt(n)
        th = 2.0 * math.pi * r
        x, y = r * math.cos(th), r * math.sin(th)
        if n in (100, 121, 144, 169):
            k_sq = int(round(r))
            ax1.plot(x, y, "s", color=GOLD, markersize=6.2, markeredgecolor=INK, lw=0.6, zorder=5)
            dy_s = 1.15 if k_sq % 2 == 0 else -1.15
            va_s = "bottom" if dy_s > 0 else "top"
            ax1.text(
                x,
                y + dy_s,
                f"{k_sq}²",
                ha="center",
                va=va_s,
                fontsize=7.2,
                color=GOLD,
                fontweight="bold",
            )
        elif bool(sp.isprime(n)):
            col = ROSE if n in (113, 127) else TEAL
            ax1.plot(x, y, "o", color=col, markersize=5.2, zorder=4)
            if n in (113, 127):
                ax1.text(
                    x * 1.11,
                    y * 1.11,
                    str(n),
                    ha="center",
                    va="center",
                    fontsize=7.6,
                    color=ROSE,
                    fontweight="bold",
                )
    ax1.set_xlim(-14.2, 14.5)
    ax1.set_ylim(-14.2, 14.2)
    ax1.set_aspect("equal")
    ax1.set_xlabel("x = √n cos(2π√n)")
    ax1.set_ylabel("y = √n sin(2π√n)")
    ax1.set_title("Sacks Turns 10 → 13 (100 ≤ n ≤ 169)", fontsize=10.2, pad=8)
    ax1.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax1.legend(loc="lower left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.4)

    # Right panel: Linearized sqrt(n) clock from 10 to 13
    for h in (10, 11, 12, 13):
        ax2.axvline(h, color=GOLD, linestyle="-", linewidth=1.6, zorder=2)
        lbl = f"{h}²={h * h}\n(ATG birth)" if h in (11, 13) else f"{h}²={h * h}"
        ha_h = "right" if h == 13 else "left"
        dx_h = -0.04 if h == 13 else 0.04
        ax2.text(
            h + dx_h,
            2.72,
            lbl,
            ha=ha_h,
            va="top",
            fontsize=7.3,
            color=GOLD,
            fontweight="bold",
        )
    for h in (10, 11, 12):
        mid = math.sqrt(h * (h + 1))
        ax2.axvline(mid, color=BORDER, linestyle=":", linewidth=1.1, zorder=1)
        ax2.text(mid, 1.98, f"{h}·{h + 1}", ha="center", va="bottom", fontsize=6.8, color=MUTED)

    primes = [n for n in range(100, 170) if bool(sp.isprime(n))]
    roots = [math.sqrt(p) for p in primes]
    ax2.scatter(
        roots,
        [1.5] * len(roots),
        s=44,
        c=TEAL,
        edgecolors=PANEL_BG,
        lw=0.6,
        zorder=4,
        label="Primes on √n",
    )
    ax2.plot(
        [math.sqrt(113), math.sqrt(127)],
        [1.5, 1.5],
        color=ROSE,
        lw=3.0,
        zorder=3,
        label="113 → 127 (Δ√p = 0.639 < 1)",
    )
    ax2.scatter(
        [math.sqrt(121), math.sqrt(169)],
        [0.85, 0.85],
        s=58,
        c=ROSE,
        marker="D",
        zorder=5,
        label="Prime-square roof collapse (A₁ = 0)",
    )
    ax2.set_xlim(9.92, 13.10)
    ax2.set_ylim(0.0, 2.90)
    ax2.set_yticks([0.85, 1.5])
    ax2.set_yticklabels(["ATG Roof\nA₁ = 0", "Primes &\nGaps"], fontsize=8.0)
    ax2.set_xlabel("Square-root coordinate √n (1 unit = 1 Sacks turn = 1 Legendre interval)")
    ax2.set_title("Synchronized Clock: Sacks, Oppermann & ATG Births", fontsize=10.2, pad=8)
    ax2.grid(axis="x", color=BORDER, linestyle=":", linewidth=0.55)
    ax2.legend(loc="lower right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.3)

    _footer(
        fig,
        "geometor.primes.bridges · Crossing √n = h simultaneously closes a Sacks turn, "
        "opens Legendre's window, and births ATG column h",
    )
    fig.savefig(CROSSROADS_DIR / "bridge_02_sqrt_clock.png")
    plt.close(fig)


def build_bridge_03_farey_riemann_spectral() -> None:
    """Bridge 3: Franel-Landau Farey discrepancy <-> One Ring vs Riemann harmonics."""
    qs = list(range(2, 41))
    discs = [franel_discrepancy(q) for q in qs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.4))
    fig.subplots_adjust(left=0.07, right=0.96, top=0.79, bottom=0.15, wspace=0.23)
    _header(
        fig,
        "GEOMETOR Primes · Crossroads Bridge 3",
        "The Rational-to-Spectral Bridge: P.2 ↔ P.3 ↔ P.12",
        "Franel–Landau Farey discrepancy (equivalent to RH) bridges Ford circles "
        "and Euler phases to Riemann’s ζ-zero harmonics",
    )

    ax1.plot(
        qs, discs, color=TEAL, linewidth=1.7, marker="o", markersize=3.2, label="Franel D_F(Q)"
    )
    q_arr = np.array(qs, dtype=float)
    ax1.plot(
        q_arr,
        0.28 * np.sqrt(q_arr),
        color=ROSE,
        linestyle="--",
        linewidth=1.3,
        label="RH envelope ~ 0.28·√Q",
    )
    ax1.set_xlim(1, 41.5)
    ax1.set_ylim(0, 2.05)
    ax1.set_xlabel("Farey / Ford order Q")
    ax1.set_ylabel("Discrepancy Σ |r_j − j/M|")
    ax1.set_title("Franel–Landau Farey Discrepancy (1924)", fontsize=10.2, pad=8)
    ax1.grid(color=BORDER, linestyle=":", linewidth=0.6)
    ax1.legend(loc="upper left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.6)

    # Right panel: Direct-space One Ring silence impulses vs 30-zero spectral resonance
    xs = np.linspace(2.0, 40.0, 1100)
    ln_xs = np.log(xs)
    spec_sig = np.zeros_like(xs)
    for gamma in RIEMANN_ZEROS_30:
        spec_sig += -np.cos(gamma * ln_xs)
    spec_norm = spec_sig / np.max(np.abs(spec_sig))

    ax2.plot(
        xs, spec_norm, color=TEAL, linewidth=1.15, label="30-zero spectral sum −Σ cos(γ_k ln x)"
    )
    ax2.axhline(0, color=BORDER, linewidth=0.8)
    primes = [p for p in range(2, 41) if bool(sp.isprime(p))]
    for idx, p in enumerate(primes):
        ax2.axvline(
            p,
            color=EMERALD,
            linestyle=":",
            linewidth=0.85,
            alpha=0.72,
            label="One Ring prime silence" if idx == 0 else None,
        )
    ax2.set_xlim(2, 40)
    ax2.set_ylim(-0.75, 1.18)
    ax2.set_xlabel("x (primes marked by vertical silence lines)")
    ax2.set_ylabel("Normalized harmonic response")
    ax2.set_title("Direct-Space Silence vs. Spectral Spikes", fontsize=10.2, pad=8)
    ax2.grid(axis="y", color=BORDER, linestyle=":", linewidth=0.55)
    ax2.legend(loc="lower right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.4)

    _footer(
        fig,
        "Franel–Landau (1924): D_F(Q) = O(Q^{1/2+ε}) ⇔ RH · "
        "One Ring 1/k waves and Riemann γ_k harmonics peak at the same primes",
    )
    fig.savefig(CROSSROADS_DIR / "bridge_03_farey_riemann_spectral.png")
    plt.close(fig)


def main() -> None:
    """Build all Crossroads SVG and archival bridge plates."""
    build_svg()
    build_bridge_01_hyperbola_triad()
    build_bridge_02_sqrt_clock()
    build_bridge_03_farey_riemann_spectral()
    print("Generated Crossroads SVG and 3 archival bridge plates.")


if __name__ == "__main__":
    main()
