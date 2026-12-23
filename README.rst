GEOMETOR • primes
=================

**Visit the Online Archive:** https://geometor.github.io/primes/

**Geometric and symbolic explorations of prime numbers in GEOMETOR**

Mission
-------

``geometor/primes`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_—providing exact symbolic geometry infrastructure, interactive visualization, and analytical tooling across the GEOMETOR ecosystem.


Capabilities & Interactive Docs
-------------------------------

- `Catalog of Geometric Prime Models (P.1–P.13) <https://geometor.github.io/primes/catalog/>`_ — Five geometric families with Master Comparative Table, canonical Explorer SVGs, and 11 archival 200 DPI parchment plates.
- `Interactive Studies <https://geometor.github.io/primes/studies/>`_ — Mac Baconai’s *One Ring to Rule Them All* (unbounded ripple instrument, Web Audio, 12-page PDF) and *ATG Andrica & The Jagged Surface* (live 3D convex-hull simulator, 29-page notebook PDF, and *The Three-Surfaced Stone* poem).
- ``geometor.primes.one_ring`` — Exact rational circular pool & Euler phase-ring ``geometor.model`` constructors.
- ``geometor.primes.ford`` — Exact symbolic Farey sequences, Ford circles, and zero-float tangency models.
- ``geometor.primes.sieves`` — Sieve of Eratosthenes & Matiyasevich–Stechkin parabola sieve (``x = y^2``).
- ``geometor.primes.spirals`` — Ulam, Klauber & Sacks spirals, Gaussian (``Z[i]``) & Eisenstein (``Z[omega]``) primes, and Gaussian moat BFS solver.
- ``geometor.primes.gaps`` — Exact symbolic Andrica expressions & verifiers for Andrica, Legendre, Oppermann, and Firoozbakht.
- ``geometor.primes.jagged_surface`` — ATG solid ``K_n``, completed volume ``T_h``, diameter budget ``B``, integer ruler ``H``, jagged profile ``z_k``, tilted ruler ``T``, roughness ``R``, and zero-float ``k``–``z`` model.
- ``geometor.primes.spectral`` — Exact Chebyshev ``psi(x)`` and Riemann explicit-formula harmonic reconstruction (30 nontrivial zeta zeros).
- ``geometor.primes.bridges`` — Unified 13-world integer inspector, Franel–Landau Farey discrepancy, and exact divisor-hyperbola triad models (`Crossroads <https://geometor.github.io/primes/catalog/crossroads.html>`_).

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

