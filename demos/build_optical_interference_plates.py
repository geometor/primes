#!/usr/bin/env python3
"""Generate 220 DPI Dark Observatory plates for Study #5: Light, Caustics & Prime Interference."""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from geometor.primes.interference import (
    dual_silence_comparison,
    find_zeta_saddles,
    prime_slit_diffraction,
    trace_acrylic_caustic_rays,
    zero_slit_prime_spectrum,
    zeta_euler_maclaurin,
)
from geometor.primes.spectral import RIEMANN_ZEROS_30

OUT_DIR = Path("/home/phi/PROJECTS/geometor/primes/docsrc/studies/optical_interference")

BG = "#070b11"
PANEL = "#0e1520"
BORDER = "#263448"
INK = "#ece7dc"
MUTED = "#96a8bf"
TEAL = "#38bdf8"
GOLD = "#f0be59"
EMERALD = "#4ade80"
ROSE = "#fb7185"
VIOLET = "#c084fc"


def _build_caustics_vs_interference() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(14.4, 9.6), dpi=220, facecolor=BG)
    fig.suptitle(
        "Light, Caustics & Prime Interference — Geometric Rays vs. Coherent Riemann Waves",
        color=INK,
        fontsize=15.0,
        fontweight="bold",
        y=0.972,
    )
    plt.subplots_adjust(left=0.065, right=0.965, top=0.90, bottom=0.08, wspace=0.22, hspace=0.33)

    # Panel A: Three acrylic waveguide profiles stacked cleanly
    ax = axes[0, 0]
    ax.set_facecolor(PANEL)
    specs = [
        ("cylinder", 2.45, TEAL, "Cylinder (periodic)"),
        ("cone", 0.0, EMERALD, "Cone (linear taper)"),
        ("log_horn", -2.45, GOLD, "Log horn r = e^(−βz)"),
    ]
    for prof, y_off, col, lbl in specs:
        res = trace_acrylic_caustic_rays(prof, num_rays=26, ior=1.49, bounces=5)
        b_z = [p[0] for p in res["boundary"]]
        b_r = [p[1] for p in res["boundary"]]
        ax.plot(b_z, [y_off + 0.85 * r for r in b_r], color=col, lw=1.35, alpha=0.85)
        ax.plot(b_z, [y_off - 0.85 * r for r in b_r], color=col, lw=1.35, alpha=0.85)
        for ray in res["rays"]:
            rz = [p[0] for p in ray]
            ry = [y_off + 0.85 * p[1] for p in ray]
            ax.plot(rz, ry, color=col, lw=0.65, alpha=0.22)
        ax.text(0.2, y_off + 0.96, lbl, color=col, fontsize=8.0, fontweight="bold", va="bottom")
    ax.set_xlim(-0.8, 12.2)
    ax.set_ylim(-3.8, 3.9)
    ax.set_yticks([])
    ax.set_xlabel("Axial distance z (acrylic n = 1.49)", color=MUTED, fontsize=9.2)
    ax.set_title("A · Geometric Optics: Ray Caustics by Taper", color=GOLD, fontsize=11.3, fontweight="bold", pad=10)
    ax.tick_params(colors=MUTED)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel B: |zeta(1/2 + it)|^2 dark fringes vs Prime-Slit diffraction |P(1/2+it)|^2
    ax = axes[0, 1]
    ax.set_facecolor(PANEL)
    ts = np.linspace(10.0, 52.0, 420)
    z2 = np.array([abs(zeta_euler_maclaurin(complex(0.5, float(t)), 24)) ** 2 for t in ts])
    p2 = np.array([abs(prime_slit_diffraction(float(t), max_p=500, sigma=0.5)) ** 2 for t in ts])
    z2_n = z2 / max(float(z2.max()), 1e-6)
    p2_n = p2 / max(float(p2.max()), 1e-6)
    ax.plot(ts, z2_n, color=EMERALD, lw=1.9, label="|ζ(½+it)|² (zeros = silence)")
    ax.plot(ts, p2_n, color=GOLD, lw=1.35, alpha=0.88, label="|P(½+it)|² (prime-slit peaks)")
    for idx, g in enumerate(RIEMANN_ZEROS_30):
        if g > 52.0:
            break
        ax.axvline(g, color=EMERALD, ls=":", lw=0.9, alpha=0.45)
        ax.text(g, 1.02, f"γ{idx+1}", ha="center", va="bottom", color=EMERALD, fontsize=7.0)
    ax.set_xlim(10.0, 52.0)
    ax.set_ylim(-0.02, 1.28)
    ax.set_xlabel("Imaginary height t", color=MUTED, fontsize=9.2)
    ax.set_ylabel("Normalized intensity", color=MUTED, fontsize=9.2)
    ax.set_title("B · Wave Optics: Destructive Zeros vs. Prime Slits", color=GOLD, fontsize=11.3, fontweight="bold", pad=10)
    ax.legend(loc="upper center", ncol=2, facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=7.8)
    ax.tick_params(colors=MUTED)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel C: Dual Zero-Slit Fourier prime reconstruction
    ax = axes[1, 0]
    ax.set_facecolor(PANEL)
    xs = np.linspace(1.5, 22.0, 520)
    spec = np.array([zero_slit_prime_spectrum(float(x), num_zeros=100) for x in xs])
    ax.plot(xs, spec, color=TEAL, lw=1.6, label="100-Zero Fourier Slits")
    ax.axhline(0.0, color=BORDER, lw=0.9)
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        val = zero_slit_prime_spectrum(float(p), num_zeros=100)
        ax.scatter([p], [val], color=GOLD, s=30, zorder=6)
        ax.text(p, val + 0.14, str(p), ha="center", va="bottom", color=GOLD, fontsize=7.8, fontweight="bold")
    ax.set_xlim(1.5, 22.0)
    ax.set_xlabel("x (constructive spikes at primes & powers)", color=MUTED, fontsize=9.2)
    ax.set_ylabel("Spectral amplitude", color=MUTED, fontsize=9.2)
    ax.set_title("C · Dual Reconstruction: Zero Slits Reveal Primes", color=GOLD, fontsize=11.3, fontweight="bold", pad=10)
    ax.legend(loc="upper right", facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=8.0)
    ax.tick_params(colors=MUTED)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    # Panel D: Dual Silence comparison (1/k One Ring vs ln n Optical Zeta)
    ax = axes[1, 1]
    ax.set_facecolor(PANEL)
    dual = dual_silence_comparison(n_max=50, t_max=50.0)
    ns = np.array(dual["n_values"])
    rets = np.array(dual["one_ring_returns"], dtype=float)
    r_norm = rets / max(float(rets.max()), 1.0)
    ax.bar(ns, r_norm, width=0.68, color=TEAL, alpha=0.58, label="One Ring 1/k returns (n)")
    for p in dual["prime_silences"]:
        ax.scatter([p], [0.02], color=EMERALD, s=22, zorder=6)
    t_map = 2.0 + (np.array(dual["t_values"]) - 10.0) * 48.0 / 40.0
    hz = np.abs(np.array(dual["hardy_z"]))
    hz_norm = hz / max(float(hz.max()), 1e-6)
    ax.plot(t_map, -hz_norm - 0.08, color=GOLD, lw=1.65, label="−|Hardy Z(t)| (t ∈ [10,50])")
    for g in dual["zeta_zeros"]:
        tx = 2.0 + (g - 10.0) * 48.0 / 40.0
        ax.scatter([tx], [-0.08], color=EMERALD, s=22, zorder=6)
    ax.axhline(0.0, color=BORDER, lw=1.0)
    ax.axhline(-0.08, color=BORDER, lw=0.7, ls="--")
    ax.set_xlim(1.0, 51.0)
    ax.set_ylim(-1.18, 1.15)
    ax.set_yticks([])
    ax.set_xlabel("n-space (top, emerald dots = primes)  /  mapped t-space (bottom, zeros)", color=MUTED, fontsize=8.8)
    ax.set_title("D · Dual Silence Observatory (1/k ↔ ln n)", color=GOLD, fontsize=11.3, fontweight="bold", pad=10)
    ax.legend(loc="upper left", facecolor=BG, edgecolor=BORDER, labelcolor=INK, fontsize=7.8)
    ax.tick_params(colors=MUTED)
    for sp_ in ax.spines.values():
        sp_.set_color(BORDER)

    out = OUT_DIR / "optical_caustics_vs_interference.png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    print(f"Saved {out} ({out.stat().st_size / 1024:.1f} KB)")


def _build_conformal_plate() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(14.4, 6.8), dpi=220, facecolor=BG)
    fig.suptitle(
        "Conformal ζ(σ + it) Web — Orthogonal Contours, Zeros & Critical-Point Saddles",
        color=INK,
        fontsize=14.8,
        fontweight="bold",
        y=0.968,
    )
    plt.subplots_adjust(left=0.06, right=0.965, top=0.87, bottom=0.11, wspace=0.20)

    saddles = find_zeta_saddles(42.0)

    def _draw_patch(ax: plt.Axes, s_lo: float, s_hi: float, t_lo: float, t_hi: float, nx: int, ny: int, title: str) -> None:
        ax.set_facecolor(PANEL)
        sv = np.linspace(s_lo, s_hi, nx)
        tv = np.linspace(t_lo, t_hi, ny)
        re = np.zeros((ny, nx))
        im = np.zeros((ny, nx))
        lm = np.zeros((ny, nx))
        for j, t in enumerate(tv):
            for i, s in enumerate(sv):
                z = zeta_euler_maclaurin(complex(float(s), float(t)), 24)
                re[j, i] = z.real
                im[j, i] = z.imag
                lm[j, i] = math.log1p(abs(z) ** 2)
        ax.imshow(lm, origin="lower", extent=[s_lo, s_hi, t_lo, t_hi], aspect="auto", cmap="cividis", alpha=0.45)
        levels = [-2.0, -1.5, -1.0, -0.5, 0.5, 1.0, 1.5, 2.0, 2.5]
        ax.contour(sv, tv, re, levels=levels, colors=TEAL, linewidths=0.72, alpha=0.68)
        ax.contour(sv, tv, re, levels=[0.0], colors=TEAL, linewidths=1.55, alpha=0.96)
        ax.contour(sv, tv, im, levels=levels, colors=GOLD, linewidths=0.72, alpha=0.68)
        ax.contour(sv, tv, im, levels=[0.0], colors=GOLD, linewidths=1.55, alpha=0.96)
        if s_lo <= 0.5 <= s_hi:
            ax.axvline(0.5, color=EMERALD, ls="--", lw=1.2, alpha=0.72)
        for idx, g in enumerate(RIEMANN_ZEROS_30):
            if t_lo <= g <= t_hi and s_lo <= 0.5 <= s_hi:
                ax.scatter([0.5], [g], color=EMERALD, s=46, zorder=8, edgecolors=BG, linewidths=0.7)
                ax.text(
                    0.5 - (s_hi - s_lo) * 0.035,
                    g,
                    f"γ{idx+1}",
                    color=EMERALD,
                    fontsize=8.0,
                    fontweight="bold",
                    ha="right",
                    va="center",
                    bbox={"facecolor": BG, "edgecolor": "none", "pad": 1.1, "alpha": 0.85},
                )
        for idx, (ss, tt) in enumerate(saddles):
            if s_lo <= ss <= s_hi and t_lo <= tt <= t_hi:
                ax.scatter([ss], [tt], marker="D", color=ROSE, s=56, zorder=9, edgecolors=BG, linewidths=0.8)
                ax.text(
                    ss + (s_hi - s_lo) * 0.03,
                    tt,
                    f"s{idx+1}",
                    color=ROSE,
                    fontsize=8.2,
                    fontweight="bold",
                    va="center",
                    bbox={"facecolor": BG, "edgecolor": "none", "pad": 1.1, "alpha": 0.85},
                )
        ax.set_xlabel("σ = Re(s)", color=MUTED, fontsize=9.5)
        ax.set_ylabel("t = Im(s)", color=MUTED, fontsize=9.5)
        ax.set_title(title, color=GOLD, fontsize=11.0, fontweight="bold", pad=10)
        ax.tick_params(colors=MUTED)
        for sp_ in ax.spines.values():
            sp_.set_color(BORDER)

    _draw_patch(axes[0], -0.10, 2.75, 10.0, 42.0, 96, 128, "Full Conformal Strip · Re ζ (cyan) ⊥ Im ζ (gold)")
    _draw_patch(axes[1], 0.15, 2.15, 27.5, 36.0, 96, 96, "Zoom: Saddle s₂ (1.287, 31.708) & Zeros γ₄, γ₅")

    out = OUT_DIR / "zeta_conformal_saddles_plate.png"
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    print(f"Saved {out} ({out.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    _build_caustics_vs_interference()
    _build_conformal_plate()


if __name__ == "__main__":
    main()
