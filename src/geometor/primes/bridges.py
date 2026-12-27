"""Cross-family geometric bridges uniting all 13 models in ``geometor.primes``.

Connects the three structural invariants shared across Families 01–05:

1. **The Divisor Hyperbola Triad** (``P.1 ↔ P.5 ↔ P.13``): exact factorizations
   ``(k, m)`` on ``k*m = n`` underlying One Ring returns, Matiyasevich–Stechkin
   parabolic chords, and Mac Baconai's 3D ATG solid ``K_n``.
2. **The Square-Root Clock** (``P.6–P.8 ↔ P.9–P.10 ↔ P.13``): Sacks revolutions,
   Legendre/Andrica intervals, and ATG column births / zero-area roof collapses.
3. **The Rational-to-Spectral Bridge** (``P.2 ↔ P.3 ↔ P.12``): Franel–Landau
   Farey discrepancy (equivalent to RH) linking Ford circles and Euler phase
   fractions to Riemann's explicit formula.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Any

import sympy as sp

from .ford import farey_sequence, ford_prime_comb, ford_water_drops
from .goldbach import goldbach_pairs
from .hpim import (
    hpim_continuous_area,
    hpim_divisor_jump,
    hpim_lattice_count,
    hpim_page8_residual_identity,
    hpim_residual,
)
from .jagged_surface import (
    atg_completed_volume_exact,
    atg_diameter_budget,
    atg_integer_ruler,
    jagged_depth,
    jagged_roughness,
    odd_return_count,
    tilted_ruler_next,
)
from .mertens import mertens_M, mobius_mu
from .modular import is_primitive_root
from .one_ring import prime_factors, proper_divisors, silence_product_log
from .spectral import chebyshev_psi_exact, chebyshev_psi_spectral
from .spirals import (
    GOLDEN_RATIO,
    is_eisenstein_prime,
    is_gaussian_prime,
    klauber_coords,
    ulam_coords,
)

if TYPE_CHECKING:
    from geometor.model import Model

__all__ = [
    "build_hyperbola_triad_model",
    "divisor_hyperbola_pairs",
    "franel_discrepancy",
    "inspect_integer_across_worlds",
]


def divisor_hyperbola_pairs(n: int) -> list[tuple[int, int]]:
    """Return all ordered integer pairs ``(k, m)`` with ``2 <= k <= m`` and ``k*m == n``.

    Empty if and only if ``n`` is prime (for ``n >= 2``).
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    lim = math.isqrt(n)
    return [(k, n // k) for k in range(2, lim + 1) if n % k == 0]


def franel_discrepancy(max_q: int) -> float:
    """Compute the Franel–Landau Farey spacing discrepancy for order ``max_q``.

    For ``F_Q = {r_0 = 0 < r_1 < ... < r_M = 1}`` with ``M = |F_Q| - 1``, returns
    ``sum_{j=1}^{M} |r_j - j / M|``. By Franel–Landau (1924), the Riemann Hypothesis
    is equivalent to ``D_F(Q) = O(Q^(1/2 + eps))`` for every ``eps > 0``.
    """
    seq = farey_sequence(max_q)
    m_count = len(seq) - 1
    total = sp.Rational(0)
    for j in range(1, m_count + 1):
        total += abs(seq[j] - sp.Rational(j, m_count))
    return float(total)


def build_hyperbola_triad_model(n: int) -> Model:
    """Build an exact symbolic ``k``–``m`` divisor-hyperbola model at integer ``n``.

    Places the parabolic birth diagonal ``k = m``, all exact divisor points
    ``(k, m)`` on ``k*m = n``, and their axis projections ``(k, 0)`` and ``(0, m)``.
    Contains zero ``sp.Float`` values.
    """
    if n < 6:
        raise ValueError("n must be >= 6")
    from geometor.model import Model

    h = math.isqrt(n)
    model = Model(name=f"hyperbola_triad_{n}", auto_intersect=False)
    origin = model.given_point(sp.Integer(0), sp.Integer(0), ID="O")
    diag_start = model.given_point(sp.Integer(2), sp.Integer(2), ID="D_2")
    diag_end = model.given_point(sp.Integer(h), sp.Integer(h), ID=f"D_{h}")
    if h > 2:
        model.set_segment(diag_start, diag_end, ID="birth_diag", classes=["given"])
    else:
        model.set_segment(origin, diag_start, ID="birth_diag", classes=["given"])

    for k, m in divisor_hyperbola_pairs(n):
        pt = model.set_point(sp.Integer(k), sp.Integer(m), ID=f"H_{k}_{m}", classes=["contact"])
        kx = model.set_point(sp.Integer(k), sp.Integer(0), ID=f"kx_{k}", guide=True)
        my = model.set_point(sp.Integer(0), sp.Integer(m), ID=f"my_{m}", guide=True)
        model.set_segment(pt, kx, ID=f"drop_k_{k}", classes=["projection"])
        model.set_segment(pt, my, ID=f"drop_m_{m}", classes=["projection"])

    return model


def inspect_integer_across_worlds(n: int) -> dict[str, Any]:
    """Return a unified multi-family ledger for integer ``n >= 13`` across P.1–P.13."""
    if n < 13:
        raise ValueError("n must be >= 13")

    is_p = bool(sp.isprime(n))
    h = math.isqrt(n)
    is_sq = h * h == n
    pairs = divisor_hyperbola_pairs(n)
    prev_p = int(sp.prevprime(n))
    next_p = int(sp.nextprime(n))
    root_n = math.sqrt(n)

    factors = sp.factorint(n)
    vm_jump = math.log(next(iter(factors))) if len(factors) == 1 else 0.0

    _, big_h, ruler_tip = atg_integer_ruler(n)
    jagged_info: dict[str, Any] = {
        "h": h,
        "H": big_h,
        "ruler_tip": ruler_tip,
        "roof_collapses_to_point": is_sq and bool(sp.isprime(h)),
        "completed_volume": float(atg_completed_volume_exact(n)),
        "diameter_budget": atg_diameter_budget(n),
    }
    if n % 2 == 1:
        jagged_info.update(
            {
                "depth_D": jagged_depth(n),
                "tilted_ruler_T": tilted_ruler_next(n),
                "roughness_R": jagged_roughness(n),
                "odd_return_count": odd_return_count(n),
            }
        )

    if n <= 2000:
        comb = ford_prime_comb(n)
        drops = ford_water_drops(n)
        fresh_count = sum(1 for row in comb if bool(row["is_fresh"]))
        eclipsed_count = len(comb) - fresh_count
        water_zero_returns = [int(row["k"]) for row in drops if bool(row["is_zero_return"])]  # type: ignore[arg-type]
    else:
        fresh_count = int(sp.totient(n))
        eclipsed_count = (n - 1) - fresh_count
        water_zero_returns = proper_divisors(n)

    hpim_info = hpim_page8_residual_identity(n)
    hpim_j = hpim_divisor_jump(n)

    return {
        "n": n,
        "primality": {
            "is_prime": is_p,
            "is_perfect_square": is_sq,
            "proper_divisors": proper_divisors(n),
            "prime_factors": prime_factors(n),
        },
        "hyperbola_pairs": pairs,
        "one_ring": {
            "returning_waves": proper_divisors(n),
            "log_silence_product": silence_product_log(n),
        },
        "ford_correspondence": {
            "fresh_count": fresh_count,
            "eclipsed_count": eclipsed_count,
            "water_zero_returns": water_zero_returns,
            "is_unbroken_comb": eclipsed_count == 0,
        },
        "parabola_sieve": {
            "hitting_chords": pairs,
            "is_untouched": is_p,
        },
        "spirals": {
            "klauber": klauber_coords(n),
            "ulam": ulam_coords(n),
            "sacks_root": root_n,
            "sacks_turn_frac": root_n - math.floor(root_n),
            "polar_mod_44": n % 44,
            "polar_mod_44_coprime": math.gcd(n, 44) == 1,
            "polar_mod_710": n % 710,
            "polar_mod_710_coprime": math.gcd(n, 710) == 1,
            "vogel_turn_frac": (n * (2.0 - GOLDEN_RATIO)) % 1.0,
        },
        "gaps": {
            "square_bracket": (h * h, (h + 1) ** 2),
            "at_square_boundary": is_sq,
            "prev_prime": prev_p,
            "next_prime": next_p,
            "andrica_diff": math.sqrt(next_p) - math.sqrt(n if is_p else prev_p),
        },
        "jagged_surface": jagged_info,
        "hpim": {
            "A": hpim_continuous_area(float(n)),
            "L": hpim_lattice_count(n),
            "R": hpim_residual(n),
            "J": hpim_j,
            "is_volume_plateau": hpim_j == 0,
            "page8_delta_sum": hpim_info["delta_sum"],
        },
        "hofstadter": {
            "band_count_at_1_over_n": n,
            "one_ring_potential_identity": True,
        },
        "mertens": {
            "mu": mobius_mu(n),
            "M": mertens_M(n),
        },
        "modular": {
            "mod_6_coprime": math.gcd(n, 6) == 1,
            "mod_30_coprime": math.gcd(n, 30) == 1,
            "mod_210_coprime": math.gcd(n, 210) == 1,
            "is_2_primitive_root": is_primitive_root(2, n) if is_p else False,
        },
        "apollonian": {
            "ford_strip_bend": 2 * n * n,
            "gaussian_splits": n % 4 == 1,
        },
        "goldbach": {
            "even_target": (n if n % 2 == 0 else n + 1),
            "pair_count": len(gb_pairs := goldbach_pairs(n if n % 2 == 0 else n + 1)),
            "sample_pair": gb_pairs[0] if gb_pairs else None,
        },
        "complex_lattices": {
            "gaussian_inert": is_gaussian_prime(n, 0),
            "eisenstein_inert": is_eisenstein_prime(n, 0),
        },
        "spectral": {
            "psi_exact": chebyshev_psi_exact(n),
            "psi_spectral_30": chebyshev_psi_spectral(float(n) + 0.5, num_zeros=30),
            "von_mangoldt_jump": vm_jump,
        },
    }
