:navigation: header
:order: 40
:nav_title: Modules

=======
Modules
=======

Complete Python 3.13 API reference for ``geometor.primes``:

* :mod:`geometor.primes` — Public package interface exporting ``__version__``, core builders, predicates, and verifiers.
* :mod:`geometor.primes.one_ring` — Exact rational circular pool & Euler phase-ring ``geometor.model`` constructors, quadrances, and underflow-free ``silence_product_log``.
* :mod:`geometor.primes.ford` — Exact symbolic **Farey sequences**, **Ford circles**, tangency predicate, and zero-float ``geometor.model`` builder.
* :mod:`geometor.primes.sieves` — Sieve of Eratosthenes and exact symbolic **Matiyasevich–Stechkin parabola sieve** (:math:`x = y^2`).
* :mod:`geometor.primes.spirals` — **Ulam** square spiral, **Klauber** triangle, exact polar **Sacks** spiral, **Gaussian** / **Eisenstein** prime predicates, and **Gaussian moat** BFS solver.
* :mod:`geometor.primes.gaps` — Exact symbolic **Andrica** differences/bounds and verifiers for **Andrica**, **Legendre**, **Oppermann**, and **Firoozbakht**.
* :mod:`geometor.primes.spectral` — Exact Chebyshev :math:`\psi(x)` and **Riemann explicit-formula** harmonic reconstruction from the first 30 nontrivial zeta zeros.
* :mod:`geometor.primes.app` — Command-line parser (:func:`~geometor.primes.app.build_parser`) and entry point (:func:`~geometor.primes.app.main`).
