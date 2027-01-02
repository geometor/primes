"""Optical caustics, coherent Riemann wave interference, and conformal saddles.

Contrasts geometric ray refraction (acrylic uniform cylinder, linearly tapered
cone, and logarithmic horn ``r(z) = exp(-beta * z)``) with coherent wave
interference:

- **Riemann zeros** ``rho_k = 1/2 + i * gamma_k`` act as exact **destructive
  interference** dark fringes (silence) of ``zeta(s)`` in logarithmic ``ln n``
  phase space.
- **Primes at ``ln p``** act as the dual **diffraction slits**, generating
  constructive interference peaks at ``gamma_k`` under the explicit formula.
- **One Ring ↔ Optical Zeta** pairs linear ``1/k`` prime-silence beats
  (``n``-space) directly with logarithmic ``ln n`` zero-silence fringes
  (``t``-space).
"""

from __future__ import annotations

import cmath
import math
from typing import Any

from .one_ring import proper_divisors
from .sieves import eratosthenes_primes
from .spectral import RIEMANN_ZEROS_30, RIEMANN_ZEROS_100

__all__ = [
    "dirichlet_phasor_chain",
    "dual_silence_comparison",
    "find_zeta_saddles",
    "hardy_Z_approx",
    "prime_slit_diffraction",
    "riemann_siegel_theta",
    "trace_acrylic_caustic_rays",
    "zero_slit_prime_spectrum",
    "zeta_euler_maclaurin",
]

_BERNOULLI_TERMS: tuple[tuple[int, float], ...] = (
    (2, 1.0 / 6.0),
    (4, -1.0 / 30.0),
    (6, 1.0 / 42.0),
    (8, -1.0 / 30.0),
    (10, 5.0 / 66.0),
)

_SADDLE_SEEDS: tuple[complex, ...] = (
    complex(2.4632, 23.2983),
    complex(1.2865, 31.7083),
    complex(2.3076, 38.4900),
)


def zeta_euler_maclaurin(s: complex, terms: int = 24) -> complex:
    """Evaluate the Riemann zeta function via 5-term Euler–Maclaurin continuation.

    Accurate to ``~1e-12`` near the first Riemann zero and ``~1e-7`` near
    ``t = 50`` with ``terms = 24`` (pure stdlib complex arithmetic).

    Args:
        s: Complex evaluation point (must avoid the simple pole at ``s = 1``).
        terms: Direct partial-sum cutoff ``N >= 4``.

    Returns:
        Complex value ``zeta(s)``.
    """
    if terms < 4:
        raise ValueError("terms must be >= 4")
    if abs(s - 1.0) < 1e-12:
        raise ValueError("zeta(s) has a simple pole at s = 1")

    total = sum(n ** (-s) for n in range(1, terms))
    n_f = float(terms)
    n_neg_s = n_f ** (-s)
    total += (n_f ** (1.0 - s)) / (s - 1.0) + 0.5 * n_neg_s

    inv_n2 = 1.0 / (n_f * n_f)
    pow_n = n_neg_s / n_f
    coeff = 1.0 + 0j
    for idx, (two_k, b2k) in enumerate(_BERNOULLI_TERMS):
        if idx == 0:
            coeff = s
        else:
            coeff *= (s + two_k - 3) * (s + two_k - 2)
            pow_n *= inv_n2
        total += (b2k / math.factorial(two_k)) * coeff * pow_n
    return total


def _complex_loggamma_stirling(z: complex) -> complex:
    """Evaluate ``ln Gamma(z)`` accurately using upward shift + Stirling series."""
    shift = 0.0 + 0j
    cur = z
    while cur.real < 10.0:
        shift -= cmath.log(cur)
        cur += 1.0
    inv = 1.0 / cur
    inv2 = inv * inv
    # Stirling with Bernoulli terms B2, B4, B6, B8
    corr = inv * (
        1.0 / 12.0
        + inv2 * (-1.0 / 360.0 + inv2 * (1.0 / 1260.0 - inv2 / 1680.0))
    )
    return shift + (cur - 0.5) * cmath.log(cur) - cur + 0.5 * math.log(2.0 * math.pi) + corr


def riemann_siegel_theta(t: float) -> float:
    """Compute the Riemann–Siegel phase ``theta(t) = Im ln Gamma(1/4 + it/2) - (t/2) ln pi``.

    Args:
        t: Imaginary coordinate along the critical line.

    Returns:
        Real phase angle ``theta(t)`` in radians.
    """
    lg = _complex_loggamma_stirling(complex(0.25, 0.5 * t))
    return float(lg.imag - 0.5 * t * math.log(math.pi))


def hardy_Z_approx(t: float, terms: int = 24) -> float:
    """Evaluate the real-valued Hardy Z-function ``Z(t) = Re(e^{i theta(t)} zeta(1/2 + it))``.

    Changes sign cleanly at every simple nontrivial zero ``gamma_k`` on the
    critical line.

    Args:
        t: Height along the critical line ``sigma = 1/2``.
        terms: Euler–Maclaurin cutoff passed to :func:`zeta_euler_maclaurin`.

    Returns:
        Real scalar ``Z(t)``.
    """
    z = zeta_euler_maclaurin(complex(0.5, t), terms=terms)
    phase = cmath.exp(1j * riemann_siegel_theta(t))
    return float((phase * z).real)


def dirichlet_phasor_chain(sigma: float, t: float, max_n: int = 40) -> list[complex]:
    """Return partial sums of ``sum_{n=1}^k n^{-sigma} e^{-it ln n}``.

    Args:
        sigma: Real part ``Re(s)``.
        t: Imaginary part ``Im(s)``.
        max_n: Number of phasor steps (must be ``>= 1``).

    Returns:
        List of length ``max_n + 1`` starting at ``0+0j``.
    """
    if max_n < 1:
        raise ValueError("max_n must be >= 1")
    chain: list[complex] = [0.0 + 0.0j]
    acc = 0.0 + 0.0j
    for n in range(1, max_n + 1):
        amp = n ** (-sigma)
        acc += amp * cmath.exp(-1j * t * math.log(n))
        chain.append(acc)
    return chain


def prime_slit_diffraction(t: float, max_p: int = 500, sigma: float = 0.5) -> complex:
    """Compute coherent diffraction amplitude from prime slits positioned at ``ln p``.

    Evaluates ``P(sigma + it) = sum_{p <= max_p} (ln p) * p^{-sigma} * exp(-i t ln p)``,
    whose negative real peaks align constructively with the Riemann zeros ``gamma_k``.

    Args:
        t: Height along the imaginary axis.
        max_p: Upper bound for prime slits (must be ``>= 2``).
        sigma: Real damping exponent (default ``0.5`` on the critical line).

    Returns:
        Complex diffraction amplitude.
    """
    if max_p < 2:
        raise ValueError("max_p must be >= 2")
    total = 0.0 + 0.0j
    for p in eratosthenes_primes(max_p):
        lnp = math.log(p)
        total += lnp * (p ** (-sigma)) * cmath.exp(-1j * t * lnp)
    return total


def zero_slit_prime_spectrum(x: float, num_zeros: int = 30) -> float:
    """Evaluate Lanczos-damped Fourier interference from the first ``num_zeros`` Riemann zeros.

    Computes ``-(2 / sqrt(x)) * sum_{k=1}^K sinc(k/(K+1)) * cos(gamma_k * ln x)``,
    which interferes constructively into sharp spikes at prime powers ``x = p^m``.

    Args:
        x: Positive real coordinate (``x > 1``).
        num_zeros: Number of Riemann zeros from ``RIEMANN_ZEROS_100`` (``1..100``).

    Returns:
        Real spectral amplitude (peaks positively at primes and prime powers).
    """
    if x <= 1.0:
        raise ValueError("x must be > 1.0")
    k_max = max(1, min(len(RIEMANN_ZEROS_100), num_zeros))
    lnx = math.log(x)
    total = 0.0
    for idx in range(k_max):
        gamma = RIEMANN_ZEROS_100[idx]
        u = math.pi * (idx + 1) / (k_max + 1)
        lanczos = math.sin(u) / u
        total += lanczos * math.cos(gamma * lnx)
    return float(-2.0 * total / math.sqrt(x))


def _wall_radius(z: float, length: float, profile: str) -> tuple[float, float]:
    """Return ``(r(z), dr/dz)`` for an acrylic optical guide profile."""
    u = z / length
    if profile == "cylinder":
        return 1.0, 0.0
    if profile == "cone":
        return 1.0 - 0.55 * u, -0.55 / length
    if profile == "log_horn":
        beta = 1.15
        r = math.exp(-beta * u)
        return r, -beta * r / length
    raise ValueError(f"Unknown acrylic profile: {profile!r}")


def trace_acrylic_caustic_rays(
    profile: str = "cylinder",
    *,
    num_rays: int = 40,
    ior: float = 1.49,
    bounces: int = 4,
) -> dict[str, Any]:
    """Trace 2D meridional Snell-refracted rays inside an acrylic waveguide profile.

    Compares a uniform ``cylinder`` (constant reflection period), a linearly
    tapered ``cone``, and a logarithmic horn ``r(z) = exp(-1.15 z / L)`` whose
    width compresses geometrically across multiplicative scales ``r(z_n) = 1/n``.

    Args:
        profile: One of ``"cylinder"``, ``"cone"``, or ``"log_horn"``.
        num_rays: Number of incident rays fanned across the entrance face.
        ior: Index of refraction (default ``1.49`` for optical acrylic / PMMA).
        bounces: Maximum internal wall reflections per ray.

    Returns:
        Dictionary with ``profile``, ``ior``, ``length``, ``boundary``, ``rays``,
        and sorted ``bounce_z`` abscissae.
    """
    if profile not in {"cylinder", "cone", "log_horn"}:
        raise ValueError(f"Unknown profile {profile!r}; expected cylinder, cone, or log_horn")
    if num_rays < 2 or bounces < 1:
        raise ValueError("num_rays must be >= 2 and bounces >= 1")

    length = 12.0
    boundary = [
        (i * length / 120.0, _wall_radius(i * length / 120.0, length, profile)[0])
        for i in range(121)
    ]
    rays: list[list[tuple[float, float]]] = []
    bounce_z: list[float] = []

    for ri in range(num_rays):
        frac = -0.88 + 1.76 * ri / (num_rays - 1)
        y = frac * 0.92
        z = 0.0
        # Fan angle refracted into acrylic by Snell's law
        inc_ang = 0.62 * frac + 0.24 * (1.0 if ri % 2 == 0 else -1.0)
        sin_t = max(-0.98, min(0.98, math.sin(inc_ang) / ior))
        vz = math.sqrt(max(1e-9, 1.0 - sin_t * sin_t))
        vy = sin_t
        poly: list[tuple[float, float]] = [(z - 0.65, y - 0.65 * math.tan(inc_ang)), (z, y)]

        dz = 0.025
        for _ in range(bounces):
            hit = False
            while z + dz <= length:
                z_next = z + dz
                y_next = y + vy * (dz / max(vz, 1e-6))
                r_next, dr_next = _wall_radius(z_next, length, profile)
                if abs(y_next) >= r_next:
                    # Linearly interpolate exact crossing
                    r_cur, _ = _wall_radius(z, length, profile)
                    sign = 1.0 if y_next >= 0.0 else -1.0
                    d0 = r_cur - sign * y
                    d1 = sign * y_next - r_next
                    alpha = d0 / max(1e-9, d0 + d1)
                    z = z + alpha * dz
                    r_hit, dr_hit = _wall_radius(z, length, profile)
                    y = sign * r_hit
                    poly.append((z, y))
                    bounce_z.append(z)
                    # Outward unit normal to upper/lower boundary y = sign * r(z)
                    nx = -sign * dr_hit
                    ny = sign
                    n_len = math.hypot(nx, ny)
                    nx /= n_len
                    ny /= n_len
                    dot = vz * nx + vy * ny
                    vz -= 2.0 * dot * nx
                    vy -= 2.0 * dot * ny
                    norm_v = math.hypot(vz, vy)
                    vz /= norm_v
                    vy /= norm_v
                    if vz < 0.12:
                        vz = 0.12
                        norm_v = math.hypot(vz, vy)
                        vz /= norm_v
                        vy /= norm_v
                    # Step slightly inward off the wall to prevent duplicate zero-gap hits
                    z += 0.015 * vz
                    y += 0.015 * vy
                    r_pad, _ = _wall_radius(z, length, profile)
                    if abs(y) >= r_pad:
                        y = math.copysign(max(0.0, r_pad - 1e-4), y)
                    hit = True
                    break
                z, y = z_next, y_next
            if not hit:
                r_end, _ = _wall_radius(length, length, profile)
                y_end = y + vy * ((length - z) / max(vz, 1e-6))
                y_end = max(-r_end, min(r_end, y_end))
                poly.append((length, y_end))
                break
        else:
            if z < length:
                r_end, _ = _wall_radius(length, length, profile)
                y_end = y + vy * ((length - z) / max(vz, 1e-6))
                y_end = max(-r_end, min(r_end, y_end))
                poly.append((length, y_end))
        rays.append(poly)

    return {
        "profile": profile,
        "ior": ior,
        "length": length,
        "boundary": boundary,
        "rays": rays,
        "bounce_z": sorted(bounce_z),
    }


def _zeta_deriv_fd(s: complex, terms: int = 24, eps: float = 1e-5) -> complex:
    """Central finite-difference derivative ``zeta'(s)``."""
    return (
        zeta_euler_maclaurin(s + eps, terms) - zeta_euler_maclaurin(s - eps, terms)
    ) / (2.0 * eps)


def find_zeta_saddles(t_max: float = 42.0) -> list[tuple[float, float]]:
    """Locate and polish critical-strip saddle points where ``zeta'(s) = 0``.

    Args:
        t_max: Maximum imaginary height ``t`` to include.

    Returns:
        List of ``(sigma, t)`` tuples sorted by ``t`` with ``|zeta'(s)| < 1e-6``.
    """
    out: list[tuple[float, float]] = []
    eps = 1e-5
    for seed in _SADDLE_SEEDS:
        if seed.imag > t_max:
            continue
        s = seed
        for _ in range(10):
            f = _zeta_deriv_fd(s, terms=24, eps=eps)
            if abs(f) < 1e-9:
                break
            fp = (_zeta_deriv_fd(s + eps, 24, eps) - _zeta_deriv_fd(s - eps, 24, eps)) / (2.0 * eps)
            if abs(fp) < 1e-12:
                break
            s -= f / fp
        if 0.0 < s.real < 4.0 and s.imag <= t_max:
            out.append((round(float(s.real), 6), round(float(s.imag), 6)))
    out.sort(key=lambda pt: pt[1])
    return out


def dual_silence_comparison(n_max: int = 60, t_max: float = 50.0) -> dict[str, Any]:
    """Pair linear ``1/k`` One Ring prime silence with logarithmic ``ln n`` zeta silence.

    Args:
        n_max: Maximum integer ``n`` for the One Ring return count series.
        t_max: Maximum imaginary height ``t`` for Hardy ``Z(t)`` sampling.

    Returns:
        Dictionary containing ``n_values``, ``one_ring_returns``, ``prime_silences``,
        ``t_values``, ``hardy_z``, and ``zeta_zeros``.
    """
    n_values = list(range(2, n_max + 1))
    one_ring_returns = [len(proper_divisors(n)) for n in n_values]
    prime_silences = [n for n, r in zip(n_values, one_ring_returns, strict=True) if r == 0]

    steps = 160
    t_values = [10.0 + (t_max - 10.0) * i / (steps - 1) for i in range(steps)]
    hardy_z = [hardy_Z_approx(t, terms=24) for t in t_values]
    zeta_zeros = [g for g in RIEMANN_ZEROS_30 if g <= t_max]
    return {
        "n_values": n_values,
        "one_ring_returns": one_ring_returns,
        "prime_silences": prime_silences,
        "t_values": t_values,
        "hardy_z": hardy_z,
        "zeta_zeros": zeta_zeros,
    }
