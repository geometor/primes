"""Generate canonical Explorer SVGs and 10 archival parchment plates for the catalog.

Writes all catalog vector and raster plates directly beneath ``docsrc/catalog/``.
"""

from __future__ import annotations

import math
import os
import shutil
import sys
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib-primes-catalog")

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
from matplotlib.lines import Line2D  # noqa: E402

from geometor.primes.ford import (  # noqa: E402
    are_ford_tangent,
    build_ford_circles_model,
    farey_sequence,
    ford_circle_params,
)
from geometor.primes.jagged_surface import (  # noqa: E402
    atg_integer_ruler,
    build_atg_kz_model,
    jagged_depth,
    jagged_profile,
    jagged_roughness,
    odd_return_count,
    tilted_ruler_next,
)
from geometor.primes.sieves import build_parabola_sieve_model, eratosthenes_primes  # noqa: E402
from geometor.primes.spectral import (  # noqa: E402
    RIEMANN_ZEROS_30,
    chebyshev_psi_exact,
    chebyshev_psi_spectral,
)
from geometor.primes.spirals import (  # noqa: E402
    gaussian_moat_component,
    is_eisenstein_prime,
    is_gaussian_prime,
    klauber_coords,
    ulam_coords,
)

CATALOG_DIR = REPO_ROOT / "docsrc" / "catalog"
ONE_RING_DIR = REPO_ROOT / "docsrc" / "studies" / "one_ring"

# Official GEOMETOR Parchment Palette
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
        "savefig.dpi": 200,
    }
)


def _ensure_dir(path: Path) -> Path:
    """Create parent directories for ``path`` and return ``path``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def _add_plate_header(fig: plt.Figure, kicker: str, title: str, subtitle: str) -> None:
    """Draw a canonical GEOMETOR circumpunct header across the top of a figure."""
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
        0.916,
        title,
        ha="center",
        va="center",
        fontsize=15.0,
        color=INK,
        fontweight="bold",
    )
    fig.text(
        0.5,
        0.878,
        subtitle,
        ha="center",
        va="center",
        fontsize=9.2,
        color=MUTED,
        style="italic",
    )


def _add_plate_footer(fig: plt.Figure, note: str) -> None:
    """Draw a subtle archival footer line."""
    fig.text(
        0.5,
        0.025,
        note,
        ha="center",
        va="center",
        fontsize=7.6,
        color=MUTED,
    )


def copy_and_build_svgs() -> None:
    """Copy existing One Ring SVGs and render canonical Explorer SVGs."""
    src_pool = ONE_RING_DIR / "model_pool_beat13.svg"
    dst_pool = _ensure_dir(
        CATALOG_DIR / "01-wave-and-circle-sieves" / "01-one-ring-pool" / "model_pool_beat13.svg"
    )
    shutil.copy2(src_pool, dst_pool)

    src_phase = ONE_RING_DIR / "model_phase_beat13.svg"
    dst_phase = _ensure_dir(
        CATALOG_DIR / "01-wave-and-circle-sieves" / "02-one-ring-phase" / "model_phase_beat13.svg"
    )
    shutil.copy2(src_phase, dst_phase)

    ford_model = build_ford_circles_model(6)
    ford_svg = _ensure_dir(
        CATALOG_DIR / "01-wave-and-circle-sieves" / "03-ford-circles" / "ford_circles_q6.svg"
    )
    write_model_svg(
        ford_model,
        ford_svg,
        theme="parchment",
        include_style=True,
        embed_model_json=True,
        smart_labels=True,
    )

    parabola_model = build_parabola_sieve_model(12)
    parabola_svg = _ensure_dir(
        CATALOG_DIR
        / "02-parabolic-and-classical-sieves"
        / "02-parabola-sieve"
        / "parabola_sieve_12.svg"
    )
    write_model_svg(
        parabola_model,
        parabola_svg,
        theme="parchment",
        include_style=True,
        embed_model_json=True,
        smart_labels=True,
    )

    atg_model = build_atg_kz_model(113)
    atg_svg = _ensure_dir(
        CATALOG_DIR
        / "04-square-root-gap-bounds"
        / "03-atg-jagged-surface"
        / "atg_kz_projection_113.svg"
    )
    write_model_svg(
        atg_model,
        atg_svg,
        theme="parchment",
        include_style=True,
        embed_model_json=True,
        smart_labels=True,
    )


def build_ford_plate() -> None:
    """Plate P.3: Ford Circles on [0, 1] for Farey order q <= 8."""
    seq = farey_sequence(8)
    fig, ax = plt.subplots(figsize=(10.5, 6.5))
    fig.subplots_adjust(left=0.06, right=0.94, top=0.83, bottom=0.19)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.3",
        "Ford Circles & Farey Sequence F₈ on [0, 1]",
        "Circles C(p/q) centered at (p/q, 1/(2q²)) with radius 1/(2q²); tangent iff |ps − qr| = 1",
    )

    ax.axhline(0, color=INK, linewidth=1.3, zorder=2)
    for frac in seq:
        cx_r, cy_r, rad_r = ford_circle_params(frac)
        cx, cy, rad = float(cx_r), float(cy_r), float(rad_r)
        q = int(frac.q)
        if q == 1:
            ec, fc, lw = INK, GOLD_SOFT, 1.5
        elif sp.isprime(q):
            ec, fc, lw = TEAL, TEAL_SOFT, 1.25
        else:
            ec, fc, lw = GOLD, "#f8efd4", 0.95
        circ = patches.Circle((cx, cy), rad, facecolor=fc, edgecolor=ec, linewidth=lw, alpha=0.88)
        ax.add_patch(circ)
        ax.plot(cx, 0, "o", color=ec, markersize=3.5 if q <= 5 else 2.2, zorder=4)
        if q <= 4:
            label_y = cy if q >= 2 else 0.19
            ax.text(
                cx,
                label_y,
                f"{int(frac.p)}/{q}",
                ha="center",
                va="center",
                fontsize=10.5 if q <= 2 else 8.0,
                fontweight="bold",
                color=INK,
            )
        elif q == 5:
            ax.text(
                cx,
                cy,
                f"{int(frac.p)}/{q}",
                ha="center",
                va="center",
                fontsize=6.1,
                color=TEAL,
                fontweight="bold",
            )

    # Mark exact tangency points between adjacent Farey neighbors
    for f1, f2 in zip(seq, seq[1:]):
        if are_ford_tangent(f1, f2):
            c1x, c1y, r1 = ford_circle_params(f1)
            c2x, c2y, r2 = ford_circle_params(f2)
            tx = float((c1x * r2 + c2x * r1) / (r1 + r2))
            ty = float((c1y * r2 + c2y * r1) / (r1 + r2))
            ax.plot(tx, ty, "o", color=ROSE, markersize=2.8, zorder=5)

    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.05, 0.56)
    ax.set_aspect("equal")
    ax.set_xlabel("Rational coordinate x = p/q")
    ax.set_ylabel("Height y")
    ax.grid(color=BORDER, linestyle=":", linewidth=0.6, alpha=0.6)

    legend_items = [
        Line2D(
            [0],
            [0],
            color=INK,
            marker="o",
            markerfacecolor=GOLD_SOFT,
            lw=1.4,
            label="q = 1 (0/1, 1/1)",
        ),
        Line2D(
            [0],
            [0],
            color=TEAL,
            marker="o",
            markerfacecolor=TEAL_SOFT,
            lw=1.2,
            label="Prime denominator q",
        ),
        Line2D(
            [0],
            [0],
            color=GOLD,
            marker="o",
            markerfacecolor="#f8efd4",
            lw=1.0,
            label="Composite denominator q",
        ),
        Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor=ROSE,
            markersize=5,
            label="Exact tangency (|ps − qr| = 1)",
        ),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.15),
        ncol=4,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.8,
        columnspacing=1.1,
    )

    _add_plate_footer(
        fig,
        "geometor.primes.ford · |F₈| = 23 reduced fractions · "
        "Zero floating-point error in symbolic Model (F₆)",
    )
    out = _ensure_dir(
        CATALOG_DIR / "01-wave-and-circle-sieves" / "03-ford-circles" / "ford_circles_plate.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_eratosthenes_plate() -> None:
    """Plate P.4: Sieve of Eratosthenes 10x10 grid for 1..100."""
    fig, ax = plt.subplots(figsize=(8.6, 8.8))
    fig.subplots_adjust(left=0.07, right=0.93, top=0.83, bottom=0.09)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.4",
        "Sieve of Eratosthenes (1 – 100)",
        "Color-coded by least prime factor p ≤ √100 = 10; 25 primes remain uncrossed",
    )

    spf_colors = {
        2: ("#dcebf5", TEAL),
        3: ("#f2e4bd", GOLD),
        5: ("#f4dce2", ROSE),
        7: ("#e4dff2", "#5b21b6"),
    }
    primes = set(eratosthenes_primes(100))

    for n in range(1, 101):
        row = (n - 1) // 10
        col = (n - 1) % 10
        x = col
        y = 9 - row
        if n == 1:
            fc, ec, tc, weight = "#ece7dc", BORDER, MUTED, "normal"
        elif n in primes:
            fc, ec, tc, weight = EMERALD_SOFT, EMERALD, EMERALD, "bold"
        else:
            spf = min(p for p in (2, 3, 5, 7) if n % p == 0)
            fc, ec = spf_colors[spf]
            tc, weight = MUTED, "normal"
        rect = patches.FancyBboxPatch(
            (x + 0.06, y + 0.06),
            0.88,
            0.88,
            boxstyle="round,pad=0.02,rounding_size=0.08",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.5 if n in primes else 0.75,
        )
        ax.add_patch(rect)
        ax.text(
            x + 0.5,
            y + 0.5,
            str(n),
            ha="center",
            va="center",
            fontsize=11.0 if n in primes else 9.5,
            color=tc,
            fontweight=weight,
        )

    ax.set_xlim(-0.1, 10.1)
    ax.set_ylim(-0.1, 10.1)
    ax.set_aspect("equal")
    ax.axis("off")

    legend_items = [
        patches.Patch(facecolor=EMERALD_SOFT, edgecolor=EMERALD, lw=1.4, label="Prime (25)"),
        patches.Patch(facecolor="#dcebf5", edgecolor=TEAL, label="Multiple of 2"),
        patches.Patch(facecolor="#f2e4bd", edgecolor=GOLD, label="SPF = 3"),
        patches.Patch(facecolor="#f4dce2", edgecolor=ROSE, label="SPF = 5"),
        patches.Patch(facecolor="#e4dff2", edgecolor="#5b21b6", label="SPF = 7"),
        patches.Patch(facecolor="#ece7dc", edgecolor=BORDER, label="Unit (1)"),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.005),
        ncol=6,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.6,
        columnspacing=0.9,
        handlelength=1.2,
    )
    _add_plate_footer(
        fig,
        "Nicomachus Introductio Arithmetica I.13 · geometor.primes.sieves.eratosthenes_primes(100)",
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "02-parabolic-and-classical-sieves"
        / "01-eratosthenes-sieve"
        / "eratosthenes_grid.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_parabola_plate() -> None:
    """Plate P.5: Matiyasevich-Stechkin parabola sieve x = y^2 up to x = 24."""
    limit = 24
    fig, ax = plt.subplots(figsize=(10.6, 6.4))
    fig.subplots_adjust(left=0.07, right=0.96, top=0.83, bottom=0.11)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.5",
        "Matiyasevich–Stechkin Parabola Sieve (x = y², x ≤ 24)",
        "Every chord joining (i², −i) to (j², j) for i, j ≥ 2 crosses the x-axis at composite i·j",
    )

    ys = np.linspace(-6.1, 6.1, 400)
    ax.plot(ys * ys, ys, color=TEAL, linewidth=1.8, zorder=2, label="Parabola x = y²")
    ax.axhline(0, color=INK, linewidth=1.1, zorder=2)

    composites: set[int] = set()
    for i in range(2, limit // 2 + 1):
        for j in range(2, limit // i + 1):
            prod = i * j
            if prod <= limit:
                x1, y1 = i * i, -i
                x2, y2 = j * j, j
                ax.plot([x1, x2], [y1, y2], color=ROSE, linewidth=0.65, alpha=0.38, zorder=1)
                composites.add(prod)

    # Mark composite and prime x-axis intercepts strictly in [2, limit]
    primes = set(eratosthenes_primes(limit))
    for n in range(2, limit + 1):
        if n in primes:
            ax.plot(
                n,
                0,
                "o",
                color=EMERALD,
                markersize=7.2,
                markeredgecolor=PANEL_BG,
                markeredgewidth=0.9,
                zorder=5,
            )
            dy = 0.42 if n % 4 != 3 else -0.46
            va = "bottom" if dy > 0 else "top"
            ax.text(
                n,
                dy,
                str(n),
                ha="center",
                va=va,
                fontsize=7.8,
                color=EMERALD,
                fontweight="bold",
                zorder=6,
                bbox={"facecolor": PANEL_BG, "edgecolor": "none", "pad": 0.7, "alpha": 0.88},
            )
        elif n in composites:
            ax.plot(n, 0, "x", color=ROSE, markersize=5.0, markeredgewidth=1.2, zorder=4)

    # Highlight lattice anchor points (k^2, ±k) for k=2..5
    for k in range(2, 6):
        ax.plot(k * k, -k, "o", color=GOLD, markersize=4.5, zorder=4)
        ax.plot(k * k, k, "o", color=GOLD, markersize=4.5, zorder=4)
        ax.text(
            k * k - 0.1,
            -k - 0.28,
            f"({k * k}, −{k})",
            fontsize=6.7,
            color=MUTED,
            va="top",
            ha="center",
        )
        ax.text(
            k * k - 0.1,
            k + 0.28,
            f"({k * k}, {k})",
            fontsize=6.7,
            color=MUTED,
            va="bottom",
            ha="center",
        )

    ax.set_xlim(-1.0, limit + 2.2)
    ax.set_ylim(-6.3, 6.3)
    ax.set_xlabel("Horizontal axis x (abscissa i·j)")
    ax.set_ylabel("Vertical axis y")
    ax.grid(color=BORDER, linestyle=":", linewidth=0.55, alpha=0.6)

    legend_items = [
        Line2D([0], [0], color=TEAL, lw=1.8, label="Parabola x = y²"),
        Line2D([0], [0], color=ROSE, lw=0.9, alpha=0.6, label="Chords (i², −i) — (j², j)"),
        Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor=EMERALD,
            markeredgecolor=PANEL_BG,
            markersize=7.5,
            label="Prime (untouched)",
        ),
        Line2D(
            [0], [0], marker="x", color=ROSE, lw=0, markersize=6, label="Composite intercept i·j"
        ),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper left",
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=8.0,
    )

    _add_plate_footer(
        fig, "Matiyasevich & Stechkin (1999) · Primes in [2, 24]: 2, 3, 5, 7, 11, 13, 17, 19, 23"
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "02-parabolic-and-classical-sieves"
        / "02-parabola-sieve"
        / "parabola_sieve_plate.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_klauber_plate() -> None:
    """Plate P.6: Klauber triangle rows 1..30."""
    rows = 30
    max_n = rows * rows
    fig, ax = plt.subplots(figsize=(10.2, 6.4))
    fig.subplots_adjust(left=0.07, right=0.95, top=0.83, bottom=0.11)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.6",
        "Klauber Prime Triangle (Rows 1 – 30, n ≤ 900)",
        "Row r contains (r − 1)² + 1 through r² centered on r² − r + 1; "
        "Euler's quadratic shines vertically",
    )

    xs_p, ys_p, xs_c, ys_c = [], [], [], []
    xs_e, ys_e = [], []
    euler_set = {k * k + k + 41 for k in range(0, 40)}

    for n in range(1, max_n + 1):
        col, row = klauber_coords(n)
        y = -row
        if n in euler_set and bool(sp.isprime(n)):
            xs_e.append(col)
            ys_e.append(y)
        elif bool(sp.isprime(n)):
            xs_p.append(col)
            ys_p.append(y)
        else:
            xs_c.append(col)
            ys_c.append(y)

    ax.scatter(xs_c, ys_c, s=16, c="#e5dfd1", marker="s", linewidths=0, zorder=1, label="Composite")
    ax.scatter(xs_p, ys_p, s=26, c=TEAL, marker="s", linewidths=0, zorder=2, label="Prime")
    ax.scatter(
        xs_e,
        ys_e,
        s=34,
        c=GOLD,
        marker="s",
        edgecolors=INK,
        linewidths=0.45,
        zorder=3,
        label="Euler n² + n + 41",
    )
    ax.axvline(0, color=ROSE, linestyle="--", linewidth=0.9, alpha=0.55, zorder=0)

    # Annotate top rows
    for n in range(1, 10):
        col, row = klauber_coords(n)
        ax.text(col, -row, str(n), ha="center", va="center", fontsize=6.0, color=INK, zorder=4)

    ax.annotate(
        "Central column:\nr² − r + 1",
        xy=(0, -5),
        xytext=(-19.5, -5.0),
        arrowprops={"arrowstyle": "->", "color": ROSE, "lw": 1.0},
        fontsize=8.0,
        color=ROSE,
        va="center",
        ha="center",
        bbox={"boxstyle": "round,pad=0.3", "facecolor": PANEL_BG, "edgecolor": ROSE, "lw": 0.8},
    )
    ax.set_xlim(-rows - 0.5, rows + 0.5)
    ax.set_ylim(-rows - 1.2, 0.4)
    ax.set_xlabel("Column offset from central axis (col = 0)")
    ax.set_ylabel("Row (−r)")
    ax.legend(loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=8.0)

    _add_plate_footer(
        fig,
        "Klauber (1932) · Precedes the Ulam square spiral by 31 years · "
        "geometor.primes.spirals.klauber_coords",
    )
    out = _ensure_dir(
        CATALOG_DIR / "03-spirals-and-quadratics" / "01-klauber-triangle" / "klauber_triangle.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_ulam_plate() -> None:
    """Plate P.7: Ulam square spiral 51x51 (1..2601)."""
    side = 51
    max_n = side * side
    grid = np.zeros((side, side), dtype=np.int8)
    half = side // 2
    euler_set = {k * k + k + 41 for k in range(0, 60)}

    for n in range(1, max_n + 1):
        x, y = ulam_coords(n)
        ix, iy = x + half, y + half
        if n in euler_set and bool(sp.isprime(n)):
            grid[iy, ix] = 2
        elif bool(sp.isprime(n)):
            grid[iy, ix] = 1

    fig, ax = plt.subplots(figsize=(8.6, 9.0))
    fig.subplots_adjust(left=0.07, right=0.93, top=0.83, bottom=0.14)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.7",
        "Ulam Square Prime Spiral (51 × 51, n ≤ 2,601)",
        "Counterclockwise lattice walk revealing quadratic diagonal ridges (4n² + bn + c)",
    )

    from matplotlib.colors import ListedColormap

    cmap = ListedColormap(["#f3eee2", TEAL, GOLD])
    ax.imshow(
        grid,
        origin="lower",
        extent=(-half - 0.5, half + 0.5, -half - 0.5, half + 0.5),
        cmap=cmap,
        interpolation="nearest",
    )
    ax.plot(0, 0, "o", color=ROSE, markersize=5.0, zorder=4)
    ax.text(1.0, -1.6, "1", fontsize=7.5, color=ROSE, fontweight="bold")
    ax.set_xlabel("x (lattice step)")
    ax.set_ylabel("y (lattice step)")

    legend_items = [
        patches.Patch(facecolor=TEAL, label=f"Prime ({int(np.sum(grid >= 1))})"),
        patches.Patch(facecolor=GOLD, edgecolor=INK, lw=0.5, label="Euler family (n² + n + 41)"),
        patches.Patch(facecolor="#f3eee2", edgecolor=BORDER, label="Composite / 1"),
        Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor=ROSE,
            markersize=5.5,
            label="Origin n = 1",
        ),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.095),
        ncol=4,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.6,
    )

    _add_plate_footer(
        fig, "Stein, Ulam & Wells (1964) · Los Alamos MANIAC · geometor.primes.spirals.ulam_coords"
    )
    out = _ensure_dir(
        CATALOG_DIR / "03-spirals-and-quadratics" / "02-ulam-spiral" / "ulam_spiral.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_sacks_plate() -> None:
    """Plate P.8: Sacks Archimedean spiral 1..1600 (40 turns)."""
    max_n = 1600
    fig, ax = plt.subplots(figsize=(8.6, 9.0))
    fig.subplots_adjust(left=0.07, right=0.93, top=0.83, bottom=0.14)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.8",
        "Sacks Archimedean Prime Spiral (n ≤ 1,600 · 40 Turns)",
        "r = √n, θ = 2π√n — perfect squares k² lie along the positive real ray",
    )

    t_vals = np.linspace(0, 40.0, 2200)
    ax.plot(
        t_vals * np.cos(2 * np.pi * t_vals),
        t_vals * np.sin(2 * np.pi * t_vals),
        color=BORDER,
        linewidth=0.55,
        zorder=1,
    )
    ax.plot([0, 41.5], [0, 0], color=ROSE, linestyle="--", linewidth=0.9, alpha=0.6, zorder=1)

    euler_set = {k * k + k + 41 for k in range(0, 45)}
    xp, yp, xe, ye = [], [], [], []
    for n in range(2, max_n + 1):
        if bool(sp.isprime(n)):
            r = math.sqrt(n)
            th = 2.0 * math.pi * r
            x, y = r * math.cos(th), r * math.sin(th)
            if n in euler_set:
                xe.append(x)
                ye.append(y)
            else:
                xp.append(x)
                yp.append(y)

    ax.scatter(xp, yp, s=16, c=TEAL, linewidths=0, alpha=0.92, zorder=3, label="Prime")
    ax.scatter(
        xe, ye, s=30, c=GOLD, edgecolors=INK, linewidths=0.45, zorder=4, label="Euler n² + n + 41"
    )
    for k in (5, 10, 20, 30, 40):
        ax.plot(k, 0, "o", color=ROSE, markersize=3.2, zorder=4)
        ax.text(k, -1.6, f"{k}²", ha="center", va="top", fontsize=6.8, color=ROSE)

    ax.set_xlim(-42.5, 42.5)
    ax.set_ylim(-42.5, 42.5)
    ax.set_aspect("equal")
    ax.set_xlabel("x = √n cos(2π√n)")
    ax.set_ylabel("y = √n sin(2π√n)")
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.095),
        ncol=2,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=8.0,
    )

    _add_plate_footer(
        fig,
        "Sacks (1994) · One revolution increments √n by exactly 1 · "
        "Andrica equivalence: √p_{n+1} − √p_n < 1",
    )
    out = _ensure_dir(
        CATALOG_DIR / "03-spirals-and-quadratics" / "03-sacks-spiral" / "sacks_spiral.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_andrica_plate() -> None:
    """Plate P.9: Two-panel Andrica difference A_n and Sacks revolution geometry."""
    primes = [int(sp.prime(i)) for i in range(1, 502)]
    ns = np.arange(1, 501)
    diffs = np.array([math.sqrt(primes[i + 1]) - math.sqrt(primes[i]) for i in range(500)])

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.4, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]}
    )
    fig.subplots_adjust(left=0.07, right=0.96, top=0.80, bottom=0.14, wspace=0.22)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.9",
        "Andrica’s Conjecture & Sacks One-Revolution Geometry",
        "A_n = √p_{n+1} − √p_n < 1 ⇔ consecutive primes never skip a full turn on r = √n, θ = 2π√n",
    )

    ax1.axhline(1.0, color=ROSE, linestyle="--", linewidth=1.3, label="Conjecture ceiling A_n = 1")
    ax1.axhline(
        0.5, color=GOLD, linestyle=":", linewidth=1.1, label="Strong Andrica A_n = 1/2 (Visser)"
    )
    ax1.plot(ns, diffs, color=TEAL, linewidth=0.75, alpha=0.82)
    ax1.scatter([4], [diffs[3]], color=ROSE, s=48, zorder=5)
    ax1.annotate(
        f"Global max n = 4\n√11 − √7 ≈ {diffs[3]:.5f}",
        xy=(4, diffs[3]),
        xytext=(58, 0.78),
        arrowprops={"arrowstyle": "->", "color": ROSE, "lw": 1.0},
        fontsize=8.2,
        color=ROSE,
        fontweight="bold",
        bbox={"boxstyle": "round,pad=0.3", "facecolor": PANEL_BG, "edgecolor": ROSE, "lw": 0.8},
    )
    ax1.set_xlim(-5, 505)
    ax1.set_ylim(0, 1.09)
    ax1.set_xlabel("Prime index n (p₁ = 2 … p₅₀₀ = 3,571)")
    ax1.set_ylabel("A_n = √p_{n+1} − √p_n")
    ax1.set_title("Andrica Difference Sequence (n = 1..500)", fontsize=10.5, pad=8)
    ax1.grid(color=BORDER, linestyle=":", linewidth=0.6)
    ax1.legend(loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.6)

    # Right panel: Sacks arc connecting p_4 = 7 to p_5 = 11
    t_arc = np.linspace(math.sqrt(7), math.sqrt(11), 200)
    t_bg = np.linspace(1.0, 4.3, 450)
    ax2.plot(
        t_bg * np.cos(2 * np.pi * t_bg),
        t_bg * np.sin(2 * np.pi * t_bg),
        color=BORDER,
        linewidth=0.85,
        zorder=1,
    )
    ax2.plot(
        t_arc * np.cos(2 * np.pi * t_arc),
        t_arc * np.sin(2 * np.pi * t_arc),
        color=ROSE,
        linewidth=2.6,
        zorder=3,
        label="Gap 7 → 11 (0.671 turns)",
    )
    for p in (2, 3, 5, 7, 11, 13, 17):
        r = math.sqrt(p)
        th = 2 * math.pi * r
        xp, yp = r * math.cos(th), r * math.sin(th)
        col = ROSE if p in (7, 11) else TEAL
        ax2.plot(
            xp,
            yp,
            "o",
            color=col,
            markersize=6.2,
            markeredgecolor=PANEL_BG,
            markeredgewidth=0.7,
            zorder=4,
        )
        ax2.text(
            xp * 1.15,
            yp * 1.15,
            str(p),
            ha="center",
            va="center",
            fontsize=8.0,
            color=col,
            fontweight="bold",
        )
    ax2.set_xlim(-4.6, 4.6)
    ax2.set_ylim(-4.6, 4.6)
    ax2.set_aspect("equal")
    ax2.set_title("Maximal Turn Jump on Sacks Spiral", fontsize=10.5, pad=8)
    ax2.set_xlabel("x")
    ax2.set_ylabel("y")
    ax2.grid(color=BORDER, linestyle=":", linewidth=0.55)
    ax2.legend(loc="lower left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.6)

    _add_plate_footer(
        fig,
        "Andrica (1986) · Wolf (2010) · Visser (2018, verified to 2⁶⁴) · "
        "geometor.primes.gaps.verify_andrica",
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "04-square-root-gap-bounds"
        / "01-andrica-conjecture"
        / "andrica_sacks_gap.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_gap_hierarchy_plate() -> None:
    """Plate P.10: Two-panel Legendre/Oppermann prime counts and Firoozbakht curve."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 5.4))
    fig.subplots_adjust(left=0.07, right=0.96, top=0.80, bottom=0.14, wspace=0.22)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.10",
        "Prime-Gap Conjecture Hierarchy",
        "Oppermann’s split squares (n², n(n+1), (n+1)²) and Firoozbakht’s monotonic p_n^{1/n}",
    )

    ns = np.arange(1, 31)
    lower_cnt, upper_cnt = [], []
    for n in ns:
        n_int = int(n)
        mid = n_int * (n_int + 1)
        lower_cnt.append(int(sp.primepi(mid) - sp.primepi(n_int * n_int)))
        upper_cnt.append(int(sp.primepi((n_int + 1) ** 2 - 1) - sp.primepi(mid)))

    ax1.bar(ns, lower_cnt, color=TEAL, alpha=0.86, label="Primes in (n², n(n+1))")
    ax1.bar(
        ns, upper_cnt, bottom=lower_cnt, color=GOLD, alpha=0.86, label="Primes in (n(n+1), (n+1)²)"
    )
    ax1.axhline(1.0, color=ROSE, linestyle="--", linewidth=1.0, label="Legendre minimum (≥ 1)")
    ax1.set_xlim(0.2, 30.8)
    ax1.set_xlabel("Integer n (Legendre interval (n², (n+1)²))")
    ax1.set_ylabel("Prime count")
    ax1.set_title("Legendre & Oppermann Counts (n = 1..30)", fontsize=10.5, pad=8)
    ax1.grid(axis="y", color=BORDER, linestyle=":", linewidth=0.6)
    ax1.legend(loc="upper left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.6)

    fns = np.arange(1, 61)
    fvals = np.array([float(int(sp.prime(int(n)))) ** (1.0 / float(n)) for n in fns])
    ax2.plot(
        fns, fvals, color=EMERALD, linewidth=1.5, marker="o", markersize=2.6, label="p_n^{1/n}"
    )
    ax2.axhline(1.0, color=ROSE, linestyle="--", linewidth=1.0, label="Asymptote y = 1")
    ax2.scatter([1], [fvals[0]], color=GOLD, s=42, zorder=5)
    ax2.annotate(
        "p₁¹ = 2.000", xy=(1, 2.0), xytext=(8, 1.94), fontsize=8.0, color=INK, fontweight="bold"
    )
    ax2.set_xlim(0, 62)
    ax2.set_ylim(0.95, 2.08)
    ax2.set_xlabel("Prime index n")
    ax2.set_ylabel("n-th root p_n^{1/n}")
    ax2.set_title("Firoozbakht Monotonic Decay (n = 1..60)", fontsize=10.5, pad=8)
    ax2.grid(color=BORDER, linestyle=":", linewidth=0.6)
    ax2.legend(loc="upper right", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.8)

    _add_plate_footer(
        fig, "Legendre (1798) · Oppermann (1882) · Firoozbakht (1982) · geometor.primes.gaps"
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "04-square-root-gap-bounds"
        / "02-gap-conjectures-hierarchy"
        / "gap_conjectures_hierarchy.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_complex_moat_plate() -> None:
    """Plate P.11: Two-panel Gaussian primes moat island and Eisenstein primes."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 6.2))
    fig.subplots_adjust(left=0.06, right=0.95, top=0.80, bottom=0.18, wspace=0.18)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.11",
        "Complex Prime Lattices: Gaussian Z[i] & Eisenstein Z[ω]",
        "Left: Gaussian moat island from (1, 1) with step ≤ √2 · Right: 6-fold Eisenstein lattice",
    )

    lim_g = 18
    xg, yg = [], []
    for a in range(-lim_g, lim_g + 1):
        for b in range(-lim_g, lim_g + 1):
            if is_gaussian_prime(a, b):
                xg.append(a)
                yg.append(b)
    island = gaussian_moat_component(math.sqrt(2), max_norm=lim_g * lim_g + 10)
    xi = [p[0] for p in island]
    yi = [p[1] for p in island]

    ax1.scatter(
        xg, yg, s=16, c=TEAL, alpha=0.58, marker="s", linewidths=0, label="Gaussian primes Z[i]"
    )
    # Draw moat component edges
    island_list = list(island)
    for i, (a1, b1) in enumerate(island_list):
        for a2, b2 in island_list[i + 1 :]:
            if (a1 - a2) ** 2 + (b1 - b2) ** 2 <= 2:
                ax1.plot([a1, a2], [b1, b2], color=ROSE, linewidth=0.75, alpha=0.65, zorder=2)
    ax1.scatter(
        xi,
        yi,
        s=26,
        c=ROSE,
        marker="s",
        edgecolors=INK,
        linewidths=0.35,
        zorder=4,
        label=f"Island (step ≤ √2, |C| = {len(island)})",
    )
    max_r = max(math.hypot(a, b) for a, b in island)
    moat_circle = patches.Circle(
        (0, 0), max_r + 0.85, fill=False, edgecolor=GOLD, linestyle="--", linewidth=1.2
    )
    ax1.add_patch(moat_circle)
    ax1.set_xlim(-lim_g - 0.8, lim_g + 0.8)
    ax1.set_ylim(-lim_g - 0.8, lim_g + 0.8)
    ax1.set_aspect("equal")
    ax1.set_title("Gaussian Primes & Moat Island", fontsize=10.5, pad=8)
    ax1.set_xlabel("Re(z) = a")
    ax1.set_ylabel("Im(z) = b")
    ax1.grid(color=BORDER, linestyle=":", linewidth=0.5)
    ax1.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.14),
        ncol=2,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.5,
    )

    # Right panel: Eisenstein primes Z[omega], omega = -1/2 + i*sqrt(3)/2
    sqrt3_2 = math.sqrt(3.0) / 2.0
    xe, ye = [], []
    bound = 14
    rad_e = 11.5
    for a in range(-bound, bound + 1):
        for b in range(-bound, bound + 1):
            if is_eisenstein_prime(a, b):
                x = a - 0.5 * b
                y = b * sqrt3_2
                if math.hypot(x, y) <= rad_e:
                    xe.append(x)
                    ye.append(y)
    ax2.scatter(
        xe,
        ye,
        s=26,
        c=GOLD,
        marker="h",
        edgecolors=INK,
        linewidths=0.35,
        zorder=3,
        label=f"Eisenstein primes ({len(xe)})",
    )
    ring_e = patches.Circle(
        (0, 0), rad_e, fill=False, edgecolor=BORDER, linestyle="--", linewidth=0.9
    )
    ax2.add_patch(ring_e)
    ax2.set_xlim(-rad_e - 1.0, rad_e + 1.0)
    ax2.set_ylim(-rad_e - 1.0, rad_e + 1.0)
    ax2.set_aspect("equal")
    ax2.set_title("Eisenstein Primes Z[ω] (6-Fold Symmetry)", fontsize=10.5, pad=8)
    ax2.set_xlabel("Re(a + bω)")
    ax2.set_ylabel("Im(a + bω)")
    ax2.grid(color=BORDER, linestyle=":", linewidth=0.5)
    ax2.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.14),
        ncol=1,
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.5,
    )

    _add_plate_footer(
        fig, "Gauss (1832) · Eisenstein (1844) · Gethner–Wagon–Wick (1998) · Prasad (2014)"
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "05-complex-lattices-and-spectral"
        / "01-complex-primes-moat"
        / "complex_primes_moat.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_riemann_spectral_plate() -> None:
    """Plate P.12: Two-panel Chebyshev psi(x) vs 30-zero spectral sum and first 10 harmonics."""
    xs = np.linspace(2.0, 50.0, 1200)
    psi_exact = np.array([chebyshev_psi_exact(int(math.floor(x))) for x in xs])
    psi_spec = np.array([chebyshev_psi_spectral(float(x), num_zeros=30) for x in xs])

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.4, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]}
    )
    fig.subplots_adjust(left=0.07, right=0.96, top=0.80, bottom=0.14, wspace=0.22)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.12",
        "Riemann Explicit Formula: Spectral Dual of Prime Powers",
        "Chebyshev ψ(x) = Σ_{p^k ≤ x} ln(p) reconstructed from the "
        "first 30 nontrivial zeros ρ_k = ½ + iγ_k",
    )

    ax1.plot(xs, xs, color=BORDER, linestyle="--", linewidth=1.0, label="Main term x")
    ax1.plot(xs, psi_exact, color=INK, linewidth=1.55, label="Exact ψ(x)")
    ax1.plot(xs, psi_spec, color=TEAL, linewidth=1.15, alpha=0.9, label="30-zero spectral sum")
    ax1.set_xlim(2, 50)
    ax1.set_ylim(0, 52)
    ax1.set_xlabel("x")
    ax1.set_ylabel("ψ(x)")
    ax1.set_title("Step Function vs. Harmonic Reconstruction", fontsize=10.5, pad=8)
    ax1.grid(color=BORDER, linestyle=":", linewidth=0.6)
    ax1.legend(loc="upper left", frameon=True, facecolor=PANEL_BG, edgecolor=BORDER, fontsize=7.8)

    # Right panel: first 10 oscillatory harmonics stacked
    ln_xs = np.log(xs)
    colors = [
        TEAL,
        GOLD,
        ROSE,
        EMERALD,
        BLUE,
        "#7c3aed",
        "#b45309",
        "#0f766e",
        "#be123c",
        "#475569",
    ]
    for idx in range(10):
        gamma = RIEMANN_ZEROS_30[idx]
        amp = 2.0 / math.sqrt(0.25 + gamma * gamma)
        wave = -amp * np.cos(gamma * ln_xs - math.atan(2.0 * gamma))
        offset = (9 - idx) * 0.34
        ax2.plot(xs, wave + offset, color=colors[idx], linewidth=1.0)
        ax2.text(
            50.6,
            offset,
            f"γ{idx + 1}={gamma:.2f}",
            va="center",
            ha="left",
            fontsize=6.4,
            color=colors[idx],
        )
    ax2.set_xlim(2, 59.5)
    ax2.set_ylim(-0.32, 3.45)
    ax2.set_yticks([])
    ax2.set_xlabel("x (oscillating in ln x)")
    ax2.set_title("First 10 Zeta-Zero Harmonics (Stacked)", fontsize=10.5, pad=8)
    ax2.grid(axis="x", color=BORDER, linestyle=":", linewidth=0.6)

    _add_plate_footer(
        fig,
        "Riemann (1859, Wilkins translation) · geometor.primes.spectral · "
        "30 zeros verified to 1.4e−14 vs. mpmath",
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "05-complex-lattices-and-spectral"
        / "02-riemann-explicit-formula"
        / "riemann_spectral_dual.png"
    )
    fig.savefig(out)
    plt.close(fig)


def build_jagged_surface_plate() -> None:
    """Plate P.13: Two-panel ATG jagged-surface odd profile and roughness ledger."""
    t_now = 113
    prof = jagged_profile(t_now)
    ks = np.array([row[0] for row in prof])
    zs = np.array([row[1] for row in prof])
    shadows = [row[3] for row in prof]
    d_val = jagged_depth(t_now)
    t_next = tilted_ruler_next(t_now)
    _, big_h, _ = atg_integer_ruler(t_now)

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.6, 5.6), gridspec_kw={"width_ratios": [1.05, 1.25]}
    )
    fig.subplots_adjust(left=0.065, right=0.96, top=0.80, bottom=0.15, wspace=0.24)
    _add_plate_header(
        fig,
        "GEOMETOR Primes · Catalog P.13",
        "ATG Andrica & The Jagged Surface (p = 113 → 127)",
        "Odd-time waterline profile z_k(t), tilted ruler T(t) = min(z_k + 2k), "
        "and non-accumulating roughness R(t)",
    )

    # Left panel: jagged profile at t = 113
    bar_colors = [GOLD if sh else TEAL for sh in shadows]
    ax1.bar(
        ks,
        zs - 92,
        bottom=92,
        width=1.05,
        color=bar_colors,
        edgecolor=INK,
        linewidth=0.75,
        alpha=0.86,
        zorder=2,
    )
    ax1.axhline(t_now, color=INK, linewidth=1.25, zorder=3, label=f"Waterline t = {t_now}")

    # Tilted ruler z = T - 2k touching first return k = 5 at z = 105
    k_line = np.linspace(2.2, 11.8, 100)
    ruler_z = t_next - 2.0 * k_line
    ax1.plot(
        k_line,
        ruler_z,
        color=ROSE,
        linestyle="--",
        linewidth=1.55,
        zorder=4,
        label=f"Tilted ruler z = {t_next} − 2k",
    )

    for k, z, u, sh in prof:
        fc = ROSE if u == t_next else PANEL_BG
        ax1.plot(
            k,
            u,
            "o",
            markersize=7.2,
            markerfacecolor=fc,
            markeredgecolor=ROSE,
            markeredgewidth=1.4,
            zorder=5,
        )
        ax1.text(
            k,
            u + 0.9,
            str(u),
            ha="center",
            va="bottom",
            fontsize=7.6,
            color=ROSE,
            fontweight="bold",
        )
        z_text_y = z - 0.3 if k == 3 else (z - 0.85 if k != 9 else z - 1.7)
        ax1.text(
            k,
            z_text_y,
            str(z),
            ha="center",
            va="top",
            fontsize=7.2,
            color=PANEL_BG if not sh else INK,
            fontweight="bold",
            zorder=6,
        )

    ax1.annotate(
        f"D(113) = {d_val}\n(113 − 99)",
        xy=(9, 99),
        xytext=(4.3, 94.4),
        arrowprops={"arrowstyle": "->", "color": MUTED, "lw": 0.9},
        fontsize=7.2,
        color=INK,
        bbox={"boxstyle": "round,pad=0.25", "facecolor": PANEL_BG, "edgecolor": BORDER, "lw": 0.7},
    )
    ax1.set_xticks(ks)
    ax1.set_xticklabels([f"{k}*" if sh else str(k) for k, sh in zip(ks, shadows)])
    ax1.set_xlim(1.9, 12.1)
    ax1.set_ylim(92, 125.0)
    ax1.set_xlabel("Odd column k  (* = folded shadow)")
    ax1.set_ylabel("Height z")
    ax1.set_title("Odd Profile & Tilted Ruler (t = 113)", fontsize=10.5, pad=8)
    ax1.grid(axis="y", color=BORDER, linestyle=":", linewidth=0.6)
    ax1.legend(
        loc="upper left",
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.4,
    )

    # Right panel: Roughness R(t) & contact counts c(t) across 113..135
    ts = list(range(113, 113 + 2 * big_h + 1, 2))
    r_vals = [jagged_roughness(t) for t in ts]
    c_vals = [odd_return_count(t) for t in ts]

    ax2_r = ax2.twinx()
    bar_cols = [EMERALD_SOFT if c == 0 else GOLD_SOFT for c in c_vals]
    bar_ecs = [EMERALD if c == 0 else BORDER for c in c_vals]
    ax2_r.bar(
        ts,
        c_vals,
        width=1.45,
        color=bar_cols,
        edgecolor=bar_ecs,
        linewidth=0.8,
        alpha=0.85,
        zorder=1,
    )
    ax2_r.set_ylim(0, 5.2)
    ax2_r.set_ylabel("Odd return count c(t)", color=MUTED, fontsize=9.0)
    ax2_r.tick_params(axis="y", colors=MUTED)
    ax2_r.spines["top"].set_visible(False)
    ax2_r.spines["right"].set_color(BORDER)

    ax2.set_zorder(ax2_r.get_zorder() + 1)
    ax2.patch.set_visible(False)
    ax2.plot(ts, r_vals, color=TEAL, linewidth=1.8, marker="o", markersize=5.2, zorder=4)
    for t, r_v, c_v in zip(ts, r_vals, c_vals):
        if c_v == 0:
            ax2.plot(
                t,
                r_v,
                "o",
                markersize=7.6,
                markerfacecolor=EMERALD,
                markeredgecolor=PANEL_BG,
                markeredgewidth=0.9,
                zorder=5,
            )
            y_off, va = (2.2, "bottom") if t == 127 else (-2.6, "top")
            ax2.text(
                t,
                r_v + y_off,
                f"p={t}",
                ha="center",
                va=va,
                fontsize=6.9,
                color=EMERALD,
                fontweight="bold",
            )
        elif t in (117, 121):
            y_off, va = (2.0, "bottom") if t == 117 else (-2.5, "top")
            ax2.text(
                t,
                r_v + y_off,
                f"R={r_v}",
                ha="center",
                va=va,
                fontsize=7.0,
                color=ROSE if t == 117 else TEAL,
                fontweight="bold",
            )

    ax2.set_xticks(ts)
    ax2.set_xticklabels([str(t) for t in ts], fontsize=7.2, rotation=25)
    ax2.set_xlim(111.5, 136.5)
    ax2.set_ylim(0, 50)
    ax2.set_xlabel("Odd time t across H = 11 integer-ruler window")
    ax2.set_ylabel("Roughness R(t) = Σ|z_{k+2} − z_k|")
    ax2.set_title("Roughness Resets: Not an Accumulating Cost", fontsize=10.5, pad=8)
    ax2.grid(axis="y", color=BORDER, linestyle=":", linewidth=0.6)

    legend_r = [
        Line2D([0], [0], color=TEAL, marker="o", lw=1.6, label="Roughness R(t)"),
        patches.Patch(facecolor=GOLD_SOFT, edgecolor=BORDER, label="Contacts c(t)"),
        Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor=EMERALD,
            markersize=6.8,
            label="Silent prime (c = 0)",
        ),
    ]
    ax2.legend(
        handles=legend_r,
        loc="upper right",
        frameon=True,
        facecolor=PANEL_BG,
        edgecolor=BORDER,
        fontsize=7.2,
    )

    _add_plate_footer(
        fig,
        "Mac Baconai (2026) · ATG Andrica / The jagged surface · "
        "geometor.primes.jagged_surface · 121 = 11² resets R to 12",
    )
    out = _ensure_dir(
        CATALOG_DIR
        / "04-square-root-gap-bounds"
        / "03-atg-jagged-surface"
        / "atg_jagged_surface_plate.png"
    )
    fig.savefig(out)
    plt.close(fig)


def main() -> None:
    """Build all catalog SVGs and archival parchment plates."""
    copy_and_build_svgs()
    build_ford_plate()
    build_eratosthenes_plate()
    build_parabola_plate()
    build_klauber_plate()
    build_ulam_plate()
    build_sacks_plate()
    build_andrica_plate()
    build_gap_hierarchy_plate()
    build_complex_moat_plate()
    build_riemann_spectral_plate()
    build_jagged_surface_plate()
    print("Generated 5 catalog SVGs and 11 archival parchment plates.")


if __name__ == "__main__":
    main()
