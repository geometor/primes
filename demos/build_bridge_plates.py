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

from geometor.primes.apollonian import (  # noqa: E402
    apollonian_gasket_strip,
    build_apollonian_ford_model,
    gaussian_ford_spheres,
)
from geometor.primes.bridges import (  # noqa: E402
    build_hyperbola_triad_model,
    divisor_hyperbola_pairs,
    franel_discrepancy,
)
from geometor.primes.ford import (  # noqa: E402
    farey_sequence,
    ford_circle_params,
    ford_prime_comb,
    ford_water_drops,
)
from geometor.primes.goldbach import (  # noqa: E402
    TWIN_PRIME_CONSTANT,
    goldbach_comet_series,
    goldbach_pairs,
    twin_ring_mirror_silence,
)
from geometor.primes.hofstadter import hofstadter_butterfly_points  # noqa: E402
from geometor.primes.hpim import (  # noqa: E402
    build_hpim_stone_water_model,
    hpim_continuous_area,
    hpim_divisor_jump,
    hpim_lattice_count,
    hpim_residual,
)
from geometor.primes.mertens import (  # noqa: E402
    build_stern_brocot_model,
    farey_exponential_sum,
    mertens_M,
    mobius_mu,
    poincare_disk_map,
    stern_brocot_tree,
)
from geometor.primes.modular import (  # noqa: E402
    build_primorial_wheel_model,
    modular_multiplication_chords,
    primorial_wheel_spokes,
)
from geometor.primes.one_ring import ripple_radius_exact  # noqa: E402
from geometor.primes.spectral import (  # noqa: E402
    RIEMANN_ZEROS_30,
    gue_wigner_surmise,
    hofstadter_level_spacings,
    montgomery_pair_correlation,
    poisson_spacing_density,
    unfolded_zeta_spacings,
)
from geometor.primes.spirals import (  # noqa: E402
    GOLDEN_ANGLE,
    build_ulam_spiral_model,
    fibonacci_parastichy_survival,
    polar_prime_coords,
)

CROSSROADS_DIR = REPO_ROOT / "docsrc" / "catalog" / "crossroads"
CROSSROADS_DIR.mkdir(parents=True, exist_ok=True)
HOFSTADTER_DIR = (
    REPO_ROOT
    / "docsrc"
    / "catalog"
    / "05-complex-lattices-and-spectral"
    / "03-hofstadter-butterfly"
)
HOFSTADTER_DIR.mkdir(parents=True, exist_ok=True)
STERN_BROCOT_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "01-wave-and-circle-sieves" / "04-stern-brocot-poincare"
)
STERN_BROCOT_DIR.mkdir(parents=True, exist_ok=True)
MERTENS_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "05-complex-lattices-and-spectral" / "04-mertens-ford-ring"
)
MERTENS_DIR.mkdir(parents=True, exist_ok=True)
ULAM_DIR = REPO_ROOT / "docsrc" / "catalog" / "03-spirals-and-quadratics" / "02-ulam-spiral"
ULAM_DIR.mkdir(parents=True, exist_ok=True)
POLAR_GALAXY_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "03-spirals-and-quadratics" / "04-polar-prime-galaxy"
)
POLAR_GALAXY_DIR.mkdir(parents=True, exist_ok=True)
VOGEL_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "03-spirals-and-quadratics" / "05-vogel-golden-spiral"
)
VOGEL_DIR.mkdir(parents=True, exist_ok=True)
CARDIOIDS_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "01-wave-and-circle-sieves" / "05-modular-cardioids"
)
CARDIOIDS_DIR.mkdir(parents=True, exist_ok=True)
WHEEL_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "02-parabolic-and-classical-sieves" / "03-primorial-wheel"
)
WHEEL_DIR.mkdir(parents=True, exist_ok=True)
APOLLONIAN_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "01-wave-and-circle-sieves" / "06-apollonian-ford-spheres"
)
APOLLONIAN_DIR.mkdir(parents=True, exist_ok=True)
GOLDBACH_DIR = (
    REPO_ROOT / "docsrc" / "catalog" / "01-wave-and-circle-sieves" / "07-goldbach-mirror"
)
GOLDBACH_DIR.mkdir(parents=True, exist_ok=True)
GUE_DIR = (
    REPO_ROOT
    / "docsrc"
    / "catalog"
    / "05-complex-lattices-and-spectral"
    / "05-gue-spectral-repulsion"
)
GUE_DIR.mkdir(parents=True, exist_ok=True)

BG = "#0e1217"
PANEL_BG = "#141a22"
INK = "#ece7dc"
MUTED = "#98a4b5"
BORDER = "#2c3646"
GOLD = "#f0be59"
GOLD_SOFT = "#2b2416"
TEAL = "#38bdf8"
TEAL_SOFT = "#112a38"
ROSE = "#fb7185"
ROSE_SOFT = "#351721"
EMERALD = "#4ade80"
EMERALD_SOFT = "#132e20"
BLUE = "#60a5fa"
SKYLINE = "#566882"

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
        theme="dark",
        include_style=True,
        embed_model_json=True,
        smart_labels=True,
    )
    hpim_model = build_hpim_stone_water_model(113)
    write_model_svg(
        hpim_model,
        CROSSROADS_DIR / "hpim_stone_water_113.svg",
        theme="dark",
        include_style=True,
        embed_model_json=True,
        smart_labels=True,
    )
    sb_model = build_stern_brocot_model(4)
    write_model_svg(
        sb_model,
        STERN_BROCOT_DIR / "stern_brocot_d4.svg",
        theme="dark",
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


def _draw_ford_skyline(
    ax: plt.Axes,
    max_q: int,
    *,
    y_max: float = 0.56,
    base_alpha: float = 0.78,
    base_lw: float = 0.90,
) -> None:
    """Draw Farey/Ford circles ``F_{max_q}`` on ``[0, 1]`` in Dark Observatory style."""
    for frac in farey_sequence(max_q):
        cx, cy, r = ford_circle_params(frac)
        cxf, cyf, rf = float(cx), float(cy), float(r)
        circ = patches.Circle(
            (cxf, cyf),
            rf,
            facecolor=TEAL_SOFT if int(frac.q) <= 3 else "none",
            edgecolor="#475569" if int(frac.q) > 4 else "#64748b",
            linewidth=base_lw,
            alpha=base_alpha,
            zorder=1,
        )
        ax.add_patch(circ)
    ax.axhline(0, color=INK, linewidth=1.1, zorder=2)
    ax.set_xlim(-0.04, 1.04)
    ax.set_ylim(-0.07, y_max)


def build_bridge_04_ford_rosetta() -> None:
    """Bridge 4: Ford Circle Rosetta Stone — Prime Comb & Water Drops for n=12 vs n=13."""
    fig, axes = plt.subplots(2, 2, figsize=(12.6, 7.6))
    fig.subplots_adjust(left=0.06, right=0.97, top=0.83, bottom=0.11, hspace=0.40, wspace=0.18)
    _header(
        fig,
        "GEOMETOR Primes · Crossroads Bridge 4",
        "The Ford Circle Rosetta Stone: Prime Comb & Water Drops",
        "Every slot k/n either blooms fresh or hides under an ancestor circle; "
        "every HPIM remainder δ_k(n) rides its own Ford circle",
    )

    # Top row: Prime Comb n = 12 vs n = 13 (magnified y in [0, 0.28] to show eclipsed beams)
    for col_idx, n_val in enumerate((12, 13)):
        ax = axes[0, col_idx]
        _draw_ford_skyline(ax, n_val, y_max=0.30, base_alpha=0.72, base_lw=0.85)
        comb = ford_prime_comb(n_val)
        fresh_x: list[float] = []
        eclip_x: list[float] = []
        for row in comb:
            frac = row["fraction"]
            fx = float(frac)  # type: ignore[arg-type]
            is_fresh = bool(row["is_fresh"])
            _, acy, ar = row["ancestor_circle"]  # type: ignore[misc]
            acyf, arf = float(acy), float(ar)
            if is_fresh:
                fresh_x.append(fx)
                circ = patches.Circle(
                    (fx, arf),
                    arf,
                    facecolor=EMERALD_SOFT,
                    edgecolor=EMERALD,
                    linewidth=1.5,
                    zorder=4,
                )
                ax.add_patch(circ)
            else:
                eclip_x.append(fx)
                # Shadow beam from baseline slot up to ancestor circle center
                top_y = min(acyf, 0.275)
                ax.plot([fx, fx], [0.0, top_y], color=ROSE, lw=1.25, alpha=0.8, zorder=3)
                if acyf <= 0.26:
                    ax.plot(fx, acyf, "o", color=ROSE, markersize=4.5, zorder=5)
                else:
                    ax.plot(fx, 0.275, "^", color=ROSE, markersize=4.5, zorder=5)
        if fresh_x:
            ax.scatter(
                fresh_x,
                [0.0] * len(fresh_x),
                s=34,
                c=EMERALD,
                edgecolors=PANEL_BG,
                lw=0.6,
                zorder=6,
                label=f"Fresh slot q = {n_val} ({len(fresh_x)})",
            )
        if eclip_x:
            ax.scatter(
                eclip_x,
                [0.0] * len(eclip_x),
                s=36,
                c=ROSE,
                marker="x",
                lw=1.5,
                zorder=6,
                label=f"Eclipsed by ancestor ({len(eclip_x)})",
            )
        # Callout fractions for key anchors
        if n_val == 12:
            for lbl, px, py in [
                ("1/2↑", 0.5, 0.281),
                ("1/3", 1 / 3, 0.088),
                ("2/3", 2 / 3, 0.088),
                ("1/4", 0.25, 0.056),
                ("3/4", 0.75, 0.056),
            ]:
                ax.text(
                    px,
                    py,
                    lbl,
                    ha="center",
                    va="bottom",
                    fontsize=6.8,
                    color=ROSE,
                    fontweight="bold",
                )
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_xticklabels(["0", "1/4", "1/2", "3/4", "1"])
        ax.set_ylabel("Circle height y = 1/(2q²)")
        status = "COMPOSITE · φ(12) = 4 of 11" if n_val == 12 else "PRIME · φ(13) = 12 of 12"
        title_col = ROSE if n_val == 12 else EMERALD
        ax.set_title(
            f"Prime Comb at n = {n_val}  ({status})",
            fontsize=9.8,
            pad=7,
            color=title_col,
            fontweight="bold",
        )
        ax.legend(
            loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.0
        )

    # Bottom row: Water Drops delta_k(n) = (n mod k) / k on Ford skyline
    for col_idx, n_val in enumerate((12, 13)):
        ax = axes[1, col_idx]
        _draw_ford_skyline(ax, n_val, y_max=0.30, base_alpha=0.75, base_lw=0.85)
        drops = ford_water_drops(n_val)
        hit_ks: list[int] = []
        free_x: list[float] = []
        free_y: list[float] = []
        for row in drops:
            k_val = int(row["k"])  # type: ignore[arg-type]
            delta = row["delta"]
            dx = float(delta)  # type: ignore[arg-type]
            _, dcy, dr = row["circle"]  # type: ignore[misc]
            dcyf, drf = float(dcy), float(dr)
            is_zero = bool(row["is_zero_return"])
            if is_zero:
                hit_ks.append(k_val)
            else:
                cy_plot = min(dcyf + drf, 0.255)
                free_x.append(dx)
                free_y.append(cy_plot)
                circ = patches.Circle(
                    (dx, dcyf),
                    drf,
                    facecolor=TEAL_SOFT,
                    edgecolor=TEAL,
                    linewidth=1.1,
                    alpha=0.72,
                    zorder=3,
                )
                ax.add_patch(circ)
                ax.plot([dx, dx], [0.0, cy_plot], color=TEAL, lw=0.75, alpha=0.45, zorder=2)

        if free_x:
            ax.scatter(
                free_x,
                free_y,
                s=38,
                c=TEAL,
                edgecolors=PANEL_BG,
                lw=0.6,
                zorder=5,
                label=f"Interior drops ({len(free_x)})",
            )
        if hit_ks:
            ax.scatter(
                [0.0],
                [0.02],
                s=110,
                c=ROSE,
                edgecolors=PANEL_BG,
                lw=1.0,
                zorder=6,
                label=f"Zero returns on C(0/1): k ∈ {{{', '.join(map(str, hit_ks))}}}",
            )
            ax.annotate(
                f"4 drops collapse\non C(0/1): {{{', '.join(map(str, hit_ks))}}}",
                xy=(0.01, 0.03),
                xytext=(0.13, 0.19),
                fontsize=7.1,
                color=ROSE,
                fontweight="bold",
                arrowprops={"arrowstyle": "->", "color": ROSE, "lw": 1.1},
                bbox={"facecolor": PANEL_BG, "edgecolor": ROSE, "lw": 0.7, "pad": 2.5},
            )
        else:
            ax.scatter(
                [0.0],
                [0.0],
                s=42,
                facecolors="none",
                edgecolors=EMERALD,
                lw=1.6,
                zorder=6,
                label="0 returns on C(0/1) — silent!",
            )
            ax.text(
                0.19,
                0.22,
                "All 11 drops hover\nclear of C(0/1)",
                ha="center",
                va="center",
                fontsize=7.1,
                color=EMERALD,
                fontweight="bold",
                bbox={"facecolor": EMERALD_SOFT, "edgecolor": EMERALD, "lw": 0.7, "pad": 2.6},
                zorder=6,
            )

        ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_xticklabels(["0 (return)", "1/4", "1/2", "3/4", "1"])
        ax.set_xlabel("Phase / Shortfall δ_k(n) = (n mod k) / k")
        ax.set_ylabel("Circle top y = 1/q²")
        tag_txt = "COMPOSITE · 4 RETURNS" if n_val == 12 else "PRIME · PURE FLOW"
        title_col = ROSE if n_val == 12 else EMERALD
        ax.set_title(
            f"Water Drops at n = {n_val}  ({tag_txt})",
            fontsize=9.8,
            pad=7,
            color=title_col,
            fontweight="bold",
        )
        ax.legend(
            loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=6.9
        )

    _footer(
        fig,
        "geometor.primes.ford · n prime ⇔ unbroken Ford comb (φ(n) = n−1) "
        "⇔ zero HPIM/One Ring water drops collapse onto C(0/1)",
    )
    fig.savefig(CROSSROADS_DIR / "bridge_04_ford_rosetta.png")
    plt.close(fig)


def build_bridge_05_stone_water_hpim() -> None:
    """Bridge 5: HPIM Stone L(t), Water residual R(t), and logarithmic flattening."""
    fig = plt.figure(figsize=(12.6, 5.4))
    gs = fig.add_gridspec(
        2, 2, width_ratios=[1.25, 1.0], height_ratios=[1.15, 0.95], hspace=0.34, wspace=0.24
    )
    fig.subplots_adjust(left=0.065, right=0.965, top=0.79, bottom=0.13)
    _header(
        fig,
        "GEOMETOR Primes · Crossroads Bridge 5",
        "Stone & Water: HPIM-ATG-3D Conservation & Log Flattening",
        "“What the stone has forgotten, the water has kept as flow” — "
        "L(t) keeps the floor, R(t) = A(t) − L(t) keeps every δ_k",
    )

    ts = list(range(4, 46))
    a_vals = [hpim_continuous_area(float(t)) for t in ts]
    l_vals = [float(hpim_lattice_count(t)) for t in ts]
    r_vals = [hpim_residual(t) for t in ts]
    primes = [t for t in ts if hpim_divisor_jump(t) == 0]

    # Top-left: Continuous Water Area A(t) vs Discrete Stone Staircase L(t)
    ax_top = fig.add_subplot(gs[0, 0])
    ax_top.plot(ts, a_vals, color=TEAL, lw=1.7, label="Water envelope A(t) = t ln(t/4) − t + 4")
    ax_top.step(ts, l_vals, where="post", color=INK, lw=1.45, label="Stone staircase L(t)")
    for p in primes:
        ax_top.plot(p, hpim_lattice_count(p), "o", color=EMERALD, markersize=4.2, zorder=5)
    ax_top.plot(
        [], [], "o", color=EMERALD, markersize=4.5, label="Prime plateau J(p) = 0"
    )
    ax_top.set_ylabel("Count / Area")
    ax_top.set_title("Stone L(t) vs. Continuous Area A(t)", fontsize=9.6, pad=6)
    ax_top.set_xlim(3.5, 45.8)
    ax_top.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax_top.legend(
        loc="upper left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.1
    )

    # Bottom-left: Sawtooth Water Residual R(t) = A(t) - L(t)
    ax_bot = fig.add_subplot(gs[1, 0], sharex=ax_top)
    ax_bot.plot(ts, r_vals, color=TEAL, lw=1.5, label="Residual Water R(t) = A(t) − L(t)")
    ax_bot.fill_between(ts, 0, r_vals, color=TEAL_SOFT, alpha=0.65)
    ax_bot.axhline(0, color=BORDER, lw=0.9)
    ax_bot.scatter(
        primes,
        [hpim_residual(p) for p in primes],
        s=34,
        c=EMERALD,
        edgecolors=PANEL_BG,
        lw=0.6,
        zorder=5,
        label="Prime plateau J(p) = 0",
    )
    ax_bot.set_xlabel("Level t")
    ax_bot.set_ylabel("R(t) = A(t) − L(t)")
    ax_bot.set_title("Geometric Residual R(t) = Smooth + 2Σδ_k − (h − 1)", fontsize=9.4, pad=5)
    ax_bot.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax_bot.legend(
        loc="lower left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.0
    )

    # Right (full height): Logarithmic flattening (u, v) = (ln k, ln m)
    ax_r = fig.add_subplot(gs[:, 1])
    u_pts: list[float] = []
    v_pts: list[float] = []
    for k in range(2, 11):
        for m in range(2, 11):
            if k * m <= 24:
                u_pts.append(math.log(k))
                v_pts.append(math.log(m))
    ax_r.scatter(u_pts, v_pts, s=26, c=BORDER, edgecolors=MUTED, lw=0.5, zorder=2, label="km ≤ 24")

    # Line u + v = ln(12) (hits) vs u + v = ln(13) (misses)
    us = np.linspace(math.log(1.85), math.log(7.2), 100)
    ax_r.plot(
        us,
        math.log(12.0) - us,
        color=ROSE,
        lw=1.9,
        zorder=3,
        label="Composite: u + v = ln 12",
    )
    ax_r.plot(
        us,
        math.log(13.0) - us,
        color=EMERALD,
        lw=1.7,
        linestyle="--",
        zorder=3,
        label="Prime: u + v = ln 13 (empty!)",
    )
    for k_h, m_h in [(2, 6), (3, 4), (4, 3), (6, 2)]:
        uk, vm = math.log(k_h), math.log(m_h)
        ax_r.plot(uk, vm, "o", color=ROSE, markersize=7.0, zorder=5)
        ax_r.text(
            uk - 0.03,
            vm - 0.055,
            f"({k_h},{m_h})",
            ha="right",
            va="top",
            fontsize=7.2,
            color=ROSE,
            fontweight="bold",
        )
    ax_r.set_xlim(math.log(1.8), math.log(7.8))
    ax_r.set_ylim(math.log(1.8), math.log(7.8))
    ticks = [2, 3, 4, 5, 6, 7]
    ax_r.set_xticks([math.log(x) for x in ticks])
    ax_r.set_xticklabels([str(x) for x in ticks])
    ax_r.set_yticks([math.log(x) for x in ticks])
    ax_r.set_yticklabels([str(x) for x in ticks])
    ax_r.set_aspect("equal")
    ax_r.set_xlabel("u = ln k")
    ax_r.set_ylabel("v = ln m")
    ax_r.set_title("Log Flattening: km = n → u + v = ln n", fontsize=9.8, pad=6)
    ax_r.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax_r.legend(
        loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.2
    )

    _footer(
        fig,
        "geometor.primes.hpim · Page 8 identity verified to < 10⁻¹²: "
        "every 3D column shortfall δ_k(n) equals One Ring phase φ_k(n)",
    )
    fig.savefig(CROSSROADS_DIR / "bridge_05_stone_water_hpim.png")
    plt.close(fig)


def build_hofstadter_ford_plate() -> None:
    """Catalog P.14: Hofstadter's Butterfly aligned over Ford Circle packing."""
    fig, (ax_top, ax_bot) = plt.subplots(
        2,
        1,
        figsize=(12.0, 7.6),
        sharex=True,
        gridspec_kw={"height_ratios": [1.85, 1.0]},
    )
    fig.subplots_adjust(left=0.07, right=0.965, top=0.835, bottom=0.095, hspace=0.10)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.14 · Quantum–Rational Bridge",
        "Hofstadter’s Butterfly & Ford Circle Packing",
        "Harper’s potential 2 − 2cos(2πn/k) = 4sin²(πn/k) equals One Ring quadrance; "
        "fractal gaps align with Farey/Ford tangency |ps − qr| = 1",
    )

    alphas, energies = hofstadter_butterfly_points(48)
    ax_top.scatter(
        alphas,
        energies,
        s=1.15,
        c=INK,
        alpha=0.82,
        edgecolors="none",
        rasterized=True,
        zorder=3,
    )
    ax_top.set_ylim(-4.22, 4.22)
    ax_top.set_ylabel("Harper Energy E")
    ax_top.set_title("Hofstadter’s Butterfly (F₄₈ Rational Fluxes α = p/q)", fontsize=9.8, pad=6)
    ax_top.grid(axis="y", color=BORDER, linestyle=":", linewidth=0.55)

    # Bottom panel: Ford circle packing F_12 sharing exact alpha in [0, 1] axis
    _draw_ford_skyline(ax_bot, 12, y_max=0.58, base_alpha=0.85, base_lw=1.05)
    # Highlight major anchor circles in gold/teal
    anchors = [
        (sp.Rational(1, 5), "1/5"),
        (sp.Rational(1, 4), "1/4"),
        (sp.Rational(1, 3), "1/3"),
        (sp.Rational(2, 5), "2/5"),
        (sp.Rational(1, 2), "1/2"),
        (sp.Rational(3, 5), "3/5"),
        (sp.Rational(2, 3), "2/3"),
        (sp.Rational(3, 4), "3/4"),
        (sp.Rational(4, 5), "4/5"),
    ]
    label_queue: list[tuple[float, float, str, str]] = []
    for frac, lbl in anchors:
        cx, cy, r = ford_circle_params(frac)
        cxf, cyf, rf = float(cx), float(cy), float(r)
        ax_top.axvline(cxf, color=GOLD, linestyle="--", linewidth=0.75, alpha=0.45, zorder=1)
        ax_bot.axvline(cxf, color=GOLD, linestyle="--", linewidth=0.75, alpha=0.45, zorder=1)
        edge_col = ROSE if frac == sp.Rational(1, 2) else TEAL
        fill_col = ROSE_SOFT if frac == sp.Rational(1, 2) else TEAL_SOFT
        circ = patches.Circle(
            (cxf, cyf),
            rf,
            facecolor=fill_col,
            edgecolor=edge_col,
            linewidth=1.25,
            alpha=0.82,
            zorder=3,
        )
        ax_bot.add_patch(circ)
        y_lbl = cyf + rf + 0.025 if int(frac.q) <= 4 else cyf + rf + 0.06
        label_queue.append((cxf, min(y_lbl, 0.515), lbl, edge_col))
    for cxf, yl, lbl, edge_col in label_queue:
        ax_bot.text(
            cxf,
            yl,
            lbl,
            ha="center",
            va="bottom",
            fontsize=7.3,
            color=edge_col,
            fontweight="bold",
            bbox={"facecolor": PANEL_BG, "edgecolor": "none", "pad": 0.9, "alpha": 0.92},
            zorder=7,
        )

    ax_bot.set_xlim(-0.02, 1.02)
    ax_bot.set_ylim(-0.04, 0.58)
    ax_bot.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_bot.set_xticklabels(["0/1", "1/4", "1/2", "3/4", "1/1"])
    ax_bot.set_xlabel("Rational Magnetic Flux α = p/q  (aligned to Ford baseline [0, 1])")
    ax_bot.set_ylabel("Radius y = 1/(2q²)")
    ax_bot.set_title("Ford Circle Packing F₁₂ (Mutually Tangent iff |ps − qr| = 1)", fontsize=9.8)

    # Clean annotation box inside bottom corner of butterfly (away from main wings)
    ax_top.text(
        0.5,
        -3.82,
        "Exact Identity:  V(n) = 2 − 2cos(2πn/k) = 4sin²(πn/k) = One Ring Q(1, z_k(n))",
        ha="center",
        va="center",
        fontsize=8.0,
        color=GOLD,
        fontweight="bold",
        bbox={"facecolor": PANEL_BG, "edgecolor": GOLD, "lw": 0.8, "pad": 3.0},
        zorder=5,
    )

    _footer(
        fig,
        "geometor.primes.hofstadter · Hofstadter (1976) × Ford (1938) × Baconai (2026): "
        "every Farey mediant (p+r)/(q+s) opens a nested sub-butterfly",
    )
    fig.savefig(HOFSTADTER_DIR / "hofstadter_ford_plate.png")
    plt.close(fig)


def _draw_mapped_circle(
    ax: plt.Axes,
    cx: float,
    cy: float,
    r: float,
    *,
    edgecolor: str,
    facecolor: str = "none",
    lw: float = 1.0,
    alpha: float = 0.85,
    zorder: int = 2,
    samples: int = 96,
) -> None:
    """Map an upper-half-plane circle through ``poincare_disk_map`` and plot it."""
    ts = np.linspace(0.0, 2.0 * math.pi, samples)
    ws = [poincare_disk_map(complex(cx + r * math.cos(t), cy + r * math.sin(t))) for t in ts]
    xs = [w.real for w in ws]
    ys = [w.imag for w in ws]
    if facecolor != "none":
        ax.fill(xs, ys, facecolor=facecolor, edgecolor="none", alpha=alpha, zorder=zorder)
    ax.plot(xs, ys, color=edgecolor, lw=lw, alpha=alpha, zorder=zorder + 1)


def build_stern_brocot_poincare_plate() -> None:
    """Catalog P.15: Stern-Brocot mediant tree & conformal Poincare disk Farey mandala."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.8))
    fig.subplots_adjust(left=0.06, right=0.96, top=0.80, bottom=0.12, wspace=0.20)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.15 · Hyperbolic Rational Geometry",
        "Stern–Brocot Mediant Tree & Poincaré Disk Farey Mandala",
        "Ford circles are horocycles at cusps p/q of H²; "
        "every Farey tangent pair |ps − qr| = 1 becomes a hyperbolic geodesic in D",
    )

    # Left panel: Stern-Brocot tree depth 4 on [0, 1]
    depth = 4
    triples = stern_brocot_tree(depth)
    pos: dict[sp.Rational, tuple[float, float]] = {
        sp.Rational(0, 1): (0.0, float(depth)),
        sp.Rational(1, 1): (1.0, float(depth)),
    }
    for left, med, right, level in triples:
        pos[med] = (float(med), float(depth - level))
        lx, ly = pos[left]
        rx, ry = pos[right]
        mx, my = pos[med]
        ax1.plot([lx, mx], [ly, my], color=SKYLINE, lw=1.25, zorder=2)
        ax1.plot([rx, mx], [ry, my], color=SKYLINE, lw=1.25, zorder=2)

    for frac, (fx, fy) in pos.items():
        lvl = depth - int(round(fy))
        col = GOLD if lvl == 0 else (ROSE if lvl == 1 else (TEAL if lvl == 2 else EMERALD))
        ax1.plot(fx, fy, "o", color=col, markersize=7.5 if lvl <= 2 else 5.8, zorder=5)
        lbl = f"{int(frac.p)}/{int(frac.q)}"
        dy = 0.22 if lvl == 0 else -0.24
        va = "bottom" if lvl == 0 else "top"
        ax1.text(
            fx,
            fy + dy,
            lbl,
            ha="center",
            va=va,
            fontsize=7.3 if lvl <= 3 else 6.3,
            color=INK if lvl <= 2 else MUTED,
            fontweight="bold" if lvl <= 2 else "normal",
            bbox={"facecolor": PANEL_BG, "edgecolor": "none", "pad": 0.6, "alpha": 0.85},
            zorder=6,
        )
    ax1.set_xlim(-0.08, 1.08)
    ax1.set_ylim(-0.65, depth + 0.68)
    ax1.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax1.set_xticklabels(["0/1", "1/4", "1/2", "3/4", "1/1"])
    ax1.set_yticks(list(range(depth + 1)))
    ax1.set_yticklabels([f"L{depth - y}" for y in range(depth + 1)])
    ax1.set_xlabel("Rational coordinate p/q ∈ [0, 1]")
    ax1.set_ylabel("Mediant generation level")
    ax1.set_title("Stern–Brocot Mediant Tree (Exact Q²)", fontsize=10.2, pad=8)
    ax1.grid(axis="x", color=BORDER, linestyle=":", linewidth=0.55)

    # Right panel: Conformal Poincare Disk Farey Mandala
    rim = patches.Circle((0, 0), 1.0, facecolor=BG, edgecolor=GOLD, linewidth=1.8, zorder=1)
    ax2.add_patch(rim)

    # Draw horocycles (Ford circles C(p/q) for F_8 inside H^2 mapped into D)
    for frac in farey_sequence(8):
        cx, cy, r = ford_circle_params(frac)
        q_val = int(frac.q)
        if q_val == 1:
            fc, ec, lw = GOLD_SOFT, GOLD, 1.4
        elif q_val == 2:
            fc, ec, lw = ROSE_SOFT, ROSE, 1.45
        elif q_val <= 4:
            fc, ec, lw = TEAL_SOFT, TEAL, 1.1
        else:
            fc, ec, lw = "none", SKYLINE, 0.85
        _draw_mapped_circle(
            ax2, float(cx), float(cy), float(r), edgecolor=ec, facecolor=fc, lw=lw, alpha=0.88
        )

    # Map horizontal ceiling horocycle Im(z) = 1 (Ford circle of infinity)
    xs_inf = np.linspace(-6.0, 7.0, 200)
    ws_inf = [poincare_disk_map(complex(x, 1.0)) for x in xs_inf]
    ax2.fill(
        [w.real for w in ws_inf] + [0.0],
        [w.imag for w in ws_inf] + [1.0],
        facecolor=GOLD_SOFT,
        edgecolor="none",
        alpha=0.55,
        zorder=2,
    )
    ax2.plot([w.real for w in ws_inf], [w.imag for w in ws_inf], color=GOLD, lw=1.25, zorder=3)

    # Draw Farey geodesics linking tangent pairs in F_6
    seq6 = farey_sequence(6)
    for i, f1 in enumerate(seq6):
        for f2 in seq6[i + 1 :]:
            if abs(int(f1.p) * int(f2.q) - int(f2.p) * int(f1.q)) == 1:
                x1, x2 = float(f1), float(f2)
                mid, rad = 0.5 * (x1 + x2), 0.5 * abs(x2 - x1)
                ts = np.linspace(0.0, math.pi, 40)
                ws = [
                    poincare_disk_map(complex(mid + rad * math.cos(t), rad * math.sin(t)))
                    for t in ts
                ]
                ax2.plot(
                    [w.real for w in ws],
                    [w.imag for w in ws],
                    color=EMERALD,
                    lw=0.85,
                    alpha=0.55,
                    zorder=4,
                )

    # Cusp labels around rim of D
    cusp_labels = [
        (0.0, "0/1"),
        (1 / 4, "1/4"),
        (1 / 3, "1/3"),
        (1 / 2, "1/2"),
        (2 / 3, "2/3"),
        (3 / 4, "3/4"),
        (1.0, "1/1"),
    ]
    for val, lbl in cusp_labels:
        w = poincare_disk_map(complex(val, 0.0))
        ax2.plot(w.real, w.imag, "o", color=INK, markersize=4.0, zorder=6)
        ax2.text(
            w.real * 1.15,
            w.imag * 1.15,
            lbl,
            ha="center",
            va="center",
            fontsize=7.6,
            color=GOLD if val in (0.0, 0.5, 1.0) else TEAL,
            fontweight="bold",
        )
    ax2.plot(0.0, 1.0, "o", color=GOLD, markersize=4.5, zorder=6)
    ax2.text(0.0, 1.14, "∞", ha="center", va="center", fontsize=9.0, color=GOLD, fontweight="bold")

    ax2.set_xlim(-1.28, 1.28)
    ax2.set_ylim(-1.28, 1.28)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_title("Poincaré Disk Farey Mandala (F₈ Horocycles)", fontsize=10.2, pad=8)

    _footer(
        fig,
        "geometor.primes.mertens · Exact Cayley transform maps Ford skyline "
        "into the symmetric hyperbolic disk D (every cusp connects to its Farey parents)",
    )
    fig.savefig(STERN_BROCOT_DIR / "stern_brocot_poincare_plate.png")
    plt.close(fig)


def build_mertens_ford_ring_plate() -> None:
    """Catalog P.16 / Incantation I: Ford circles wrapped onto the One Ring = Mertens M(Q)."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.4, 5.6), gridspec_kw={"width_ratios": [1.0, 1.32]}
    )
    fig.subplots_adjust(left=0.055, right=0.96, top=0.80, bottom=0.14, wspace=0.22)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.16 · Incantation I: The Balance of the Ring",
        "Mertens–Ford–One Ring Center of Mass (RH Equivalence)",
        "Wrapping every Ford circle p/q ∈ F_Q onto e^{2πi·p/q} sums exactly to "
        "M(Q) = Σ μ(k) = det(R_Q)",
    )

    # Left panel: F_12 wrapped onto the unit One Ring, showing mu(q) colors and sum vector M(12)
    q_show = 12
    ring = patches.Circle((0, 0), 1.0, fill=False, edgecolor=INK, linewidth=1.4, zorder=2)
    ax1.add_patch(ring)
    ax1.axhline(0, color=BORDER, lw=0.8, zorder=1)
    ax1.axvline(0, color=BORDER, lw=0.8, zorder=1)

    pts_pos: list[tuple[float, float]] = []
    pts_neg: list[tuple[float, float]] = []
    pts_zer: list[tuple[float, float]] = []
    for frac in farey_sequence(q_show):
        if frac == 0:
            continue
        th = 2.0 * math.pi * float(frac)
        px, py = math.cos(th), math.sin(th)
        mu = mobius_mu(int(frac.q))
        if mu > 0:
            pts_pos.append((px, py))
            col = EMERALD
        elif mu < 0:
            pts_neg.append((px, py))
            col = ROSE
        else:
            pts_zer.append((px, py))
            col = SKYLINE
        ax1.plot([0.0, px], [0.0, py], color=col, lw=0.6, alpha=0.35, zorder=1)

    if pts_pos:
        ax1.scatter(
            [p[0] for p in pts_pos],
            [p[1] for p in pts_pos],
            s=36,
            c=EMERALD,
            edgecolors=BG,
            lw=0.5,
            zorder=4,
            label="μ(q) = +1",
        )
    if pts_neg:
        ax1.scatter(
            [p[0] for p in pts_neg],
            [p[1] for p in pts_neg],
            s=36,
            c=ROSE,
            edgecolors=BG,
            lw=0.5,
            zorder=4,
            label="μ(q) = −1",
        )
    if pts_zer:
        ax1.scatter(
            [p[0] for p in pts_zer],
            [p[1] for p in pts_zer],
            s=28,
            c=SKYLINE,
            edgecolors=BG,
            lw=0.4,
            zorder=3,
            label="μ(q) = 0",
        )

    m12 = mertens_M(q_show)
    vec_x = m12 / 4.0  # scaled vector arrow (labeled exact M(12) = -2)
    ax1.annotate(
        "",
        xy=(vec_x, 0.0),
        xytext=(0.0, 0.0),
        arrowprops={"arrowstyle": "-|>", "color": GOLD, "lw": 2.6, "mutation_scale": 16},
        zorder=6,
    )
    ax1.text(
        vec_x * 0.5,
        0.16,
        f"Σ e^(2πir)\nM(12) = {m12}",
        ha="center",
        va="bottom",
        fontsize=7.8,
        color=GOLD,
        fontweight="bold",
        bbox={"facecolor": PANEL_BG, "edgecolor": GOLD, "lw": 0.8, "pad": 2.2},
        zorder=7,
    )
    ax1.plot(0, 0, "o", color=INK, markersize=4.5, zorder=5)
    ax1.set_xlim(-1.26, 1.26)
    ax1.set_ylim(-1.28, 1.26)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_title("F₁₂ Wrapped on One Ring (Vector Sum = M(12))", fontsize=10.0, pad=8)
    ax1.legend(
        loc="lower center",
        ncol=3,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.2,
    )

    # Right panel: M(Q) staircase vs RH envelope +-sqrt(Q) with exact Farey sum verification dots
    qs = list(range(1, 141))
    m_vals = [mertens_M(q) for q in qs]
    q_arr = np.array(qs, dtype=float)
    env = 0.55 * np.sqrt(q_arr)

    ax2.fill_between(qs, -env, env, color=GOLD_SOFT, alpha=0.55, label="RH scale ±0.55·√Q")
    ax2.plot(qs, env, color=GOLD, linestyle="--", lw=1.1, alpha=0.85)
    ax2.plot(qs, -env, color=GOLD, linestyle="--", lw=1.1, alpha=0.85)
    ax2.axhline(0, color=BORDER, lw=0.9)
    ax2.step(qs, m_vals, where="post", color=TEAL, lw=1.65, label="Mertens M(Q) = Σ μ(k)")

    # Overlay Farey exponential sum verification markers every 10th Q
    sample_qs = [1, 5, 10, 20, 30, 40, 50, 60]
    sample_re = [farey_exponential_sum(q).real for q in sample_qs]
    ax2.scatter(
        sample_qs,
        sample_re,
        s=38,
        c=EMERALD,
        edgecolors=BG,
        lw=0.6,
        zorder=5,
        label="Re Σ_{F_Q*} e^{2πir} (exact match)",
    )

    ax2.set_xlim(0, 142)
    ax2.set_ylim(-8.5, 8.5)
    ax2.set_xlabel("Farey / Ford order Q")
    ax2.set_ylabel("M(Q) = Vector Sum on S¹")
    ax2.set_title("Mertens Function M(Q) Inside the √Q RH Envelope", fontsize=10.0, pad=8)
    ax2.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax2.legend(
        loc="upper left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.3
    )

    _footer(
        fig,
        "Littlewood / Franel–Landau: M(Q) = O(Q^{1/2+ε}) ⇔ Riemann Hypothesis · "
        "exact agreement verified with det(R_n) = M(n)",
    )
    fig.savefig(MERTENS_DIR / "mertens_ford_ring_plate.png")
    plt.close(fig)


def build_polar_prime_galaxy_plate() -> None:
    """Catalog P.17: 3-scale Polar Prime Galaxy revealing 44/7 and 710/113 arm families."""
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 5.2))
    fig.subplots_adjust(left=0.04, right=0.97, top=0.77, bottom=0.12, wspace=0.12)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.17 · Polar Prime Galaxies (p, p)",
        "Polar Prime Galaxy: Continued-Fraction Arms of 2π",
        "Plotting (p cos p, p sin p) exposes 20 prime arms from 44/7 "
        "and 280 crystalline rays from Zu Chongzhi’s 710/113",
    )

    configs = [
        (800, 11.5, 0.92, "p ≤ 800  (Emergent 6- & 20-arm swirls)"),
        (12000, 2.5, 0.78, "p ≤ 12,000  (44/7: 20 prime vs. 24 ghost)"),
        (95000, 0.42, 0.62, "p ≤ 95,000  (710/113: 280 prime vs. 430 ghost)"),
    ]
    all_primes = np.array(list(sp.primerange(2, 95001)), dtype=np.int64)
    all_p = all_primes.astype(float)
    all_x = all_p * np.cos(all_p)
    all_y = all_p * np.sin(all_p)
    palette = [TEAL, EMERALD, GOLD, BLUE]
    cols_44 = np.array([palette[int(p) % 4] for p in all_primes])

    for idx, (ax, (lim, sz, alph, title)) in enumerate(zip(axes, configs, strict=True)):
        mask = all_primes <= lim
        xs, ys = all_x[mask], all_y[mask]
        ax.set_facecolor("#090d12")
        if idx == 0:
            ax.scatter(xs, ys, s=sz, c=TEAL, alpha=alph, edgecolors="none", zorder=2)
            # Highlight p = 113 in gold
            hx, hy = polar_prime_coords(113)
            ax.scatter([hx], [hy], s=68, c=GOLD, edgecolors=BG, lw=0.9, zorder=5)
            ax.annotate(
                "p = 113",
                xy=(hx, hy),
                xytext=(hx + 95, hy + 130),
                fontsize=7.6,
                color=GOLD,
                fontweight="bold",
                arrowprops={"arrowstyle": "->", "color": GOLD, "lw": 0.9},
                bbox={"facecolor": PANEL_BG, "edgecolor": GOLD, "lw": 0.7, "pad": 1.6},
                zorder=6,
            )
        elif idx == 1:
            ax.scatter(
                xs, ys, s=sz, c=cols_44[mask], alpha=alph, edgecolors="none", rasterized=True
            )
        else:
            ax.scatter(xs, ys, s=sz, c=GOLD, alpha=alph, edgecolors="none", rasterized=True)

        rad = lim * 1.07
        ax.set_xlim(-rad, rad)
        ax.set_ylim(-rad, rad)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor(BORDER)
            spine.set_linewidth(0.9)
        ax.set_title(title, fontsize=9.2, color=INK, pad=8)

    _footer(
        fig,
        "Dirichlet (1837) × Sanderson (2019) · 2π ≈ 44/7 (20 coprime arms) "
        "≈ 710/113 (280 coprime arms) · geometor.primes.spirals",
    )
    fig.savefig(POLAR_GALAXY_DIR / "polar_prime_galaxy_plate.png")
    plt.close(fig)


def build_vogel_golden_spiral_plate() -> None:
    """Catalog P.18: Vogel golden-angle sunflower & Fibonacci parastichy survival chart."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.2, 5.6), gridspec_kw={"width_ratios": [1.08, 1.0]}
    )
    fig.subplots_adjust(left=0.05, right=0.96, top=0.79, bottom=0.14, wspace=0.22)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.18 · Phyllotaxis & Golden Ratio Convergents",
        "Vogel Golden-Angle Sunflower & Fibonacci Parastichy Survival",
        "Golden angle θ₀ = 2π(2 − φ) ≈ 137.508° packs integers evenly; "
        "primes survive on φ(F_k) of the F_k Fibonacci spiral arms",
    )

    # Left panel: Vogel sunflower n <= 4000
    max_n = 4000
    ns = np.arange(1, max_n + 1, dtype=np.int64)
    rs = np.sqrt(ns.astype(float))
    thetas = ns.astype(float) * GOLDEN_ANGLE
    xs = rs * np.cos(thetas)
    ys = rs * np.sin(thetas)
    is_p = np.array([bool(sp.isprime(int(v))) for v in ns], dtype=bool)

    ax1.set_facecolor("#090d12")
    ax1.scatter(
        xs[~is_p],
        ys[~is_p],
        s=2.4,
        c=SKYLINE,
        alpha=0.28,
        edgecolors="none",
        rasterized=True,
        label="Composites (seed dust)",
    )
    ax1.scatter(
        xs[is_p],
        ys[is_p],
        s=9.5,
        c=GOLD,
        alpha=0.92,
        edgecolors="none",
        rasterized=True,
        label=f"Primes (π({max_n:,}) = {int(is_p.sum())})",
    )
    # Highlight 113 and 89 Fibonacci beacon with non-overlapping leader arrows
    for val, col, offset in ((89, EMERALD, (16.0, 16.0)), (113, TEAL, (-22.0, -18.0))):
        vx, vy = xs[val - 1], ys[val - 1]
        ax1.scatter([vx], [vy], s=55, c=col, edgecolors=BG, lw=0.8, zorder=5)
        ax1.annotate(
            f"p = {val}",
            xy=(vx, vy),
            xytext=(vx + offset[0], vy + offset[1]),
            fontsize=7.3,
            color=col,
            fontweight="bold",
            arrowprops={"arrowstyle": "->", "color": col, "lw": 0.9},
            bbox={"facecolor": PANEL_BG, "edgecolor": col, "lw": 0.7, "pad": 1.4},
            zorder=6,
        )

    lim = math.sqrt(max_n) * 1.07
    ax1.set_xlim(-lim, lim)
    ax1.set_ylim(-lim, lim)
    ax1.set_aspect("equal")
    ax1.set_xticks([])
    ax1.set_yticks([])
    for spine in ax1.spines.values():
        spine.set_edgecolor(BORDER)
    ax1.set_title(f"Vogel Sunflower (n ≤ {max_n:,}, θ₀ ≈ 137.508°)", fontsize=9.8, pad=8)
    ax1.legend(
        loc="lower center",
        ncol=2,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.3,
    )

    # Right panel: Fibonacci parastichy arm survival phi(F_k)/F_k
    rows = fibonacci_parastichy_survival(11)  # F_3=2 .. F_13=233
    labels = [f"F{r['index']}={r['fibonacci']}" for r in rows]
    ratios = [100.0 * float(r["survival_ratio"]) for r in rows]
    colors = [EMERALD if bool(r["is_prime"]) else ROSE for r in rows]
    x_pos = np.arange(len(rows))
    bars = ax2.bar(x_pos, ratios, color=colors, width=0.68, alpha=0.88, edgecolor=BG, lw=0.6)
    for bar, r in zip(bars, rows, strict=True):
        h = bar.get_height()
        ax2.text(
            bar.get_x() + bar.get_width() / 2.0,
            h + 1.8,
            f"{r['prime_arms']}/{r['fibonacci']}",
            ha="center",
            va="bottom",
            fontsize=6.4,
            color=INK,
            rotation=45,
        )
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(labels, rotation=40, ha="right", fontsize=7.6)
    ax2.set_ylim(0, 132)
    ax2.set_ylabel("Prime-Bearing Arms φ(F_k) / F_k (%)")
    ax2.set_title("Fibonacci Parastichy Arm Survival (F₃ – F₁₃)", fontsize=9.8, pad=8)
    ax2.grid(axis="y", color=BORDER, linestyle=":", lw=0.55)
    p_patch = patches.Patch(color=EMERALD, label="Prime F_k (almost all arms alive)")
    c_patch = patches.Patch(color=ROSE, label="Composite F_k (dark ghost corridors)")
    ax2.legend(
        handles=[p_patch, c_patch],
        loc="upper left",
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.3,
    )

    _footer(
        fig,
        "Vogel (1979) × Dirichlet (1837) · Fib(11)=89 retains 88/89 (98.9%) prime arms; "
        "Fib(12)=144 drops to 48/144 (33.3%)",
    )
    fig.savefig(VOGEL_DIR / "vogel_golden_spiral_plate.png")
    plt.close(fig)


def build_ulam_spiral_svg() -> None:
    """Export exact zero-float Explorer SVG of the 7x7 Ulam square spiral (1..49)."""
    model = build_ulam_spiral_model(49)
    write_model_svg(model, ULAM_DIR / "ulam_spiral_49.svg", theme="dark")


def build_modular_cardioids_plate() -> None:
    """Catalog P.19: Modular multiplication cardioids/nephroids & composite fracture."""
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 5.2))
    fig.subplots_adjust(left=0.04, right=0.97, top=0.77, bottom=0.12, wspace=0.12)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.19 · Modular Multiplication Envelopes",
        "Modular Cardioids & Caustics: k ↦ m·k (mod N)",
        "On prime N = 113, every multiplier m traces a crisp (m−1)-cusp caustic; "
        "on composite N = 114, divisors collapse chords into fractured collisions",
    )

    configs = [
        (113, 2, EMERALD, "N = 113, m = 2  (Cardioid · Prime Bijection)"),
        (113, 3, GOLD, "N = 113, m = 3  (Nephroid · Prime Bijection)"),
        (114, 3, ROSE, "N = 114, m = 3  (Composite 3×38 Fracture)"),
    ]
    for ax, (n_mod, mult, accent, title) in zip(axes, configs, strict=True):
        ax.set_facecolor("#090d12")
        chords = modular_multiplication_chords(n_mod, mult)
        theta_ring = np.linspace(0.0, 2.0 * math.pi, 256)
        ax.plot(np.cos(theta_ring), np.sin(theta_ring), color=accent, lw=1.35, alpha=0.85, zorder=3)
        for k, tgt in chords:
            a1 = (2.0 * math.pi * k) / n_mod - math.pi
            a2 = (2.0 * math.pi * tgt) / n_mod - math.pi
            col = ROSE if (n_mod == 114 and math.gcd(k, 3) > 1) else accent
            ax.plot(
                [math.cos(a1), math.cos(a2)],
                [math.sin(a1), math.sin(a2)],
                color=col,
                lw=0.62,
                alpha=0.38 if n_mod == 113 else 0.44,
                zorder=2,
            )
        ax.set_xlim(-1.14, 1.14)
        ax.set_ylim(-1.14, 1.14)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor(BORDER)
            spine.set_linewidth(0.9)
        ax.set_title(title, fontsize=9.0, color=INK, pad=8)

    _footer(
        fig,
        "geometor.primes.modular · One Ring S¹ chords: primitive root g=3 (mod 113) "
        "visits all 112 nonzero residues in a single unbroken orbit",
    )
    fig.savefig(CARDIOIDS_DIR / "modular_cardioids_plate.png")
    plt.close(fig)


def build_primorial_wheel_plate() -> None:
    """Catalog P.20: Concentric Primorial Wheels (6, 30, 210) & Mertens survival curve."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.2, 5.6), gridspec_kw={"width_ratios": [1.06, 1.0]}
    )
    fig.subplots_adjust(left=0.05, right=0.96, top=0.79, bottom=0.14, wspace=0.22)
    _header(
        fig,
        "GEOMETOR Primes · Catalog P.20 · Concentric Primorial Wheel Sieves",
        "Primorial Wheels (6 · 30 · 210) & Mertens’s Third Theorem",
        "Only φ(P_k#) coprime spokes can carry primes > p_k; "
        "survival decays steadily as e^{−γ} / ln(p_k)",
    )

    ax1.set_facecolor("#090d12")
    rings = [(6, 0.25, 0.44), (30, 0.50, 0.69), (210, 0.75, 0.96)]
    th_circle = np.linspace(0.0, 2.0 * math.pi, 240)
    for mod, r0, r1 in rings:
        ax1.plot(r0 * np.cos(th_circle), r0 * np.sin(th_circle), color=BORDER, lw=0.9)
        ax1.plot(r1 * np.cos(th_circle), r1 * np.sin(th_circle), color=BORDER, lw=0.9)
        for m in range(mod):
            ang = (2.0 * math.pi * m) / mod - math.pi / 2.0
            cop = math.gcd(m, mod) == 1
            col = EMERALD if cop else ROSE
            lw = (1.5 if mod <= 30 else 0.9) if cop else (0.55 if mod <= 30 else 0.25)
            alph = 0.92 if cop else 0.22
            ax1.plot(
                [r0 * math.cos(ang), r1 * math.cos(ang)],
                [r0 * math.sin(ang), r1 * math.sin(ang)],
                color=col,
                lw=lw,
                alpha=alph,
                zorder=3 if cop else 2,
            )
    ax1.text(
        0, 0, "6 · 30 · 210", ha="center", va="center", color=GOLD, fontsize=9.0, fontweight="bold"
    )
    ax1.set_xlim(-1.08, 1.08)
    ax1.set_ylim(-1.08, 1.08)
    ax1.set_aspect("equal")
    ax1.set_xticks([])
    ax1.set_yticks([])
    for spine in ax1.spines.values():
        spine.set_edgecolor(BORDER)
    ax1.set_title("Concentric Wheels: P₂#=6 (2) · P₃#=30 (8) · P₄#=210 (48)", fontsize=9.4, pad=8)

    # Right panel: survival ratio phi(P_k#)/P_k# vs Mertens estimate e^-gamma / ln(p_k)
    ks = list(range(1, 13))
    stats = [primorial_wheel_spokes(k) for k in ks]
    labels = [f"p{k}={s['p_k']}" for k, s in zip(ks, stats, strict=True)]
    ratios = [100.0 * float(s["survival_ratio"]) for s in stats]
    mertens_est = [100.0 * float(s["mertens_estimate"]) for s in stats]
    x_pos = np.arange(len(ks))
    ax2.bar(x_pos, ratios, color=EMERALD, width=0.62, alpha=0.84, label="Exact φ(P_k#) / P_k# (%)")
    ax2.plot(
        x_pos[1:],
        mertens_est[1:],
        color=GOLD,
        marker="o",
        lw=1.8,
        markersize=5,
        label="Mertens e^{−γ} / ln(p_k)",
    )
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(labels, rotation=40, ha="right", fontsize=7.5)
    ax2.set_ylim(0, 62)
    ax2.set_ylabel("Coprime Spoke Survival (%)")
    ax2.set_title("Sieve Spoke Decay vs. Mertens’s Third Theorem", fontsize=9.4, pad=8)
    ax2.grid(axis="y", color=BORDER, linestyle=":", lw=0.55)
    ax2.legend(
        loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.5
    )

    _footer(
        fig,
        "Mertens (1874) · P₂#=6 (33.3%) → P₃#=30 (26.7%) → P₄#=210 (22.9%) → P₅#=2310 (20.8%) · "
        "geometor.primes.modular",
    )
    fig.savefig(WHEEL_DIR / "primorial_wheel_plate.png")
    plt.close(fig)


def build_primorial_wheel_svg() -> None:
    """Export exact zero-float Explorer SVG of the P_2# = 6 Primorial Wheel."""
    model = build_primorial_wheel_model(2)
    write_model_svg(model, WHEEL_DIR / "primorial_wheel_6.svg", theme="dark")


def build_apollonian_ford_plate() -> None:
    """Generate dark observatory plate for P.21: Apollonian Gasket & 3D Ford Spheres."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 6.4), dpi=200)
    fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.055, right=0.975, top=0.80, bottom=0.14, wspace=0.18)
    _header(
        fig,
        "Catalog P.21 · Family 01 · Apollonian & 3D Ford",
        "Apollonian Strip Gasket & 3D Gaussian Ford Spheres",
        "Exact integer Descartes reflections filling [0, 1] × [0, 1] & Z[i] Ford spheres",
    )

    # Left: Apollonian–Ford Strip Gasket
    ax1.set_facecolor("#090d12")
    ax1.axhline(0.0, color=GOLD, lw=1.4)
    ax1.axhline(1.0, color=GOLD, lw=1.1, ls="--", alpha=0.8)
    strip = apollonian_gasket_strip(max_depth=6, max_bend=220)
    for c in strip:
        cx, cy, r = float(c["cx"]), float(c["cy"]), float(c["radius"])
        b = int(c["bend"])
        is_f = bool(c["is_ford"])
        col = GOLD if b == 2 else (EMERALD if is_f else TEAL)
        lw = 1.6 if b <= 8 else (1.1 if b <= 32 else 0.7)
        alpha = 0.92 if is_f else 0.76
        ax1.add_patch(patches.Circle((cx, cy), r, fill=False, edgecolor=col, lw=lw, alpha=alpha))
        if b <= 38:
            ax1.text(
                cx,
                cy,
                str(b),
                ha="center",
                va="center",
                color=col,
                fontsize=7.2 if b <= 18 else 5.8,
                fontweight="bold",
            )
    ax1.set_xlim(-0.04, 1.04)
    ax1.set_ylim(-0.04, 1.04)
    ax1.set_aspect("equal")
    ax1.set_xlabel("Rational baseline  x = p / q")
    ax1.set_ylabel("Strip height  y")
    ax1.set_title("Apollonian–Ford Strip Gasket (Descartes bends b ≤ 220)", fontsize=9.4, pad=8)
    ax1.grid(color=BORDER, lw=0.45, ls=":", alpha=0.5)

    # Right: Top-down 3D Gaussian Ford Spheres over [0,1] + [0,1]i
    ax2.set_facecolor("#090d12")
    spheres = gaussian_ford_spheres(max_norm=10)
    for s in spheres:
        cx, cy, r = float(s["cx"]), float(s["cy"]), float(s["radius"])
        nm = int(s["norm"])
        if nm == 1:
            col, lw, alph = GOLD, 1.8, 0.95
        elif nm == 2:
            col, lw, alph = EMERALD, 1.4, 0.90
        elif nm <= 5:
            col, lw, alph = TEAL, 1.05, 0.80
        else:
            col, lw, alph = ROSE, 0.75, 0.62
        ax2.add_patch(patches.Circle((cx, cy), r, fill=False, edgecolor=col, lw=lw, alpha=alph))
        ax2.add_patch(patches.Circle((cx, cy), r, facecolor=col, edgecolor="none", alpha=0.06))
        if nm <= 2:
            ax2.text(
                cx,
                cy,
                f"N={nm}",
                ha="center",
                va="center",
                color=col,
                fontsize=6.5,
                fontweight="bold",
            )
    ax2.set_xlim(-0.08, 1.08)
    ax2.set_ylim(-0.08, 1.08)
    ax2.set_aspect("equal")
    ax2.set_xlabel("Re(α / β)  in  Z[i]")
    ax2.set_ylabel("Im(α / β)  in  Z[i]")
    ax2.set_title(
        f"3D Gaussian Ford Spheres — Plan View (|β|² ≤ 10, {len(spheres)} spheres)",
        fontsize=9.4,
        pad=8,
    )
    ax2.grid(color=BORDER, lw=0.45, ls=":", alpha=0.5)

    _footer(
        fig,
        "Descartes (1643) · Ford (1938) · Gold: b=2 / N=1 · Emerald: Ford C(p/q) · "
        "Teal: interior Apollonian · geometor.primes.apollonian",
    )
    fig.savefig(APOLLONIAN_DIR / "apollonian_ford_plate.png")
    plt.close(fig)


def build_apollonian_ford_svg() -> None:
    """Export exact zero-float Explorer SVG of the Apollonian–Ford strip gasket."""
    model = build_apollonian_ford_model(36)
    write_model_svg(model, APOLLONIAN_DIR / "apollonian_ford_gasket.svg", theme="dark")


def build_goldbach_comet_plate() -> None:
    """Generate dark observatory plate for P.22: Goldbach Comet & Twin One-Ring Mirror."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 6.2), dpi=200)
    fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.06, right=0.975, top=0.80, bottom=0.14, wspace=0.20)
    _header(
        fig,
        "Catalog P.22 · Family 01 · Goldbach Mirror",
        "Goldbach Comet & Twin One-Ring Mirror",
        "Counter-propagating pools (t, 2n − t) turn Goldbach pairs into double-silence chords",
    )

    # Left: Goldbach Comet for 4 <= 2n <= 4000
    comet = goldbach_comet_series(4000)
    ns_0 = [n for n, _ in comet if n % 6 == 0]
    gs_0 = [g for n, g in comet if n % 6 == 0]
    ns_2 = [n for n, _ in comet if n % 6 == 2]
    gs_2 = [g for n, g in comet if n % 6 == 2]
    ns_4 = [n for n, _ in comet if n % 6 == 4]
    gs_4 = [g for n, g in comet if n % 6 == 4]
    ax1.set_facecolor("#090d12")
    ax1.scatter(ns_0, gs_0, s=5.0, color=GOLD, alpha=0.78, label="2n ≡ 0 (mod 6)")
    ax1.scatter(ns_2, gs_2, s=4.0, color=TEAL, alpha=0.55, label="2n ≡ 2 (mod 6)")
    ax1.scatter(ns_4, gs_4, s=4.0, color=EMERALD, alpha=0.55, label="2n ≡ 4 (mod 6)")
    env_x = np.arange(100, 4001, 40)
    env_y = [2.0 * TWIN_PRIME_CONSTANT * float(x) / (math.log(float(x)) ** 2) * 0.5 for x in env_x]
    ax1.plot(env_x, env_y, color=ROSE, lw=1.8, ls="--", label="Hardy–Littlewood base")
    ax1.set_xlabel("Even integer  2n")
    ax1.set_ylabel("Goldbach pairs  g(2n)")
    ax1.set_title("Goldbach Comet (2n ≤ 4,000, unordered p ≤ q)", fontsize=9.4, pad=8)
    ax1.grid(color=BORDER, lw=0.45, ls=":", alpha=0.5)
    ax1.legend(
        loc="upper left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.5
    )

    # Right: Twin One-Ring Mirror for 2n = 100
    target = 100
    mirror = twin_ring_mirror_silence(target)
    pairs = goldbach_pairs(target)
    ax2.set_facecolor("#090d12")
    ts = [int(row["t"]) for row in mirror]
    for row in mirror:
        t_val = int(row["t"])
        if row["is_goldbach_pair"]:
            ax2.plot([t_val, t_val], [-0.95, 0.95], color=GOLD, lw=2.0, alpha=0.92, zorder=4)
            ax2.scatter([t_val, t_val], [0.95, -0.95], color=EMERALD, s=34, zorder=5)
            ax2.text(
                t_val,
                1.08,
                f"{t_val}+{100 - t_val}",
                ha="center",
                va="bottom",
                color=GOLD,
                fontsize=6.8,
                fontweight="bold",
                rotation=38,
            )
        else:
            if row["fwd_silent"]:
                ax2.scatter([t_val], [0.55], color=TEAL, s=16, alpha=0.75)
            if row["rev_silent"]:
                ax2.scatter([t_val], [-0.55], color=ROSE, s=16, alpha=0.75)
    ax2.axhline(0.0, color=BORDER, lw=1.0)
    ax2.axhline(0.55, color=TEAL, lw=0.6, ls=":", alpha=0.5)
    ax2.axhline(-0.55, color=ROSE, lw=0.6, ls=":", alpha=0.5)
    ax2.set_xlim(0, max(ts) + 3)
    ax2.set_ylim(-1.3, 1.55)
    ax2.set_yticks([-0.55, 0.0, 0.55])
    ax2.set_yticklabels(["2n−t\n(rev)", "chord", "t\n(fwd)"], fontsize=7.6)
    ax2.set_xlabel("Forward beat  t  (paired with  100 − t)")
    ax2.set_title(f"Twin One-Ring Mirror at 2n = 100  ({len(pairs)} double silences)", fontsize=9.4)
    ax2.grid(axis="x", color=BORDER, lw=0.4, ls=":", alpha=0.4)

    _footer(
        fig,
        "Goldbach (1742) · Hardy–Littlewood (1923) · "
        "100 = 3+97, 11+89, 17+83, 29+71, 41+59, 47+53 · geometor.primes.goldbach",
    )
    fig.savefig(GOLDBACH_DIR / "goldbach_comet_plate.png")
    plt.close(fig)


def build_gue_butterfly_plate() -> None:
    """Generate dark observatory plate for P.23: GUE Zeta Repulsion & Hofstadter Spacings."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 6.2), dpi=200)
    fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.06, right=0.975, top=0.80, bottom=0.14, wspace=0.20)
    _header(
        fig,
        "Catalog P.23 · Family 05 · Quantum Repulsion",
        "Montgomery–Odlyzko GUE & Hofstadter Butterfly Spacings",
        "Level repulsion links Riemann zeta zeros (γ₁..γ₁₀₀) to Hofstadter’s quantum spectrum",
    )

    # Left: Riemann zeta-zero spacing histogram vs GUE Wigner surmise vs Poisson
    spacings = unfolded_zeta_spacings(100)
    ax1.set_facecolor("#090d12")
    ax1.hist(
        spacings,
        bins=np.linspace(0.0, 2.8, 15),
        density=True,
        color=TEAL,
        alpha=0.45,
        edgecolor=TEAL,
        lw=1.1,
        label="ζ zeros (γ₁..γ₁₀₀)",
    )
    s_grid = np.linspace(0.0, 2.8, 220)
    ax1.plot(
        s_grid,
        [gue_wigner_surmise(float(s)) for s in s_grid],
        color=GOLD,
        lw=2.2,
        label="GUE Wigner surmise",
    )
    ax1.plot(
        s_grid,
        [poisson_spacing_density(float(s)) for s in s_grid],
        color=ROSE,
        lw=1.6,
        ls="--",
        label="Poisson e^{−s}",
    )
    ax1.set_xlabel("Unfolded spacing  s")
    ax1.set_ylabel("Probability density  P(s)")
    ax1.set_title("Zeta-Zero Level Repulsion: P(0) = 0", fontsize=9.4, pad=8)
    ax1.grid(color=BORDER, lw=0.45, ls=":", alpha=0.5)
    ax1.legend(loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.5)

    # Small inset for Montgomery pair correlation R_2(u)
    inset = ax1.inset_axes([0.55, 0.42, 0.41, 0.30])
    inset.set_facecolor("#070a0f")
    u_grid = np.linspace(0.0, 3.0, 180)
    inset.plot(
        u_grid, [montgomery_pair_correlation(float(u)) for u in u_grid], color=EMERALD, lw=1.6
    )
    inset.axhline(1.0, color=BORDER, lw=0.8, ls=":")
    inset.set_title("Montgomery R₂(u)", fontsize=7.2, color=EMERALD, pad=3)
    inset.tick_params(labelsize=6.2)
    for spn in inset.spines.values():
        spn.set_edgecolor(BORDER)

    # Right: Hofstadter band-center spacings at q = 37 (prime flux) overlaid with GUE
    h_spacings = hofstadter_level_spacings(1, 37) + hofstadter_level_spacings(5, 37)
    ax2.set_facecolor("#090d12")
    ax2.hist(
        h_spacings,
        bins=np.linspace(0.0, 2.8, 13),
        density=True,
        color=EMERALD,
        alpha=0.42,
        edgecolor=EMERALD,
        lw=1.1,
        label="Hofstadter q=37 (α=1/37, 5/37)",
    )
    ax2.plot(
        s_grid,
        [gue_wigner_surmise(float(s)) for s in s_grid],
        color=GOLD,
        lw=2.1,
        label="GUE reference",
    )
    ax2.plot(
        s_grid,
        [poisson_spacing_density(float(s)) for s in s_grid],
        color=ROSE,
        lw=1.4,
        ls="--",
        label="Poisson e^{−s}",
    )
    ax2.set_xlabel("Normalized band-center spacing  s")
    ax2.set_ylabel("Probability density  P(s)")
    ax2.set_title("Hofstadter Band-Center Spacings (q = 37, α = 1/37 & 5/37)", fontsize=9.4)
    ax2.text(
        0.52,
        0.64,
        "Edge-band clustering at low s\nvs. bulk GUE repulsion",
        transform=ax2.transAxes,
        fontsize=7.2,
        color=MUTED,
        ha="left",
        va="top",
        bbox={"boxstyle": "round,pad=0.35", "facecolor": PANEL_BG, "edgecolor": BORDER, "lw": 0.8},
    )
    ax2.grid(color=BORDER, lw=0.45, ls=":", alpha=0.5)
    ax2.legend(loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.5)

    _footer(
        fig,
        "Montgomery (1973) · Odlyzko (1987) · Hofstadter (1976) · "
        "R₂(u) = 1 − (sin πu / πu)² · geometor.primes.spectral",
    )
    fig.savefig(GUE_DIR / "gue_butterfly_plate.png")
    plt.close(fig)


def main() -> None:
    """Build all Crossroads SVGs and archival bridge plates."""
    build_svg()
    build_bridge_01_hyperbola_triad()
    build_bridge_02_sqrt_clock()
    build_bridge_03_farey_riemann_spectral()
    build_bridge_04_ford_rosetta()
    build_bridge_05_stone_water_hpim()
    build_hofstadter_ford_plate()
    build_stern_brocot_poincare_plate()
    build_mertens_ford_ring_plate()
    build_polar_prime_galaxy_plate()
    build_vogel_golden_spiral_plate()
    build_ulam_spiral_svg()
    build_modular_cardioids_plate()
    build_primorial_wheel_plate()
    build_primorial_wheel_svg()
    build_apollonian_ford_plate()
    build_apollonian_ford_svg()
    build_goldbach_comet_plate()
    build_gue_butterfly_plate()
    print("Generated Crossroads SVGs and all archival bridge plates.")


if __name__ == "__main__":
    main()
