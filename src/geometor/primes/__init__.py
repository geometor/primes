"""Public package interface for ``geometor.primes``."""

from __future__ import annotations

from .app import main, run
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

__version__ = "0.1.0"

__all__ = [
    "RIEMANN_ZEROS_30",
    "__version__",
    "andrica_diff_exact",
    "andrica_gap_bound",
    "are_ford_tangent",
    "build_ford_circles_model",
    "build_parabola_sieve_model",
    "build_phase_model",
    "build_pool_model",
    "chebyshev_psi_exact",
    "chebyshev_psi_spectral",
    "eratosthenes_primes",
    "farey_sequence",
    "ford_circle_params",
    "gaussian_moat_component",
    "is_eisenstein_prime",
    "is_gaussian_prime",
    "klauber_coords",
    "main",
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
    "ulam_coords",
    "verify_andrica",
    "verify_firoozbakht",
    "verify_legendre",
    "verify_oppermann",
]
