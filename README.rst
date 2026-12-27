GEOMETOR • primes
=================

**Visit the Online Archive:** https://geometor.github.io/primes/

**Geometric and symbolic explorations of prime numbers in GEOMETOR**

Mission
-------

``geometor/primes`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_—providing exact symbolic geometry infrastructure, interactive visualization, and analytical tooling across the GEOMETOR ecosystem.


Capabilities & Interactive Docs
-------------------------------

- `Catalog of Geometric Prime Models (P.1–P.23) <https://geometor.github.io/primes/catalog/>`_ — Five geometric families with Master Comparative Table, canonical Explorer SVGs (including zero-float Ulam spiral ``1..49``, ``P_2#=6`` Primorial Wheel, and Apollonian–Ford strip gasket), and 21 Dark Observatory archival plates.
- `Interactive Spiral Galaxy Observatory <https://geometor.github.io/primes/catalog/03-spirals-and-quadratics/observatory.html>`_ — Live 5-spiral explorer (Polar Galaxy ``(p, p)``, Vogel Sunflower with turn-angle sweep, Sacks, Ulam, Klauber), residue colorizers, Master Time Engine, and ``2560×1440`` QHD export.
- `Interactive Studies <https://geometor.github.io/primes/studies/>`_ — Mac Baconai’s *One Ring to Rule Them All* (unbounded ripple instrument, Web Audio, 12-page PDF) and *ATG Andrica & The Jagged Surface* (live 3D convex-hull simulator, *ATG / Stone & Water* continuous water surface simulator, 29-page notebook PDF, and *The Three-Surfaced Stone* poem).
- ``geometor.primes.one_ring`` — Exact rational circular pool & Euler phase-ring ``geometor.model`` constructors.
- ``geometor.primes.ford`` — Exact symbolic Farey sequences, Ford circles, zero-float tangency models, ``ford_prime_comb``, and ``ford_water_drops``.
- ``geometor.primes.sieves`` — Sieve of Eratosthenes & Matiyasevich–Stechkin parabola sieve (``x = y^2``).
- ``geometor.primes.spirals`` — Ulam (including zero-float ``build_ulam_spiral_model``), Klauber & Sacks spirals, **Polar Prime Galaxies** (``44/7`` & ``710/113`` convergents, ``P.17``), **Vogel golden-angle sunflower** & Fibonacci parastichy survival (``P.18``), Gaussian (``Z[i]``) & Eisenstein (``Z[omega]``) primes, and Gaussian moat BFS solver.
- ``geometor.primes.gaps`` — Exact symbolic Andrica expressions & verifiers for Andrica, Legendre, Oppermann, and Firoozbakht.
- ``geometor.primes.jagged_surface`` — ATG solid ``K_n``, completed volume ``T_h``, diameter budget ``B``, integer ruler ``H``, jagged profile ``z_k``, tilted ruler ``T``, roughness ``R``, and zero-float ``k``–``z`` model.
- ``geometor.primes.spectral`` — Exact Chebyshev ``psi(x)``, Riemann explicit formula, ``RIEMANN_ZEROS_100``, **GUE Wigner surmise**, Montgomery :math:`R_2(u)`, and Hofstadter band-center spacings (``P.23``).
- ``geometor.primes.apollonian`` — Exact integer **Apollonian–Ford strip gasket**, zero-float Explorer SVG, and **3D Gaussian Ford spheres** over ``Z[i]`` (``P.21``).
- ``geometor.primes.goldbach`` — **Goldbach Comet**, Hardy–Littlewood base envelope, and **Twin One-Ring Mirror** double-silence chords (``P.22``).
- ``geometor.primes.hpim`` — HPIM-ATG-3D Stone & Water conservation (``A(t)``, ``L(t)``, ``R(t)``, ``J(n)``), logarithmic flattening, Page 8 exact residual identity, and zero-float Stone–Water models.
- ``geometor.primes.hofstadter`` — Hofstadter’s Butterfly Chambers band-edge solver, exact Harper–One Ring quadrance identity, and Farey/Ford tangent gap triples (``P.14``).
- ``geometor.primes.mertens`` — Exact Möbius/Mertens functions, Redheffer matrix (``det(R_n) = M(n)``), Farey/Ford exponential sum on the One Ring (``P.16``), Stern–Brocot mediant tree, and conformal Poincaré disk mapping (``P.15``).
- ``geometor.primes.modular`` — **Modular Multiplication Cardioids** & primitive-root webs (``P.19``), **Concentric Primorial Wheels** ``6, 30, 210, 2310``, Mertens survival decay, and zero-float ``build_primorial_wheel_model(2)`` in ``Q(sqrt(3))`` (``P.20``).
- ``geometor.primes.bridges`` — Unified 23-world integer inspector, Franel–Landau Farey discrepancy, and exact divisor-hyperbola triad models (`Crossroads <https://geometor.github.io/primes/catalog/crossroads.html>`_).

Repository Contents
-------------------

- ``src/geometor/primes/`` — Core Python 3.13 package implementation.
- ``docsrc/`` — Sphinx documentation source compiled by `PHOTON publish <https://github.com/photon-platform/publish>`_.
- ``tests/`` & ``demos/`` — Automated verification suite and runnable examples.


Local Build & Verification
--------------------------

.. code-block:: bash

   publish build
   uv run --no-sync pytest
   ruff check src tests demos

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.

