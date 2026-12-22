GEOMETOR • primes
=================

**Visit the Online Archive:** https://geometor.github.io/primes/

**Geometric and symbolic explorations of prime numbers in GEOMETOR**

Mission
-------

``geometor/primes`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_—providing exact symbolic geometry infrastructure, interactive visualization, and analytical tooling across the GEOMETOR ecosystem.


Capabilities & Interactive Docs
-------------------------------

- `Online Documentation & Studies <https://geometor.github.io/primes/>`_ — Interactive *One Ring* ripple instrument, scholarly references (Andrica, Ulam, Sacks, Klauber, Matiyasevich–Stechkin, Gauss, Eisenstein, Ford, Riemann), and API reference.
- ``geometor.primes.one_ring`` — Exact rational circular pool & Euler phase-ring ``geometor.model`` constructors.
- ``geometor.primes.sieves`` — Sieve of Eratosthenes & Matiyasevich–Stechkin parabola sieve (``x = y^2``).
- ``geometor.primes.spirals`` — Ulam, Klauber & Sacks spirals, plus Gaussian (``Z[i]``) and Eisenstein (``Z[omega]``) primes.
- ``geometor.primes.gaps`` — Exact symbolic Andrica expressions & verifiers for Andrica, Legendre, Oppermann, and Firoozbakht.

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

