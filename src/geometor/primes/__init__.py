"""Public package interface for ``geometor.primes``."""

from __future__ import annotations

from .app import main, run
from .bridges import (
    build_hyperbola_triad_model,
    divisor_hyperbola_pairs,
    franel_discrepancy,
    inspect_integer_across_worlds,
)
from .ford import (
    are_ford_tangent,
    build_ford_circles_model,
    farey_sequence,
    ford_circle_params,
)
from .gaps import (
    andrica_diff_exact,
    andrica_gap_bound,
    verify_andrica,
    verify_firoozbakht,
    verify_legendre,
    verify_oppermann,
)
from .jagged_surface import (
    atg_birth,
    atg_completed_volume_exact,
    atg_diameter_budget,
    atg_integer_ruler,
    atg_last_return,
    build_atg_kz_model,
    jagged_depth,
    jagged_profile,
    jagged_roughness,
    odd_return_count,
    tilted_ruler_next,
)
from .one_ring import (
    build_phase_model,
    build_pool_model,
    phase_point_exact,
    prime_factors,
    proper_divisors,
    quadrance_exact,
    ripple_direction,
    ripple_radius_exact,
    silence_product_log,
)
from .sieves import (
    build_parabola_sieve_model,
    eratosthenes_primes,
    parabola_chord_intercept,
)
from .spectral import (
    RIEMANN_ZEROS_30,
    chebyshev_psi_exact,
    chebyshev_psi_spectral,
)
from .spirals import (
    gaussian_moat_component,
    is_eisenstein_prime,
    is_gaussian_prime,
    klauber_coords,
    sacks_polar_exact,
    ulam_coords,
)

__version__ = "0.3.0"

__all__ = [
    "RIEMANN_ZEROS_30",
    "__version__",
    "andrica_diff_exact",
    "andrica_gap_bound",
    "are_ford_tangent",
    "atg_birth",
    "atg_completed_volume_exact",
    "atg_diameter_budget",
    "atg_integer_ruler",
    "atg_last_return",
    "build_atg_kz_model",
    "build_ford_circles_model",
    "build_hyperbola_triad_model",
    "build_parabola_sieve_model",
    "build_phase_model",
    "build_pool_model",
    "chebyshev_psi_exact",
    "chebyshev_psi_spectral",
    "divisor_hyperbola_pairs",
    "eratosthenes_primes",
    "farey_sequence",
    "ford_circle_params",
    "franel_discrepancy",
    "gaussian_moat_component",
    "inspect_integer_across_worlds",
    "is_eisenstein_prime",
    "is_gaussian_prime",
    "jagged_depth",
    "jagged_profile",
    "jagged_roughness",
    "klauber_coords",
    "main",
    "odd_return_count",
    "parabola_chord_intercept",
    "phase_point_exact",
    "prime_factors",
    "proper_divisors",
    "quadrance_exact",
    "ripple_direction",
    "ripple_radius_exact",
    "run",
    "sacks_polar_exact",
    "silence_product_log",
    "tilted_ruler_next",
    "ulam_coords",
    "verify_andrica",
    "verify_firoozbakht",
    "verify_legendre",
    "verify_oppermann",
]
