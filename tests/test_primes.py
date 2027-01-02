"""Unit tests for ``geometor.primes``."""

from __future__ import annotations

import math

import sympy as sp

from geometor.primes import (
    GOLDEN_ANGLE,
    RIEMANN_ZEROS_30,
    RIEMANN_ZEROS_100,
    TWIN_PRIME_CONSTANT,
    andrica_diff_exact,
    andrica_gap_bound,
    apollonian_gasket_strip,
    are_ford_spheres_tangent,
    are_ford_tangent,
    atg_birth,
    atg_completed_volume_exact,
    atg_diameter_budget,
    atg_integer_ruler,
    atg_last_return,
    build_apollonian_ford_model,
    build_atg_kz_model,
    build_elliptic_pool_model,
    build_ford_circles_model,
    build_gap_triangle_model,
    build_hpim_stone_water_model,
    build_hyperbola_triad_model,
    build_parabola_sieve_model,
    build_phase_model,
    build_pool_model,
    build_primorial_wheel_model,
    build_stern_brocot_model,
    build_ulam_spiral_model,
    chebyshev_psi_exact,
    chebyshev_psi_spectral,
    clock_energy_release_exact,
    combined_gap_aura,
    cyclic_quad_invariants,
    descartes_fourth_bend,
    dirichlet_phasor_chain,
    divisor_hyperbola_pairs,
    dual_silence_comparison,
    elliptic_wave_returns,
    eratosthenes_primes,
    even_zeta_energy_bank_exact,
    farey_exponential_sum,
    farey_mediant,
    farey_sequence,
    fibonacci_parastichy_survival,
    find_zeta_saddles,
    ford_circle_params,
    ford_prime_comb,
    ford_water_drops,
    franel_discrepancy,
    gap_tetrahedron_invariants,
    gap_triangle_invariants,
    gaussian_ford_spheres,
    gaussian_moat_component,
    goldbach_comet_series,
    goldbach_count,
    goldbach_hardy_littlewood_estimate,
    goldbach_pairs,
    gue_wigner_surmise,
    hardy_Z_approx,
    harper_potential_quadrance_exact,
    hofstadter_bands,
    hofstadter_butterfly_points,
    hofstadter_ford_gap_triples,
    hofstadter_level_spacings,
    hpim_continuous_area,
    hpim_divisor_jump,
    hpim_lattice_count,
    hpim_log_coords,
    hpim_page8_residual_identity,
    hpim_residual,
    hpim_tip_shortfall_exact,
    inspect_integer_across_worlds,
    is_eisenstein_prime,
    is_gaussian_prime,
    is_primitive_root,
    jagged_depth,
    jagged_profile,
    jagged_roughness,
    klauber_coords,
    mertens_M,
    mobius_mu,
    modular_multiplication_chords,
    montgomery_pair_correlation,
    multiplicative_order,
    odd_return_count,
    parabola_chord_intercept,
    phase_point_exact,
    pi_convergent_arm_families,
    poincare_disk_map,
    poisson_spacing_density,
    polar_prime_coords,
    prime_factors,
    prime_slit_diffraction,
    primitive_roots,
    primorial,
    primorial_wheel_spokes,
    pronic_first_return,
    proper_divisors,
    quadrance_exact,
    redheffer_matrix,
    relative_prime_gap_reach_exact,
    riemann_siegel_theta,
    ripple_direction,
    ripple_radius_exact,
    run,
    sacks_polar_exact,
    scan_gap_triangles,
    scan_prime_simplices,
    silence_product_log,
    spiral_residue_arms,
    stern_brocot_tree,
    tilted_ruler_next,
    trace_acrylic_caustic_rays,
    twin_focus_silence_exact,
    twin_ring_mirror_silence,
    ulam_coords,
    unfolded_zeta_spacings,
    verify_andrica,
    verify_firoozbakht,
    verify_legendre,
    verify_oppermann,
    vogel_coords,
    vogel_polar_exact,
    zero_slit_prime_spectrum,
    zeta_euler_maclaurin,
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


def test_jagged_surface_ledger_and_model() -> None:
    """Verify ATG Andrica & Jagged Surface invariants against the 29-page notebook."""
    assert atg_birth(10) == (sp.Integer(10), sp.Integer(10), sp.Integer(100))
    assert atg_last_return(10, 113) == (sp.Integer(10), sp.Integer(11), sp.Integer(110))

    t113 = float(atg_completed_volume_exact(113))
    assert math.isclose(t113, 5447.332672, abs_tol=1e-5)
    assert math.isclose(atg_diameter_budget(113), 3421.7697, abs_tol=1e-3)

    assert atg_integer_ruler(113) == (10, 11, (10, 11, 110))
    assert atg_integer_ruler(523) == (22, 23, (22, 23, 506))

    prof = jagged_profile(113)
    assert [row[0] for row in prof] == [3, 5, 7, 9, 11]
    assert [row[1] for row in prof] == [111, 105, 105, 99, 99]
    assert [row[2] for row in prof] == [117, 115, 119, 117, 121]
    assert [row[3] for row in prof] == [False, False, False, False, True]

    assert jagged_depth(113) == 14
    assert tilted_ruler_next(115) == 117
    assert tilted_ruler_next(125) == 129
    assert odd_return_count(127) == 0
    assert odd_return_count(135) == 3

    roughness = [jagged_roughness(t) for t in range(113, 129, 2)]
    assert roughness == [12, 20, 42, 26, 12, 18, 14, 14]

    for p in (13, 113, 523, 1009):
        h = math.isqrt(p)
        d = jagged_depth(p)
        assert 2 * h - 6 * math.sqrt(2 * h) <= d <= 2 * h

    kz_model = build_atg_kz_model(113)
    _assert_no_floats(kz_model)


def test_bridges_crossroads_and_franel() -> None:
    """Verify hyperbola pairs, Franel-Landau discrepancy, and 13-world inspector."""
    assert divisor_hyperbola_pairs(12) == [(2, 6), (3, 4)]
    assert divisor_hyperbola_pairs(13) == []

    assert math.isclose(franel_discrepancy(1), 0.0, abs_tol=1e-12)
    assert math.isclose(franel_discrepancy(4), 1.0 / 6.0, rel_tol=1e-12)
    assert franel_discrepancy(10) > 0.0

    w113 = inspect_integer_across_worlds(113)
    assert w113["primality"]["is_prime"] is True
    assert w113["jagged_surface"]["H"] == 11
    assert w113["jagged_surface"]["depth_D"] == 14
    assert w113["complex_lattices"]["gaussian_inert"] is False
    assert w113["ford_correspondence"]["is_unbroken_comb"] is True
    assert w113["ford_correspondence"]["fresh_count"] == 112
    assert w113["ford_correspondence"]["eclipsed_count"] == 0
    assert w113["ford_correspondence"]["water_zero_returns"] == []
    assert w113["hpim"]["J"] == 0
    assert w113["hpim"]["is_volume_plateau"] is True

    w121 = inspect_integer_across_worlds(121)
    assert w121["gaps"]["at_square_boundary"] is True
    assert w121["jagged_surface"]["roof_collapses_to_point"] is True

    w127 = inspect_integer_across_worlds(127)
    assert w127["primality"]["is_prime"] is True
    assert w127["complex_lattices"]["gaussian_inert"] is True

    w6251 = inspect_integer_across_worlds(6251)
    assert w6251["jagged_surface"]["odd_return_count"] == 3
    assert w6251["hyperbola_pairs"] == [(7, 893), (19, 329), (47, 133)]
    assert w6251["ford_correspondence"]["is_unbroken_comb"] is False
    assert w6251["ford_correspondence"]["water_zero_returns"] == [7, 19, 47, 133, 329, 893]
    assert w6251["hpim"]["is_volume_plateau"] is False
    assert w6251["hpim"]["J"] == 6

    _assert_no_floats(build_hyperbola_triad_model(12))
    _assert_no_floats(build_hyperbola_triad_model(120))


def test_hpim_stone_water_and_page8_identity() -> None:
    """Verify HPIM Stone count, Water residual, Page 8 identity, and zero-float model."""
    # Ordered pairs (k, m) with k, m >= 2 and k*m <= 12:
    # (2,2..6)=5, (3,2..4)=3, (4,2..3)=2, (5,2)=1, (6,2)=1 -> total 12
    assert hpim_lattice_count(12) == 12
    assert hpim_lattice_count(13) == 12
    assert hpim_divisor_jump(12) == 4
    assert hpim_divisor_jump(13) == 0

    for n in (12, 13, 113, 121, 523):
        info = hpim_page8_residual_identity(n)
        assert math.isclose(info["R"], hpim_residual(n), rel_tol=1e-12)
        assert math.isclose(info["A"], hpim_continuous_area(float(n)), rel_tol=1e-12)
        assert info["abs_error"] < 1e-12

    assert hpim_tip_shortfall_exact(5, 12) == sp.Rational(2, 5)
    assert hpim_tip_shortfall_exact(4, 12) == sp.Integer(0)

    u, v, w = hpim_log_coords(7, 893)
    assert math.isclose(u + v, math.log(6251), rel_tol=1e-12)
    assert math.isclose(w, math.log(6251), rel_tol=1e-12)

    _assert_no_floats(build_hpim_stone_water_model(113))


def test_ford_prime_comb_and_water_drops() -> None:
    """Verify Ford Prime Comb and Water Drops distinguish composite 12 from prime 13."""
    comb_12 = ford_prime_comb(12)
    assert len(comb_12) == 11
    fresh_12 = [row["k"] for row in comb_12 if row["is_fresh"]]
    eclipsed_12 = [row["k"] for row in comb_12 if not row["is_fresh"]]
    assert fresh_12 == [1, 5, 7, 11]
    assert len(fresh_12) == 4
    assert len(eclipsed_12) == 7

    drops_12 = ford_water_drops(12)
    zero_12 = [row["k"] for row in drops_12 if row["is_zero_return"]]
    assert zero_12 == [2, 3, 4, 6]

    comb_13 = ford_prime_comb(13)
    assert len(comb_13) == 12
    assert sum(1 for row in comb_13 if row["is_fresh"]) == 12
    assert sum(1 for row in comb_13 if not row["is_fresh"]) == 0

    drops_13 = ford_water_drops(13)
    assert [row["k"] for row in drops_13 if row["is_zero_return"]] == []


def test_hofstadter_one_ring_and_ford_tangency() -> None:
    """Verify Harper-One Ring identity, butterfly bands, and Farey/Ford triples."""
    for k in range(2, 8):
        for n in (12, 13):
            harper = harper_potential_quadrance_exact(n, sp.Rational(1, k))
            ring_q = quadrance_exact(k, n)
            assert sp.simplify(harper - ring_q) == 0

    for q in range(1, 7):
        bands = hofstadter_bands(1, q)
        assert len(bands) == q
        for lo, hi in bands:
            assert -4.0 - 1e-9 <= lo <= hi <= 4.0 + 1e-9
        # Particle-hole symmetry: E <-> -E
        mirror = [(-hi, -lo) for lo, hi in reversed(bands)]
        for (lo1, hi1), (lo2, hi2) in zip(bands, mirror, strict=True):
            assert math.isclose(lo1, lo2, abs_tol=1e-9)
            assert math.isclose(hi1, hi2, abs_tol=1e-9)

    alphas, energies = hofstadter_butterfly_points(6)
    assert len(alphas) == len(energies)
    assert alphas.min() == 0.0 and alphas.max() == 1.0

    assert farey_mediant(sp.Rational(1, 3), sp.Rational(1, 2)) == sp.Rational(2, 5)
    triples = hofstadter_ford_gap_triples(5)
    assert len(triples) > 0
    for left, mediant, right in triples:
        assert are_ford_tangent(left, right)
        assert left < mediant < right
        assert are_ford_tangent(left, mediant)
        assert are_ford_tangent(mediant, right)


def test_mertens_redheffer_and_ford_center_of_mass() -> None:
    """Verify Möbius/Mertens, Redheffer det, Ford exp sum, and Stern-Brocot model."""
    assert [mobius_mu(k) for k in range(1, 13)] == [1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0]
    assert [mertens_M(k) for k in range(1, 13)] == [1, 0, -1, -1, -2, -1, -2, -2, -2, -1, -2, -2]

    for n in range(1, 15):
        assert int(redheffer_matrix(n).det()) == mertens_M(n)

    for q in (1, 2, 5, 10, 15, 25):
        vec = farey_exponential_sum(q)
        assert abs(vec - complex(mertens_M(q), 0.0)) < 1e-11

    assert abs(poincare_disk_map(0.0) - (-1.0 + 0j)) < 1e-12
    assert abs(poincare_disk_map(0.5) - (-1j)) < 1e-12
    assert abs(poincare_disk_map(1.0) - (1.0 + 0j)) < 1e-12

    sb = stern_brocot_tree(4)
    assert len(sb) == 15  # 1 + 2 + 4 + 8
    assert sb[0] == (sp.Rational(0, 1), sp.Rational(1, 2), sp.Rational(1, 1), 1)
    assert sb[1] == (sp.Rational(0, 1), sp.Rational(1, 3), sp.Rational(1, 2), 2)
    assert sb[2] == (sp.Rational(1, 2), sp.Rational(2, 3), sp.Rational(1, 1), 2)

    _assert_no_floats(build_stern_brocot_model(4))


def test_polar_galaxies_vogel_and_ulam_model() -> None:
    """Verify Polar Prime Galaxies, Vogel golden spiral, Fibonacci survival, and Ulam model."""
    fams = pi_convergent_arm_families(6)
    assert [row["arms"] for row in fams] == [6, 19, 25, 44, 333, 710]
    assert fams[3]["turns"] == 7 and fams[3]["prime_arms"] == 20 and fams[3]["ghost_arms"] == 24
    assert fams[5]["turns"] == 113 and fams[5]["prime_arms"] == 280

    px, py = polar_prime_coords(113)
    assert math.isclose(px, 113 * math.cos(113), rel_tol=1e-12)
    assert math.isclose(py, 113 * math.sin(113), rel_tol=1e-12)

    res_44 = spiral_residue_arms(44, 1000)
    coprime_count = 0
    for r, ps in res_44.items():
        if math.gcd(r, 44) > 1:
            assert len(ps) <= 1
        else:
            assert len(ps) >= 1
            coprime_count += 1
    assert coprime_count == 20

    vr, vt = vogel_polar_exact(9)
    assert vr == sp.Integer(3)
    assert sp.simplify(vt - 18 * sp.pi * (2 - sp.GoldenRatio)) == 0
    vx, vy = vogel_coords(9)
    assert math.isclose(vx, 3.0 * math.cos(9.0 * GOLDEN_ANGLE), rel_tol=1e-12)
    assert math.isclose(vy, 3.0 * math.sin(9.0 * GOLDEN_ANGLE), rel_tol=1e-12)

    fibs = {row["fibonacci"]: row for row in fibonacci_parastichy_survival(10)}
    assert fibs[13]["is_prime"] is True and fibs[13]["prime_arms"] == 12
    assert fibs[21]["is_prime"] is False and fibs[21]["ghost_arms"] == 9
    assert fibs[89]["is_prime"] is True and fibs[89]["prime_arms"] == 88
    assert fibs[144]["is_prime"] is False and fibs[144]["ghost_arms"] == 96

    _assert_no_floats(build_ulam_spiral_model(49))
    assert inspect_integer_across_worlds(113)["spirals"]["polar_mod_44_coprime"] is True


def test_primorial_wheels_cardioids_and_primitive_roots() -> None:
    """Verify primorial wheels, Mertens survival ratio, primitive roots, and cardioids."""
    assert [primorial(k) for k in range(1, 6)] == [2, 6, 30, 210, 2310]
    w2 = primorial_wheel_spokes(2)
    assert w2["coprime_spokes"] == [1, 5] and w2["totient"] == 2
    assert primorial_wheel_spokes(3)["totient"] == 8
    assert primorial_wheel_spokes(4)["totient"] == 48

    assert primitive_roots(13) == [2, 6, 7, 11]
    assert multiplicative_order(2, 13) == 12
    assert is_primitive_root(3, 113) is True
    assert is_primitive_root(2, 113) is False

    chords = modular_multiplication_chords(113, 3)
    assert len(chords) == 113
    assert chords[0] == (0, 0) and chords[40] == (40, 7)

    _assert_no_floats(build_primorial_wheel_model(2))
    assert inspect_integer_across_worlds(113)["modular"]["mod_210_coprime"] is True


def test_apollonian_strip_and_gaussian_ford_spheres() -> None:
    """Verify Descartes bends, Apollonian–Ford strip circles, and 3D Ford sphere tangency."""
    assert descartes_fourth_bend(0, 2, 2) == (0, 8)
    assert descartes_fourth_bend(0, 2, 8) == (2, 18)

    strip = apollonian_gasket_strip(max_depth=5, max_bend=120)
    bends_pos = {(c["bend"], c["cx"], c["cy"], c["is_ford"]) for c in strip}
    # Ford circle C(1/2): b=8, (1/2, 1/8)
    assert (8, sp.Rational(1, 2), sp.Rational(1, 8), True) in bends_pos
    # Upper interior Apollonian circle: b=24, (1/2, 7/24), r=1/24 (not a Ford circle)
    assert (24, sp.Rational(1, 2), sp.Rational(7, 24), False) in bends_pos

    spheres = gaussian_ford_spheres(max_norm=5)
    assert len(spheres) >= 4
    s0 = next(s for s in spheres if s["cx"] == 0 and s["cy"] == 0 and s["norm"] == 1)
    s1 = next(s for s in spheres if s["cx"] == 1 and s["cy"] == 0 and s["norm"] == 1)
    si = next(s for s in spheres if s["cx"] == 0 and s["cy"] == 1 and s["norm"] == 1)
    assert are_ford_spheres_tangent(s0, s1) is True
    assert are_ford_spheres_tangent(s0, si) is True
    assert are_ford_spheres_tangent(s1, si) is False

    _assert_no_floats(build_apollonian_ford_model(36))
    assert inspect_integer_across_worlds(113)["apollonian"]["gaussian_splits"] is True


def test_goldbach_comet_and_twin_ring_mirror() -> None:
    """Verify Goldbach partitions, comet series, Hardy–Littlewood envelope, and twin mirror."""
    assert goldbach_pairs(4) == [(2, 2)]
    assert goldbach_pairs(100) == [(3, 97), (11, 89), (17, 83), (29, 71), (41, 59), (47, 53)]
    assert goldbach_count(100) == 6
    assert 0.66 < TWIN_PRIME_CONSTANT < 0.67

    comet = goldbach_comet_series(100)
    assert comet[-1] == (100, 6)
    assert len(comet) == 49

    mirror = twin_ring_mirror_silence(100)
    gb_from_mirror = [(row["t"], row["mirror"]) for row in mirror if row["is_goldbach_pair"]]
    assert gb_from_mirror == goldbach_pairs(100)

    est = goldbach_hardy_littlewood_estimate(1000)
    assert 20.0 < est < 120.0
    assert inspect_integer_across_worlds(113)["goldbach"]["even_target"] == 114


def test_gue_spectral_repulsion_and_hofstadter_spacings() -> None:
    """Verify 100 zeta zeros, GUE Wigner surmise, Montgomery R2, and Hofstadter spacings."""
    assert len(RIEMANN_ZEROS_100) == 100
    assert all(
        math.isclose(a, b, rel_tol=1e-12)
        for a, b in zip(RIEMANN_ZEROS_30, RIEMANN_ZEROS_100[:30], strict=True)
    )

    spacings = unfolded_zeta_spacings(100)
    assert len(spacings) == 99
    assert 0.85 < sum(spacings) / len(spacings) < 1.15
    assert all(s > 0.0 for s in spacings)

    assert gue_wigner_surmise(0.0) == 0.0
    assert math.isclose(poisson_spacing_density(0.0), 1.0, rel_tol=1e-12)
    assert montgomery_pair_correlation(0.0) == 0.0
    assert math.isclose(montgomery_pair_correlation(1.0), 1.0, abs_tol=1e-12)
    assert gue_wigner_surmise(1.0) > 0.5

    h_sp = hofstadter_level_spacings(1, 13)
    assert len(h_sp) == 12
    assert math.isclose(sum(h_sp) / len(h_sp), 1.0, rel_tol=1e-12)


def test_elliptic_pool_laws_energy_and_model() -> None:
    """Verify nested prime-safe laws, pronic returns, zeta energy bank, and 3-4-5 model."""
    primes_80 = eratosthenes_primes(80)
    assert sum(1 for t in range(2, 81) if elliptic_wave_returns(t, 1)) == 57
    assert sum(1 for t in range(2, 81) if elliptic_wave_returns(t, 2)) == 33
    assert sum(1 for t in range(2, 81) if elliptic_wave_returns(t, 3)) == 12
    for p in primes_80:
        for power in (1, 2, 3):
            assert elliptic_wave_returns(p, power) == []

    for k in range(2, 12):
        pronic = pronic_first_return(k)
        assert pronic == k * (k + 1)
        assert k in elliptic_wave_returns(pronic, power=2)
        for t in range(k + 1, pronic):
            assert k not in elliptic_wave_returns(t, power=2)

    e0 = even_zeta_energy_bank_exact()
    e0_val = float(e0.evalf())
    assert math.isclose(e0_val, 0.37230018, abs_tol=1e-7)
    spent_11 = sum(clock_energy_release_exact(k) for k in range(2, 12))
    assert float(spent_11) / e0_val > 0.88

    assert relative_prime_gap_reach_exact(113, 127) == sp.Rational(14, 113)
    assert float(twin_focus_silence_exact(11, 13).evalf()) > 0.0
    assert twin_focus_silence_exact(11, 12) == 0

    model = build_elliptic_pool_model()
    _assert_no_floats(model)
    by_id = {details.ID: el for el, details in model.items()}
    assert by_id["F1"].x == sp.Rational(-3, 10)
    assert by_id["F2"].x == sp.Rational(3, 10)


def test_gap_triangles_invariants_aura_and_model() -> None:
    """Verify exact 3-gap prime triangle Rational Trigonometry, aura, census, and model."""
    inv_first = gap_triangle_invariants(7, 11, 13, 17)
    assert inv_first["sides"] == (4, 2, 4)
    assert inv_first["status"] == "closed"
    assert inv_first["angle_class"] == "acute"
    assert inv_first["shape_class"] == "isosceles"
    assert inv_first["area_sq"] == 15

    assert gap_triangle_invariants(3, 5, 7, 11)["status"] == "flat"
    assert gap_triangle_invariants(107, 109, 113, 127)["status"] == "broken"

    inv_eq = gap_triangle_invariants(251, 257, 263, 269)
    assert inv_eq["shape_class"] == "equilateral"
    assert sp.simplify(inv_eq["circumradius_sq"] / inv_eq["inradius_sq"]) == 4
    assert inv_eq["spreads"] == (sp.Rational(3, 4), sp.Rational(3, 4), sp.Rational(3, 4))

    inv_pyth = gap_triangle_invariants(677, 683, 691, 701)
    assert inv_pyth["sides"] == (6, 8, 10)
    assert inv_pyth["is_pythagorean"] is True
    assert inv_pyth["is_heronian"] is True
    assert inv_pyth["is_equable"] is True
    assert inv_pyth["area_sq"] == 576
    assert inv_pyth["circumradius_sq"] == 25
    assert inv_pyth["inradius_sq"] == 4
    assert inv_pyth["spreads"] == (sp.Rational(9, 25), sp.Rational(16, 25), sp.Integer(1))

    inv_hr = gap_triangle_invariants(69557, 69593, 69623, 69653)
    assert inv_hr["sides"] == (36, 30, 30)
    assert inv_hr["is_pythagorean"] is False
    assert inv_hr["is_heronian"] is True
    assert inv_hr["area_sq"] == 432**2

    aura = combined_gap_aura(677, 683, 691, 701)
    assert all(h > 0 for h in aura["edge_hits"])
    assert aura["total_hits"] == sum(aura["edge_hits"])

    census = scan_gap_triangles(1000)
    assert census["first_closed"] == (7, 11, 13, 17)
    assert census["first_equilateral"] == (251, 257, 263, 269)
    assert census["first_pythagorean"] == (677, 683, 691, 701)

    model = build_gap_triangle_model(6, 8, 10)
    _assert_no_floats(model)
    by_id = {details.ID: el for el, details in model.items()}
    assert (by_id["O"].x, by_id["O"].y) == (sp.Integer(4), sp.Integer(3))
    assert (by_id["I"].x, by_id["I"].y) == (sp.Integer(6), sp.Integer(2))


def test_prime_simplices_quads_chains_and_tetrahedra() -> None:
    """Verify cyclic quads, quadruple 3-4-5 chain, and exact Cayley-Menger tetrahedra."""
    # Quadruple consecutive (6, 8, 10) Pythagorean chain starting at p = 316,753
    quad_chain = (316753, 316759, 316769, 316777, 316783, 316793, 316801)
    assert tuple(quad_chain[i + 1] - quad_chain[i] for i in range(6)) == (6, 10, 8, 6, 10, 8)
    for i in range(4):
        inv = gap_triangle_invariants(*quad_chain[i : i + 4])
        assert inv["sorted_sides"] == (6, 8, 10)
        assert inv["is_pythagorean"] is True
        assert inv["is_equable"] is True

    # Brahmagupta integer-area cyclic quad: sides (4, 6, 6, 8) -> s=12, A^2=8*6*6*4=1152 (non-int)
    # sides (2, 6, 6, 10) -> s=12, A^2=10*6*6*2=720; (4, 4, 4, 4) -> s=8, A=16 (int, equable!)
    q_sq = cyclic_quad_invariants(101, 105, 109, 113, 117)
    assert q_sq["status"] == "closed"
    assert q_sq["area_sq"] == 256
    assert q_sq["is_brahmagupta_integer"] is True
    assert q_sq["is_equable"] is True

    # Cross-check exact Euler quadratic form against SymPy 5x5 Cayley-Menger determinant
    def _sympy_cm_det(gaps: tuple[int, int, int, int, int, int]) -> sp.Integer:
        d01, d12, d02, d03, d13, d23 = gaps
        mat = sp.Matrix(
            [
                [0, 1, 1, 1, 1],
                [1, 0, d01**2, d02**2, d03**2],
                [1, d01**2, 0, d12**2, d13**2],
                [1, d02**2, d12**2, 0, d23**2],
                [1, d03**2, d13**2, d23**2, 0],
            ]
        )
        return mat.det()

    t349 = gap_tetrahedron_invariants(349, 353, 359, 367, 373, 379, 383)
    assert t349["is_valid"] is True
    assert t349["cm_288v2"] == 15232
    assert t349["cm_288v2"] == int(_sympy_cm_det(t349["gaps"]))
    assert t349["is_integer_volume"] is False

    t28429 = gap_tetrahedron_invariants(28429, 28433, 28439, 28447, 28463, 28477, 28493)
    assert t28429["is_valid"] is True
    assert t28429["is_integer_volume"] is True
    assert t28429["volume_int"] == 48
    assert t28429["cm_288v2"] == int(_sympy_cm_det(t28429["gaps"]))

    t67807 = gap_tetrahedron_invariants(67807, 67819, 67829, 67843, 67853, 67867, 67883)
    assert t67807["is_valid"] is True
    assert t67807["is_integer_volume"] is True
    assert t67807["volume_int"] == 192
    assert t67807["cm_288v2"] == int(_sympy_cm_det(t67807["gaps"]))

    scan = scan_prime_simplices(1000)
    assert scan["first_tets"][0]["p0"] == 349
    assert scan["tet_valid"] >= 1


def test_optical_interference_caustics_and_saddles() -> None:
    """Verify Euler-Maclaurin zeta, Hardy Z sign flips, slit duality, caustics, and saddles."""
    z2 = zeta_euler_maclaurin(complex(2.0, 0.0), terms=24)
    assert math.isclose(z2.real, math.pi**2 / 6.0, abs_tol=1e-9)
    assert abs(z2.imag) < 1e-12

    for gamma in RIEMANN_ZEROS_30[:3]:
        assert abs(zeta_euler_maclaurin(complex(0.5, gamma), terms=24)) < 1e-9
        assert hardy_Z_approx(gamma - 0.15) * hardy_Z_approx(gamma + 0.15) < 0.0

    # Riemann-Siegel theta should grow monotonically past t = 14
    assert riemann_siegel_theta(21.0) > riemann_siegel_theta(14.0)

    # Phasor chain length and endpoint consistency
    chain = dirichlet_phasor_chain(0.5, 14.134725, max_n=25)
    assert len(chain) == 26
    assert chain[0] == 0j
    assert math.isclose(abs(chain[1]), 1.0, rel_tol=1e-12)

    # Prime-slit diffraction peaks negatively on Riemann zeros vs off-zero
    p_g1 = prime_slit_diffraction(RIEMANN_ZEROS_30[0], max_p=500)
    p_g2 = prime_slit_diffraction(RIEMANN_ZEROS_30[1], max_p=500)
    p_mid = prime_slit_diffraction(17.5, max_p=500)
    assert p_g1.real < 0.0 and p_g2.real < 0.0
    assert abs(p_g1) ** 2 > 15.0 * abs(p_mid) ** 2

    # Zero-slit Fourier interference spikes constructively at primes over neighboring composites
    for p, comp in ((7, 6), (11, 10), (13, 12)):
        assert zero_slit_prime_spectrum(p, num_zeros=100) > zero_slit_prime_spectrum(
            comp, num_zeros=100
        )

    # Acrylic ray-tracer profiles: uniform cylinder vs compressing log_horn
    cyl = trace_acrylic_caustic_rays("cylinder", num_rays=24, bounces=4)
    cone = trace_acrylic_caustic_rays("cone", num_rays=24, bounces=4)
    horn = trace_acrylic_caustic_rays("log_horn", num_rays=24, bounces=4)
    assert len(cyl["rays"]) == 24 and len(cone["rays"]) == 24 and len(horn["rays"]) == 24
    # Single-ray bounce spacings: constant on cylinder, strictly decreasing on log_horn
    # Use a ray with strong entrance angle so both cylinder and log_horn bounce >= 3 times
    cyl_b = trace_acrylic_caustic_rays("cylinder", num_rays=25, bounces=6)
    horn_b = trace_acrylic_caustic_rays("log_horn", num_rays=25, bounces=6)
    c_ray_z = [pt[0] for pt in cyl_b["rays"][1][2:-1]]
    h_ray_z = [pt[0] for pt in horn_b["rays"][1][2:-1]]
    assert len(c_ray_z) >= 3 and len(h_ray_z) >= 3
    c_gaps = [c_ray_z[i + 1] - c_ray_z[i] for i in range(len(c_ray_z) - 1)]
    assert max(c_gaps) - min(c_gaps) < 0.12
    h_gaps = [h_ray_z[i + 1] - h_ray_z[i] for i in range(len(h_ray_z) - 1)]
    assert h_gaps[-1] < h_gaps[0]

    # Critical-strip saddles zeta'(s) = 0
    saddles = find_zeta_saddles(t_max=42.0)
    assert len(saddles) == 3
    eps = 1e-5
    for sig, tt in saddles:
        s = complex(sig, tt)
        zp = (zeta_euler_maclaurin(s + eps) - zeta_euler_maclaurin(s - eps)) / (2.0 * eps)
        assert abs(zp) < 1e-3

    # Dual silence comparison
    dual = dual_silence_comparison(n_max=30, t_max=35.0)
    assert dual["prime_silences"] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert len(dual["zeta_zeros"]) >= 4
