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


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    op = _sieve_odd_primes(1_300_000)
    _build_taxonomy(op)
    _build_gallery()


if __name__ == "__main__":
    main()
