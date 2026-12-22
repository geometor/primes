:type: construction
:order: 2
:canonical_id: P.7
:canonical_name: ulam_spiral
:excerpt: Wrapping positive integers counterclockwise on a square lattice turns prime-rich quadratic polynomials 4n² + bn + c into striking diagonal striations.
:categories: 03-spirals-and-quadratics
:tags: ulam, hardy-littlewood, quadratics

.. _ulam_spiral:
.. _P.7:

P.7 · Ulam Square Prime Spiral
==============================

**Canonical**: ``ulam_spiral`` | **Originators**: :person:`Stanisław M. Ulam <stanislaw-ulam>`, M. L. Stein, M. B. Wells | **Date**: 1964 | **Domain**: :math:`\mathbb{Z}^2` | **Module**: :mod:`geometor.primes.spirals`

.. enunciation::

   Walk counterclockwise along expanding square shells starting at :math:`1 \mapsto (0, 0)`, :math:`2 \mapsto (1, 0)`, :math:`3 \mapsto (1, 1)`, :math:`4 \mapsto (0, 1)`. Every diagonal ray encodes a quadratic polynomial :math:`4n^2 + bn + c`; polynomials with low small-prime divisibility (quantified by :person:`G. H. Hardy <g-h-hardy>` and :person:`J. E. Littlewood <j-e-littlewood>`’s Conjecture F) glow with dense prime streaks.

.. image:: ulam_spiral.png
   :alt: P.7 — Ulam square prime spiral 51x51 (n <= 2,601)
   :width: 90%

Coordinate Certificate
----------------------

.. list-table:: Lattice Invariants
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact Value
   * - Shell Radius
     - :math:`\ell = \lceil (\sqrt{n} - 1)/2 \rceil`
   * - Odd Squares
     - :math:`(2\ell + 1)^2` sit on the SE diagonal :math:`(\ell, -\ell)`
   * - Primes in :math:`51 \times 51` Grid
     - :math:`\pi(2{,}601) = 378` primes
   * - Featured Quadratic
     - Euler’s :math:`n^2 + n + 41` highlighted in gold

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import ulam_coords

   assert ulam_coords(1) == (0, 0)
   assert ulam_coords(9) == (1, -1)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Stein, Ulam & Wells (1964) <stein-ulam-wells-1964>`, :cite:`Hardy & Littlewood (1923) <hardy-littlewood-1923>`
- **Concepts**: :term:`Ulam Spiral <ulam-spiral>` · :term:`Klauber Triangle <klauber-triangle>`
