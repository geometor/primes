"""Unit tests for ``geometor.primes``."""

from __future__ import annotations

import math

import sympy as sp

from geometor.primes import (
    RIEMANN_ZEROS_30,
    andrica_diff_exact,
    andrica_gap_bound,
    are_ford_tangent,
    build_ford_circles_model,
    build_parabola_sieve_model,
    build_phase_model,
    build_pool_model,
    chebyshev_psi_exact,
    chebyshev_psi_spectral,
    eratosthenes_primes,
    farey_sequence,
    ford_circle_params,
    gaussian_moat_component,
    is_eisenstein_prime,
    is_gaussian_prime,
    klauber_coords,
    parabola_chord_intercept,
    phase_point_exact,
    prime_factors,
    proper_divisors,
    quadrance_exact,
    ripple_direction,
    ripple_radius_exact,
    run,
    sacks_polar_exact,
    silence_product_log,
    ulam_coords,
    verify_andrica,
    verify_firoozbakht,
    verify_legendre,
    verify_oppermann,
)


def _assert_no_floats(model: object) -> None:
    """Assert no SymPy ``Float`` atoms entered a :class:`geometor.model.Model`."""
    for el in model:  # type: ignore[attr-defined]
        assert not el.has(sp.Float), f"Unexpected sp.Float in {el}"


def test_one_ring_exact_radii_and_directions() -> None:
    """Verify exact rational radii and phase directions at beat 12 and 13."""
    assert ripple_radius_exact(2, 12) == 0
    assert ripple_direction(2, 12) == "return"
    assert ripple_radius_exact(8, 12) == sp.Rational(1, 2)
    assert ripple_direction(8, 12) == "rim"
    assert ripple_radius_exact(5, 12) == sp.Rational(2, 5)
    assert ripple_direction(5, 12) == "outward"
    assert ripple_radius_exact(7, 12) == sp.Rational(2, 7)
    assert ripple_direction(7, 12) == "inward"

    assert proper_divisors(12) == [2, 3, 4, 6]
    assert prime_factors(12) == [2, 3]
    assert proper_divisors(13) == []
    assert prime_factors(13) == []


def test_one_ring_phase_and_quadrance() -> None:
    """Verify phase points, quadrances, and silence product logs."""
    assert phase_point_exact(4, 12) == (sp.Integer(1), sp.Integer(0))
    assert quadrance_exact(4, 12) == 0
    assert quadrance_exact(2, 13) == 4
    assert quadrance_exact(3, 13) == 3

    assert silence_product_log(2) == 0.0
    assert silence_product_log(12) is None
    log_r13 = silence_product_log(13)
    assert log_r13 is not None
    assert math.isclose(math.exp(log_r13), 710.312738, rel_tol=1e-5)

    # Global peak at p=67 and first dip below 1 at p=167
    log_r67 = silence_product_log(67)
    log_r167 = silence_product_log(167)
    assert log_r67 is not None and log_r67 > 10.8
    assert log_r167 is not None and log_r167 < 0.0


def test_one_ring_models_zero_float() -> None:
    """Ensure GEOMETOR models stay 100% exact symbolic (no ``sp.Float``)."""
    pool_12 = build_pool_model(12)
    phase_13 = build_phase_model(13)
    _assert_no_floats(pool_12)
    _assert_no_floats(phase_13)


def test_parabola_sieve_and_eratosthenes() -> None:
    """Verify Sieve of Eratosthenes and Matiyasevich-Stechkin parabola sieve."""
    assert eratosthenes_primes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert parabola_chord_intercept(2, 3) == sp.Integer(6)
    assert parabola_chord_intercept(3, 5) == sp.Integer(15)
    assert parabola_chord_intercept(4, 4) == sp.Integer(16)

    sieve_model = build_parabola_sieve_model(12)
    _assert_no_floats(sieve_model)


def test_spirals_and_complex_primes() -> None:
    """Verify Ulam, Klauber, Sacks, Gaussian, and Eisenstein primes."""
    assert ulam_coords(1) == (0, 0)
    assert ulam_coords(2) == (1, 0)
    assert ulam_coords(3) == (1, 1)
    assert ulam_coords(4) == (0, 1)
    assert ulam_coords(5) == (-1, 1)
    assert ulam_coords(9) == (1, -1)

    assert klauber_coords(1) == (0, 1)
    assert klauber_coords(3) == (0, 2)
    assert klauber_coords(7) == (0, 3)
    assert klauber_coords(43) == (0, 7)

    r, theta = sacks_polar_exact(9)
    assert r == sp.Integer(3)
    assert theta == 6 * sp.pi

    assert is_gaussian_prime(1, 1)
    assert is_gaussian_prime(3, 0)
    assert not is_gaussian_prime(2, 0)
    assert not is_gaussian_prime(5, 0)

    assert is_eisenstein_prime(2, 0)
    assert is_eisenstein_prime(2, 1)
    assert not is_eisenstein_prime(7, 0)


def test_gap_conjectures() -> None:
    """Verify exact Andrica expressions and finite checks for gap conjectures."""
    assert andrica_diff_exact(4) == sp.sqrt(11) - sp.sqrt(7)
    assert andrica_gap_bound(7) == 2 * sp.sqrt(7) + 1

    ok, argmax_n, max_diff = verify_andrica(200)
    assert ok is True
    assert argmax_n == 4
    assert math.isclose(max_diff, math.sqrt(11) - math.sqrt(7), rel_tol=1e-9)

    assert verify_legendre(100) is True
    assert verify_oppermann(100) is True
    assert verify_firoozbakht(200) is True


def test_cli_run() -> None:
    """Verify the CLI runs cleanly and returns exit code 0."""
    assert run(["--check", "12", "--andrica-max", "50"]) == 0
    assert run(["--check", "13", "--andrica-max", "50"]) == 0


def test_ford_circles_and_farey() -> None:
    """Verify Farey sequences, Ford tangency, and zero-float symbolic models."""
    seq = farey_sequence(4)
    assert seq == [
        sp.Rational(0, 1),
        sp.Rational(1, 4),
        sp.Rational(1, 3),
        sp.Rational(1, 2),
        sp.Rational(2, 3),
        sp.Rational(3, 4),
        sp.Rational(1, 1),
    ]
    assert ford_circle_params(sp.Rational(1, 3)) == (
        sp.Rational(1, 3),
        sp.Rational(1, 18),
        sp.Rational(1, 18),
    )
    assert are_ford_tangent(sp.Rational(1, 3), sp.Rational(1, 2))
    assert are_ford_tangent(sp.Rational(1, 4), sp.Rational(1, 3))
    assert not are_ford_tangent(sp.Rational(1, 4), sp.Rational(1, 2))

    ford_model = build_ford_circles_model(5)
    _assert_no_floats(ford_model)


def test_gaussian_moat_component() -> None:
    """Verify BFS moat island for step <= sqrt(2) stays trapped within radius < 12."""
    comp = gaussian_moat_component(math.sqrt(2), max_norm=400)
    assert (1, 1) in comp
    max_r = max(math.hypot(a, b) for a, b in comp)
    assert max_r < 12.0


def test_riemann_spectral_psi() -> None:
    """Verify exact Chebyshev psi(13) and 30-zero spectral agreement."""
    assert len(RIEMANN_ZEROS_30) == 30
    expected = math.log(2) + math.log(3) + math.log(2) + math.log(5) + math.log(7)
    expected += math.log(2) + math.log(3) + math.log(11) + math.log(13)
    psi_13 = chebyshev_psi_exact(13)
    assert math.isclose(psi_13, expected, rel_tol=1e-12)
    approx = chebyshev_psi_spectral(13.5, num_zeros=30)
    assert math.isclose(approx, psi_13, rel_tol=0.15)
