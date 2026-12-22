"""Mint the bespoke sacred emblem medallion for ``geometor/primes``.

Combines three prime-geometry motifs inside GEOMETOR's unified ``R = 68``
graduated astrolabe seal:

1. **Concentric One-Ring Pool Ripples (Beat 13 silence)** — crisp ``detail``
   circles at exact rational radii ``1/12, 1/6, 1/4, 1/3, 2/5, 4/9`` scaled
   inside the receptacle around a clear silent center.
2. **Sacks Square-Root Prime Spiral (``n = 1..89``)** — continuous polar
   Archimedean backbone ``r ~ sqrt(n), theta = -2*pi*sqrt(n)`` placing every
   perfect square on the positive horizontal ``primary`` ray, with composite
   dots and luminous ``golden`` ringed jewels marking all 24 primes up to 89.
3. **Silent Center Circumpunct (``O``)** — double-ringed golden core echoing
   Mac Baconai's emblem and the origin of all ripple emissions.

Outputs directly to ``docsrc/_static/{medallion.svg,logo.png,favicon.ico}``.
"""

from __future__ import annotations

import math
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import sympy as sp
import weasyprint
from PIL import Image, ImageDraw

_REPO_ROOT = Path(__file__).resolve().parents[1]
_PRESS_SRC = _REPO_ROOT.parent / "press" / "src"
if str(_PRESS_SRC) not in sys.path:
    sys.path.insert(0, str(_PRESS_SRC))

from geometor.press.portraits import (  # noqa: E402
    MED_CX,
    MED_CY,
    MED_R,
    RIM_R,
    MedallionBuilder,
    polar,
    render_medallion_coin_svg,
)

STATIC_DIR = _REPO_ROOT / "docsrc" / "_static"

__all__ = [
    "build_primes_elements",
    "main",
]


def _add_astrolabe_seal(mb: MedallionBuilder, r_seal: float) -> None:
    """Add the unified GEOMETOR Emblem Pantheon scaffold and graduated astrolabe seal."""
    ox, oy = MED_CX, MED_CY
    r_bezel = r_seal + 4.8

    mb.add_circle("scaffold", ox, oy, MED_R, clip=False)
    for r in (78.0, 52.0, 26.0):
        mb.add_circle("scaffold", ox, oy, r)
    mb.add_line("scaffold", ox, oy - MED_R, ox, oy + MED_R)
    mb.add_line("scaffold", ox - MED_R, oy, ox + MED_R, oy)
    for deg in (45.0, 135.0, 225.0, 315.0):
        p_in = polar(ox, oy, 78.0, deg)
        p_out = polar(ox, oy, MED_R, deg)
        mb.add_line("scaffold", p_in[0], p_in[1], p_out[0], p_out[1])

    mb.add_circle("primary", ox, oy, r_seal)
    mb.add_circle("detail", ox, oy, r_bezel)

    for k in range(36):
        deg = float(k * 10)
        if k % 9 == 0:
            p1 = polar(ox, oy, r_seal, deg)
            p2 = polar(ox, oy, r_bezel + 3.2, deg)
            mb.add_line("golden", p1[0], p1[1], p2[0], p2[1])
            tip = polar(ox, oy, r_bezel + 4.8, deg)
            mb.add_circle("golden", tip[0], tip[1], 1.15, filled=True)
        elif k % 3 == 0:
            p1 = polar(ox, oy, r_seal, deg)
            p2 = polar(ox, oy, r_bezel + 1.4, deg)
            mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])
        else:
            p1 = polar(ox, oy, r_seal + 1.1, deg)
            p2 = polar(ox, oy, r_bezel, deg)
            mb.add_line("detail", p1[0], p1[1], p2[0], p2[1])


def build_primes_elements() -> dict[str, list[dict[str, Any]]]:
    """Build the 4-layer sacred emblem medallion for ``geometor/primes``.

    Returns:
        Dictionary mapping canonical layers (``scaffold``, ``golden``,
        ``detail``, ``primary``) to lists of primitive geometry entries.
    """
    mb = MedallionBuilder()
    ox, oy = MED_CX, MED_CY
    r_seal = 68.0
    _add_astrolabe_seal(mb, r_seal)

    # Positive real axis ray marking Sacks perfect squares (1, 4, 9, ..., 81)
    mb.add_line("detail", ox + 5.2, oy, ox + 62.0, oy)

    # 1. Exact rational Beat 13 silent-center pool ripples (subtle scaffold rings)
    beat13_radii = (1 / 12, 1 / 6, 1 / 4, 1 / 3, 2 / 5, 4 / 9)
    for frac in beat13_radii:
        mb.add_circle("scaffold", ox, oy, frac * 124.0)

    # 2. Silky-smooth continuous Sacks spiral backbone (uniform in sqrt(u))
    n_max = 89
    r_max = 60.0
    sqrt_max = math.sqrt(n_max)
    steps = 720
    prev_pt: tuple[float, float] | None = None
    for s in range(steps + 1):
        su = 1.0 + (sqrt_max - 1.0) * (s / steps)
        ru = r_max * su / sqrt_max
        ang = -2.0 * math.pi * su
        pt = (ox + ru * math.cos(ang), oy + ru * math.sin(ang))
        if prev_pt is not None:
            mb.add_line("detail", prev_pt[0], prev_pt[1], pt[0], pt[1])
        prev_pt = pt

    # 3. Integer lattice points & luminous golden prime jewels (1..89)
    for n in range(1, n_max + 1):
        rn = r_max * math.sqrt(n) / sqrt_max
        ang = -2.0 * math.pi * math.sqrt(n)
        px = ox + rn * math.cos(ang)
        py = oy + rn * math.sin(ang)
        if bool(sp.isprime(n)):
            # Radiant golden ringed jewel for each prime
            mb.add_circle("golden", px, py, 2.55)
            mb.add_circle("golden", px, py, 1.25, filled=True)
        else:
            mb.add_circle("detail", px, py, 0.85, filled=True)

    # 4. Silent center circumpunct (O)
    mb.add_circle("golden", ox, oy, 5.2)
    mb.add_circle("golden", ox, oy, 2.0, filled=True)

    return mb.layers


def _render_coin_png_and_ico(
    layers: dict[str, list[dict[str, Any]]],
    logo_png: Path,
    favicon_ico: Path,
    size: int = 512,
) -> None:
    """Render a transparent-exterior circular dark medallion PNG and multi-size ICO."""
    svg_dark = render_medallion_coin_svg(layers, theme="dark")
    hi_size = size * 2
    html = (
        "<!doctype html><html><head><style>"
        f"@page {{ size: {hi_size}px {hi_size}px; margin: 0; }}"
        "html, body { margin: 0; padding: 0; background: #0d1017; }"
        f"svg {{ display: block; width: {hi_size}px; height: {hi_size}px; }}"
        "</style></head><body>"
        f"{svg_dark}"
        "</body></html>"
    )
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        pdf_path = tmp_path / "coin.pdf"
        png_prefix = tmp_path / "coin"
        weasyprint.HTML(string=html).write_pdf(str(pdf_path))
        subprocess.run(
            ["pdftoppm", "-png", "-r", "96", "-singlefile", str(pdf_path), str(png_prefix)],
            check=True,
            capture_output=True,
        )
        raw = Image.open(f"{png_prefix}.png").convert("RGBA")
        if raw.size != (hi_size, hi_size):
            raw = raw.resize((hi_size, hi_size), Image.Resampling.LANCZOS)

        mask_scale = 2
        m_size = hi_size * mask_scale
        mask_hi = Image.new("L", (m_size, m_size), 0)
        draw = ImageDraw.Draw(mask_hi)
        radius_frac = min(0.992, (RIM_R + 0.8) / 100.0)
        pad = (1.0 - radius_frac) * 0.5 * m_size
        draw.ellipse((pad, pad, m_size - pad, m_size - pad), fill=255)
        mask = mask_hi.resize((hi_size, hi_size), Image.Resampling.LANCZOS)
        raw.putalpha(mask)

        final_logo = raw.resize((size, size), Image.Resampling.LANCZOS)
        logo_png.parent.mkdir(parents=True, exist_ok=True)
        final_logo.save(logo_png, format="PNG", optimize=True)

        favicon_ico.parent.mkdir(parents=True, exist_ok=True)
        final_logo.save(
            favicon_ico,
            format="ICO",
            sizes=[(16, 16), (32, 32), (48, 48), (64, 64)],
        )


def main() -> None:
    """Mint ``medallion.svg``, ``logo.png``, and ``favicon.ico`` for ``geometor/primes``."""
    STATIC_DIR.mkdir(parents=True, exist_ok=True)
    layers = build_primes_elements()

    svg_path = STATIC_DIR / "medallion.svg"
    svg_path.write_text(render_medallion_coin_svg(layers, theme="dark"), encoding="utf-8")

    logo_png = STATIC_DIR / "logo.png"
    favicon_ico = STATIC_DIR / "favicon.ico"
    _render_coin_png_and_ico(layers, logo_png, favicon_ico, size=512)

    print(f"Wrote {svg_path} ({svg_path.stat().st_size:,} bytes)")
    print(f"Wrote {logo_png} ({logo_png.stat().st_size:,} bytes)")
    print(f"Wrote {favicon_ico} ({favicon_ico.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
