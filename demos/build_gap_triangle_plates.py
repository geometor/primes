#!/usr/bin/env python3
"""Generate dark-observatory 220 DPI plates for Study #4: Prime-Gap Triangles & Combined Auras."""

from __future__ import annotations

import math
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Polygon

OUT_DIR = Path("/home/phi/PROJECTS/geometor/primes/docsrc/studies/gap_triangles")

BG = "#0e1217"
PANEL = "#141a22"
BORDER = "#2c3646"
INK = "#ece7dc"
MUTED = "#9aa8bc"
GOLD = "#f0be59"
TEAL = "#38bdf8"
CYAN = "#5ce1e6"
EMERALD = "#4ade80"
VIOLET = "#c084fc"
ROSE = "#fb7185"


def _sieve_odd_primes(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, v in enumerate(sieve) if v and i >= 3]


def _tri_geom(a: int, b: int, c: int) -> tuple[np.ndarray, np.ndarray, float, np.ndarray, float]:
    """Place b on x-axis from (0,0) to (b,0), BC=a, AB=c -> vertices, O, R, I, r."""
    bx = (b * b + c * c - a * a) / (2.0 * b)
    s = 0.5 * (a + b + c)
    area = math.sqrt(max(0.0, s * (s - a) * (s - b) * (s - c)))
    by = 2.0 * area / b
    A = np.array([0.0, 0.0])
    C = np.array([float(b), 0.0])
    B = np.array([bx, by])
    ox = b / 2.0
    oy = (bx * bx + by * by - b * bx) / (2.0 * by)
    O = np.array([ox, oy])
    R = (a * b * c) / (4.0 * area)
    I = (a * A + b * B + c * C) / (a + b + c)
    r = area / s
    return np.array([A, C, B]), O, R, I, r


def _build_taxonomy(op: list[int]) -> None:
    # Closure scaling vs Cramer 25%
    bins = [(0, 1000, "<1k"), (1000, 10000, "1k–10k"), (10000, 100000, "10k–100k"), (100000, 1300000, "100k–1.3M")]
    bin_closed, bin_flat, bin_broken = [], [], []
    top_shapes: Counter[tuple[int, int, int]] = Counter()
    for i in range(len(op) - 3):
        p0, p1, p2, p3 = op[i], op[i + 1], op[i + 2], op[i + 3]
        x, y, z = sorted((p1 - p0, p2 - p1, p3 - p2))
        if x + y > z:
            top_shapes[(x, y, z)] += 1

    for lo, hi, _lbl in bins:
        cl = fl = br = 0
        for i in range(len(op) - 3):
            p0 = op[i]
            if not (lo <= p0 < hi):
                continue
            x, y, z = sorted((op[i + 1] - p0, op[i + 2] - op[i + 1], op[i + 3] - op[i + 2]))
            if x + y > z:
                cl += 1
            elif x + y == z:
                fl += 1
            else:
                br += 1
        tot = max(1, cl + fl + br)
        bin_closed.append(100.0 * cl / tot)
        bin_flat.append(100.0 * fl / tot)
        bin_broken.append(100.0 * br / tot)

    # Aura scatter for p < 30,000
    tau = [0] * 30000
    for d in range(1, 30000):
        for m in range(d, 30000, d):
            tau[m] += 1
    perims, areas, auras = [], [], []
    for i in range(len(op) - 3):
        p0, p1, p2, p3 = op[i], op[i + 1], op[i + 2], op[i + 3]
        if p3 >= 30000:
            break
        a, b, c = p1 - p0, p2 - p1, p3 - p2
        x, y, z = sorted((a, b, c))
        if x + y <= z:
            continue
        s = 0.5 * (a + b + c)
        perims.append(a + b + c)
        areas.append(math.sqrt(s * (s - a) * (s - b) * (s - c)))
        auras.append(sum(tau[m] - 2 for m in range(p0 + 1, p3) if m not in (p1, p2)))

    r_p = float(np.corrcoef(perims, auras)[0, 1])
    r_a = float(np.corrcoef(areas, auras)[0, 1])

    fig, axes = plt.subplots(2, 2, figsize=(14.0, 9.6), dpi=220, facecolor=BG)
    fig.suptitle(
        "Prime-Gap Triangles Census — 100,017 Consecutive 4-Prime Windows (p ≤ 1,299,989)",
        color=INK,
        fontsize=15.5,
        fontweight="bold",
        y=0.972,
    )
    plt.subplots_adjust(left=0.07, right=0.96, top=0.90, bottom=0.08, wspace=0.24, hspace=0.33)

    # Panel A: Closure scaling vs Cramer 25%
    ax = axes[0, 0]
    ax.set_facecolor(PANEL)
    xs = np.arange(len(bins))
    ax.bar(xs, bin_closed, color=EMERALD, alpha=0.88, label="Closed (x+y>z)")
    ax.bar(xs, bin_flat, bottom=bin_closed, color=TEAL, alpha=0.75, label="Flat (x+y=z)")
    ax.bar(xs, bin_broken, bottom=np.array(bin_closed) + np.array(bin_flat), color=ROSE, alpha=0.45, label="Broken (x+y<z)")
    ax.axhline(25.0, color=GOLD, ls="--", lw=1.8, label="Cramér Random (25%)")
    for idx, val in enumerate(bin_closed):
        ax.text(idx, val / 2, f"{val:.1f}%", ha="center", va="center", color="#071115", fontsize=9.5, fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels([b[2] for b in bins], color=INK, fontsize=9.5)
    ax.set_ylim(0, 102)
    ax.set_ylabel("Share of 4-prime windows (%)", color=MUTED, fontsize=9.5)
    ax.set_title("A · Closure Surplus vs. Cramér 25% Law", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    ax.legend(loc="upper right", facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=8)
    ax.tick_params(colors=MUTED)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel B: Top 10 closed triangle shapes
    ax = axes[0, 1]
    ax.set_facecolor(PANEL)
    top10 = top_shapes.most_common(10)[::-1]
    labels = [f"({x},{y},{z})" for (x, y, z), _ in top10]
    vals = [v for _, v in top10]
    colors = [GOLD if sh == (6, 8, 10) else TEAL for sh, _ in top10]
    bars = ax.barh(labels, vals, color=colors, alpha=0.90)
    for bar, (sh, _), val in zip(bars, top10, vals, strict=True):
        tag = f" {val:,}  ★ 3-4-5" if sh == (6, 8, 10) else f" {val:,}"
        ax.text(bar.get_width() + 20, bar.get_y() + bar.get_height() / 2, tag, va="center", color=GOLD if sh == (6, 8, 10) else INK, fontsize=8.5, fontweight="bold" if sh == (6, 8, 10) else "normal")
    ax.set_xlim(0, max(vals) * 1.32)
    ax.set_title("B · Top 10 Closed Shapes ((6,8,10) #2 Overall)", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xlabel("Occurrences across 100k primes", color=MUTED, fontsize=9.5)
    ax.tick_params(colors=INK, labelsize=8.5)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel C: Exact portrait of (677, 683, 691, 701) -> (6, 8, 10)
    ax = axes[1, 0]
    ax.set_facecolor(PANEL)
    verts, O, R, I, r = _tri_geom(6, 8, 10)
    ax.add_patch(Circle(O, R, fill=False, edgecolor=TEAL, lw=2.0, alpha=0.85, label="Circumcircle (R=5)"))
    ax.add_patch(Circle(I, r, fill=False, edgecolor=EMERALD, lw=1.8, alpha=0.9, label="Incircle (r=2)"))
    ax.add_patch(Polygon(verts, closed=True, facecolor="#f0be5924", edgecolor=GOLD, lw=2.4))
    ax.plot([O[0], I[0]], [O[1], I[1]], color=VIOLET, lw=1.8, ls="--", label="Euler OI")
    ax.scatter([O[0], I[0]], [O[1], I[1]], color=[TEAL, EMERALD], s=48, zorder=6)
    ax.scatter(verts[:, 0], verts[:, 1], color=GOLD, s=62, zorder=7)
    ax.text(O[0] - 0.15, O[1] - 0.78, "O(4,3)", ha="center", color=TEAL, fontsize=8.5, fontweight="bold")
    ax.text(I[0] - 0.05, I[1] - 0.78, "I(6,2)", ha="center", color=EMERALD, fontsize=8.5, fontweight="bold")
    ax.text(4.0, -0.78, "b = 8  (683→691)", ha="center", color=INK, fontsize=8.5)
    ax.text(8.30, 3.0, "a = 6\n(677→683)", va="center", color=INK, fontsize=8.5)
    ax.text(3.35, 3.65, "c = 10  (691→701)", rotation=36.9, ha="center", va="bottom", color=GOLD, fontsize=8.5, fontweight="bold")
    ax.text(0.05, 0.93, "Δ = 24 = P\nONLY equable\nprime-gap Δ!", transform=ax.transAxes, va="top", color=GOLD, fontsize=8.5, fontweight="bold", bbox={"facecolor": BG, "edgecolor": BORDER, "boxstyle": "round,pad=0.35"})
    ax.set_xlim(-2.2, 10.6)
    ax.set_ylim(-2.6, 8.6)
    ax.set_aspect("equal")
    ax.set_title("C · (677, 683, 691, 701) → (6, 8, 10) Exact Model", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    ax.legend(loc="lower right", facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=7.6)
    ax.tick_params(colors=MUTED, labelsize=8)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel D: Combined Aura scatter (p < 30k)
    ax = axes[1, 1]
    ax.set_facecolor(PANEL)
    ax.scatter(perims, auras, s=11, alpha=0.45, color=TEAL, label=f"Perimeter  (r = {r_p:.3f})")
    ax.scatter(areas, auras, s=9, alpha=0.36, color=GOLD, label=f"Area Δ  (r = {r_a:.3f})")
    ax.set_xlim(0, min(260, max(areas) * 0.6))
    ax.set_title("D · Combined Composite Aura Σ(τ(m)−2)  (p < 30k)", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    ax.set_xlabel("Triangle Perimeter P / Area Δ", color=MUTED, fontsize=9.5)
    ax.set_ylabel("Total Proper-Divisor Return Hits", color=MUTED, fontsize=9.5)
    ax.legend(loc="upper left", facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=8.5)
    ax.tick_params(colors=MUTED, labelsize=8)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    out = OUT_DIR / "gap_triangles_taxonomy.png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    print(f"Saved {out} ({out.stat().st_size / 1024:.1f} KB)")


def _build_gallery() -> None:
    specs = [
        ("First Closed\n(7, 11, 13, 17)", (4, 2, 4), "Acute Isosceles · Δ = √15\nP = 10 · R/r = 2.67", TEAL),
        ("First Equilateral\n(251, 257, 263, 269)", (6, 6, 6), "6 | g Theorem · Δ = 9√3\nP = 18 · R/r = 2.00", EMERALD),
        ("Unique Equable 3-4-5\n(677, 683, 691, 701)", (6, 8, 10), "Pythagorean · Δ = 24 = P\nR = 5 · r = 2 · R/r = 2.50", GOLD),
        ("First Non-Right Heronian\n(69557..69653)", (36, 30, 30), "Exact Int Area · Δ = 432\nP = 96 · R = 25 · r = 9", VIOLET),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(16.0, 4.9), dpi=220, facecolor=BG)
    fig.suptitle(
        "Landmark Prime-Gap Triangles — Circumcircles, Incircles & Spectral Auras",
        color=INK,
        fontsize=15,
        fontweight="bold",
        y=0.96,
    )
    plt.subplots_adjust(left=0.03, right=0.97, top=0.80, bottom=0.14, wspace=0.12)

    for ax, (title, (a, b, c), caption, accent) in zip(axes, specs, strict=True):
        ax.set_facecolor(PANEL)
        verts, O, R, I, r = _tri_geom(a, b, c)
        # Painted spectral aura ring arcs around circumcircle
        aura_cols = [TEAL, CYAN, GOLD, EMERALD, VIOLET, ROSE]
        for k in range(18):
            ang0 = k * 20.0
            ax.add_patch(
                Arc(
                    O,
                    2.0 * R * 1.12,
                    2.0 * R * 1.12,
                    theta1=ang0,
                    theta2=ang0 + 16.0,
                    color=aura_cols[k % len(aura_cols)],
                    lw=2.6,
                    alpha=0.55,
                )
            )
        ax.add_patch(Circle(O, R, fill=False, edgecolor=accent, lw=1.8, alpha=0.85))
        ax.add_patch(Circle(I, r, fill=False, edgecolor=EMERALD, lw=1.6, alpha=0.90))
        ax.add_patch(Polygon(verts, closed=True, facecolor=accent + "28", edgecolor=accent, lw=2.3))
        ax.plot([O[0], I[0]], [O[1], I[1]], color=INK, lw=1.2, ls="--", alpha=0.65)
        ax.scatter(verts[:, 0], verts[:, 1], color=GOLD, s=38, zorder=7)
        pad = R * 1.32
        ax.set_xlim(O[0] - pad, O[0] + pad)
        ax.set_ylim(O[1] - pad, O[1] + pad)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(title, color=accent, fontsize=10.5, fontweight="bold", pad=10)
        ax.text(0.5, -0.06, f"({a}, {b}, {c})\n{caption}", transform=ax.transAxes, ha="center", va="top", color=MUTED, fontsize=8.0, linespacing=1.35)
        for sp_ in ax.spines.values():
            sp_.set_color(BORDER)

    out = OUT_DIR / "gap_triangles_gallery.png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    print(f"Saved {out} ({out.stat().st_size / 1024:.1f} KB)")


def _hinge_ribbon(gaps: list[int]) -> list[tuple[np.ndarray, tuple[int, int, int]]]:
    """Hinge consecutive closed triangles (g_i, g_{i+1}, g_{i+2}) edge-to-edge."""
    if len(gaps) < 3:
        return []
    tris: list[tuple[np.ndarray, tuple[int, int, int]]] = []
    # Triangle 0: A=(0,0), B=(g1,0), C above with |AC|=g0, |BC|=g2
    g0, g1, g2 = gaps[0], gaps[1], gaps[2]
    A = np.array([0.0, 0.0])
    B = np.array([float(g1), 0.0])
    cx = (g1 * g1 + g0 * g0 - g2 * g2) / (2.0 * g1)
    cy = math.sqrt(max(0.0, g0 * g0 - cx * cx))
    C = np.array([cx, cy])
    tris.append((np.array([A, B, C]), (g0, g1, g2)))
    hinge_a, hinge_b, prev_opp = B, C, A
    for i in range(1, len(gaps) - 2):
        ga, gb, gc = gaps[i], gaps[i + 1], gaps[i + 2]
        ab = hinge_b - hinge_a
        d = float(np.linalg.norm(ab))
        if d < 1e-9 or ga + gb <= gc or ga + gc <= gb or gb + gc <= ga:
            break
        ux, uy = ab[0] / d, ab[1] / d
        # Choose normal pointing opposite to prev_opp
        nx, ny = -uy, ux
        if float((prev_opp - hinge_a) @ np.array([nx, ny])) > 0:
            nx, ny = -nx, -ny
        t = (gb * gb + ga * ga - gc * gc) / (2.0 * gb)
        h = math.sqrt(max(0.0, ga * ga - t * t))
        new_c = hinge_a + t * np.array([ux, uy]) + h * np.array([nx, ny])
        tris.append((np.array([hinge_a, hinge_b, new_c]), (ga, gb, gc)))
        prev_opp = hinge_a
        hinge_a, hinge_b = hinge_b, new_c
    return tris


def _tet_coords(gaps: tuple[int, int, int, int, int, int]) -> np.ndarray:
    """Compute exact 3D centroid-centered vertex coords from 6 consecutive gaps."""
    d01, d12, d02, d03, d13, d23 = (float(g) for g in gaps)
    v0 = np.array([0.0, 0.0, 0.0])
    v1 = np.array([d01, 0.0, 0.0])
    x2 = (d01 * d01 + d02 * d02 - d12 * d12) / (2.0 * d01)
    y2 = math.sqrt(max(0.0, d02 * d02 - x2 * x2))
    v2 = np.array([x2, y2, 0.0])
    x3 = (d01 * d01 + d03 * d03 - d13 * d13) / (2.0 * d01)
    y3 = (d02 * d02 + d03 * d03 - d23 * d23 - 2.0 * x2 * x3) / (2.0 * y2)
    z3 = math.sqrt(max(0.0, d03 * d03 - x3 * x3 - y3 * y3))
    v3 = np.array([x3, y3, z3])
    pts = np.array([v0, v1, v2, v3])
    return pts - pts.mean(axis=0)


def _proj_3d(pts: np.ndarray, yaw: float = 0.62, pitch: float = 0.42) -> tuple[np.ndarray, np.ndarray]:
    """Rotate 3D points by yaw/pitch and return 2D (x, y) and depth z."""
    cy, sy = math.cos(yaw), math.sin(yaw)
    cp, sp_ = math.cos(pitch), math.sin(pitch)
    rx = pts[:, 0] * cy - pts[:, 1] * sy
    ry = pts[:, 0] * sy + pts[:, 1] * cy
    rz = pts[:, 2]
    py = ry * cp - rz * sp_
    pz = ry * sp_ + rz * cp
    return np.column_stack([rx, py]), pz


def _build_simplices_plate() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 9.8), dpi=220, facecolor=BG)
    fig.suptitle(
        "Prime Simplices & Painted Triad Ribbons — 2D Chains, Cyclic Quads & 3D Tetrahedra",
        color=INK,
        fontsize=15.0,
        fontweight="bold",
        y=0.972,
    )
    plt.subplots_adjust(left=0.065, right=0.965, top=0.90, bottom=0.075, wspace=0.22, hspace=0.31)

    # Panel A: Dimensional Closure Surplus Ladder
    ax = axes[0, 0]
    ax.set_facecolor(PANEL)
    cats = ["2D Triangles\n(3 gaps)", "2D Cyclic Quads\n(4 gaps)", "3D Tetrahedra\n(6 gaps)"]
    real_pct = [31.97, 62.55, 2.87]
    cram_pct = [25.00, 50.00, 1.29]
    ratios = ["1.28×", "1.25×", "2.22×"]
    xs = np.arange(len(cats))
    w = 0.34
    b1 = ax.bar(xs - w / 2, real_pct, w, color=GOLD, alpha=0.92, label="Real Primes (p ≤ 1.3M)")
    b2 = ax.bar(xs + w / 2, cram_pct, w, color=TEAL, alpha=0.68, label="Cramér Exp(1) Random")
    for bar1, bar2, rp, cp_, rat in zip(b1, b2, real_pct, cram_pct, ratios, strict=True):
        ax.text(bar1.get_x() + bar1.get_width() / 2, rp + 1.4, f"{rp:.2f}%", ha="center", va="bottom", color=GOLD, fontsize=8.3, fontweight="bold")
        ax.text(bar2.get_x() + bar2.get_width() / 2, cp_ + 1.4, f"{cp_:.2f}%", ha="center", va="bottom", color=TEAL, fontsize=8.0)
        ax.text((bar1.get_x() + bar2.get_x() + bar2.get_width()) / 2, max(rp, cp_) + 6.2, rat, ha="center", va="bottom", color=EMERALD, fontsize=9.0, fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels(cats, color=INK, fontsize=9.2)
    ax.set_ylim(0, 78)
    ax.set_ylabel("Strict Closure Rate (%)", color=MUTED, fontsize=9.5)
    ax.set_title("A · Dimensional Closure Surplus Ladder", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    ax.legend(loc="upper right", facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=8.2)
    ax.tick_params(colors=MUTED)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel B: Painted Stitched Prime-Triad Ribbons (4× 3-4-5 top, 16-tri marathon bottom)
    ax = axes[0, 1]
    ax.set_facecolor(PANEL)
    ribbon_cols = [GOLD, TEAL, EMERALD, VIOLET, CYAN, ROSE]
    ax_bbox = ax.get_position()
    ax_aspect = (ax_bbox.width * fig.get_figwidth()) / (ax_bbox.height * fig.get_figheight())

    def _fit_ribbon(
        tris: list[tuple[np.ndarray, tuple[int, int, int]]],
        x_lo: float,
        x_hi: float,
        y_lo: float,
        y_hi: float,
    ) -> list[tuple[np.ndarray, tuple[int, int, int]]]:
        all_pts = np.vstack([t[0] for t in tris])
        mn, mx = all_pts.min(axis=0), all_pts.max(axis=0)
        sx = max(float(mx[0] - mn[0]), 1e-6)
        sy = max(float(mx[1] - mn[1]), 1e-6)
        sc = min((x_hi - x_lo) * ax_aspect / sx, (y_hi - y_lo) / sy)
        cx_m, cy_m = 0.5 * (mn[0] + mx[0]), 0.5 * (mn[1] + mx[1])
        cx_b, cy_b = 0.5 * (x_lo + x_hi), 0.5 * (y_lo + y_hi)
        return [
            (
                np.column_stack(
                    [
                        cx_b + (v[:, 0] - cx_m) * sc / ax_aspect,
                        cy_b + (v[:, 1] - cy_m) * sc,
                    ]
                ),
                sides,
            )
            for v, sides in tris
        ]

    tris_4 = _fit_ribbon(_hinge_ribbon([6, 10, 8, 6, 10, 8]), 0.14, 0.86, 0.53, 0.86)
    for idx, (vv, sides) in enumerate(tris_4):
        ax.add_patch(Polygon(vv, closed=True, facecolor=GOLD + "38", edgecolor=GOLD, lw=2.0))
        c_ = vv.mean(axis=0)
        ax.text(c_[0], c_[1], f"#{idx+1}\n{sides[0]}-{sides[1]}-{sides[2]}", ha="center", va="center", color=INK, fontsize=6.6, fontweight="bold")
    ax.text(0.03, 0.96, "Quadruple Equable 3-4-5 Crystal  (p = 316,753 · [6,10,8,6,10,8])", color=GOLD, fontsize=8.0, fontweight="bold", va="top")

    marathon = [8, 28, 26, 16, 24, 20, 10, 18, 12, 18, 8, 12, 10, 8, 4, 8, 6, 6]
    tris_16 = _fit_ribbon(_hinge_ribbon(marathon), 0.12, 0.88, 0.04, 0.39)
    for idx, (vv, _sides) in enumerate(tris_16):
        col = ribbon_cols[idx % len(ribbon_cols)]
        ax.add_patch(Polygon(vv, closed=True, facecolor=col + "44", edgecolor=col, lw=1.35))
    ax.text(0.03, 0.46, "16-Triangle Marathon Chain  (p = 1,024,721 · 18 consecutive gaps)", color=TEAL, fontsize=8.0, fontweight="bold", va="top")
    ax.plot([0.04, 0.96], [0.495, 0.495], color=BORDER, lw=1.0, ls="--")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("B · Painted Stitched Prime-Triad Ribbons", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel C: Exact 3D Prime-Gap Tetrahedra (p=349 and p=28,429 V=48)
    ax = axes[1, 0]
    ax.set_facecolor(PANEL)
    tet_specs = [
        ("First 3D Tet\np = 349", (4, 6, 8, 6, 6, 4), "288V² = 15,232\nV ≈ 7.27", TEAL, -0.52, 0.65),
        ("First Integer-Vol Tet\np = 28,429", (4, 6, 8, 16, 14, 16), "288V² = 663,552\nV = 48 (EXACT!)", GOLD, 0.52, 0.36),
    ]
    faces = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))
    edges = ((0, 1), (1, 2), (0, 2), (0, 3), (1, 3), (2, 3))
    for lbl, gaps, cap, col, cx_off, yaw in tet_specs:
        pts3 = _tet_coords(gaps)
        p2, pz = _proj_3d(pts3, yaw=yaw, pitch=0.38)
        rad = float(np.max(np.linalg.norm(p2, axis=1)))
        sc = 0.36 / max(rad, 1e-6)
        uv = p2 * sc + np.array([cx_off, 0.04])
        face_order = sorted(faces, key=lambda f: float(pz[list(f)].mean()))
        for fi, f in enumerate(face_order):
            poly = uv[list(f)]
            alpha_hex = ("1f", "2e", "3e", "50")[fi]
            ax.add_patch(Polygon(poly, closed=True, facecolor=col + alpha_hex, edgecolor=col, lw=1.25))
        for ei, (u, v) in enumerate(edges):
            ax.plot([uv[u, 0], uv[v, 0]], [uv[u, 1], uv[v, 1]], color=col, lw=1.9, alpha=0.92)
            mid = 0.5 * (uv[u] + uv[v])
            ax.text(mid[0], mid[1], str(gaps[ei]), ha="center", va="center", color=INK, fontsize=7.2, fontweight="bold", bbox={"facecolor": BG, "edgecolor": "none", "pad": 0.9, "alpha": 0.82})
        ax.scatter(uv[:, 0], uv[:, 1], color=GOLD if col == GOLD else CYAN, s=36, zorder=8)
        ax.text(cx_off, 0.56, lbl, ha="center", va="top", color=col, fontsize=8.8, fontweight="bold")
        ax.text(cx_off, -0.45, f"gaps {gaps}\n{cap}", ha="center", va="top", color=MUTED, fontsize=7.6, linespacing=1.35)
    ax.plot([0.0, 0.0], [-0.55, 0.55], color=BORDER, lw=1.0, ls="--")
    ax.set_xlim(-1.02, 1.02)
    ax.set_ylim(-0.62, 0.62)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("C · Exact 3D Cayley–Menger Prime-Gap Tetrahedra", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel D: Primorial Regularity Obstruction Ladder
    ax = axes[1, 1]
    ax.set_facecolor(PANEL)
    cards = [
        (0.68, EMERALD, "3-GAP EQUILATERAL TRIANGLE  (CPAP-4)", "Requires 6 | g  (p₀ > 3)  ·  289 hits ≤ 1.3M\nFirst: p = 251  →  (6, 6, 6)  ·  g ∈ {6, 12, 18, 30}"),
        (0.36, TEAL, "4-GAP SQUARE / RHOMBUS  (CPAP-5)", "Requires 30 | g  (p₀ > 5)  ·  0 hits ≤ 1.3M\nEquable (4, 4, 4, 4) forbidden mod 3 · 1,944 Brahmagupta quads"),
        (0.04, VIOLET, "6-GAP REGULAR TETRAHEDRON  (CPAP-7)", "Requires 210 | g  (p₀ > 7)  ·  0 hits ≤ 1.3M\n2,874 irregular 3D tets · 4 exact integer-volume (V = 48, 192, 48, 384)"),
    ]
    for y0, col, heading, body in cards:
        rect = Polygon([[0.04, y0], [0.96, y0], [0.96, y0 + 0.25], [0.04, y0 + 0.25]], closed=True, facecolor=BG, edgecolor=col, lw=1.7)
        ax.add_patch(rect)
        ax.text(0.08, y0 + 0.175, heading, color=col, fontsize=8.9, fontweight="bold", va="center")
        ax.text(0.08, y0 + 0.085, body, color=INK, fontsize=8.0, va="center", linespacing=1.45)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("D · Primorial Regularity Obstruction Ladder (p# | g)", color=GOLD, fontsize=11.5, fontweight="bold", pad=10)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    out = OUT_DIR / "gap_simplices_plate.png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    print(f"Saved {out} ({out.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    op = _sieve_odd_primes(1_300_000)
    _build_taxonomy(op)
    _build_gallery()
    _build_simplices_plate()


if __name__ == "__main__":
    main()
