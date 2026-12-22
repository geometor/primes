:type: construction
:order: 3
:canonical_id: P.8
:canonical_name: sacks_spiral
:excerpt: Mapping integer n to polar coordinates (r, θ) = (√n, 2π√n) places every perfect square k² on the positive real ray and aligns quadratic prime families into smooth Archimedean arms.
:categories: 03-spirals-and-quadratics
:tags: sacks, archimedean-spiral, andrica

.. _sacks_spiral:
.. _P.8:

P.8 · Sacks Archimedean Prime Spiral
====================================

**Canonical**: ``sacks_spiral`` | **Originator**: :person:`Robert Sacks <robert-sacks>` | **Date**: 1994 | **Domain**: :math:`(\sqrt{n}, 2\pi\sqrt{n})` | **Module**: :mod:`geometor.primes.spirals`

.. enunciation::

   Place each non-negative integer :math:`n` along the Archimedean spiral :math:`r = \sqrt{n}`, :math:`\theta = 2\pi\sqrt{n}`. Perfect squares :math:`k^2` land cleanly along the positive real ray :math:`\theta = 2\pi k`, while Euler’s :math:`n^2 + n + 41` and related quadratics sweep out unmistakable golden curves. One complete revolution increments :math:`\sqrt{n}` by exactly :math:`1`.

.. image:: sacks_spiral.png
   :alt: P.8 — Sacks Archimedean prime spiral (n <= 1,600, 40 turns)
   :width: 90%

Polar Certificate
-----------------

.. list-table:: Exact Symbolic Polar Mapping
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact Formula
   * - Radius
     - :math:`r(n) = \sqrt{n}`
   * - Azimuth
     - :math:`\theta(n) = 2\pi\sqrt{n}`
   * - Perfect-Square Ray
     - :math:`\theta(k^2) = 2\pi k \equiv 0 \pmod{2\pi}`
   * - Andrica Equivalence
     - :math:`\sqrt{p_{n+1}} - \sqrt{p_n} < 1 \iff` consecutive primes never skip a full revolution

Python Snippet
--------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import sacks_polar_exact

   r, theta = sacks_polar_exact(9)
   assert r == sp.Integer(3) and theta == 6 * sp.pi

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Number Spiral (Sacks, 1994) <sacks-1994>`, :cite:`Hahn (2008) <hahn-2008>`
- **Concepts**: :term:`Sacks Spiral <sacks-spiral>` · :term:`Andrica’s Conjecture <andrica-conjecture>`
