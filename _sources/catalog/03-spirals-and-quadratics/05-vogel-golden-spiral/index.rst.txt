:type: construction
:order: 5
:canonical_id: P.18
:canonical_name: vogel_golden_spiral
:excerpt: Vogel's golden-angle phyllotaxis sunflower packs integers uniformly via the most irrational divergence angle 2π(2 − φ) ≈ 137.508°, splitting primes across φ(F_k) active Fibonacci parastichy arms.
:categories: 03-spirals-and-quadratics
:tags: vogel, phyllotaxis, golden-angle, fibonacci, spirals

.. _vogel_golden_spiral:
.. _P.18:

P.18 · Vogel Golden-Angle Prime Sunflower
=========================================

**Canonical**: ``vogel_golden_spiral`` | **Originator**: Helmut Vogel | **Date**: 1979 | **Domain**: :math:`(\sqrt{n},\; 2\pi n(2 - \varphi))` | **Module**: :mod:`geometor.primes.spirals`

.. enunciation::

   Place each positive integer :math:`n` at polar coordinates :math:`r = \sqrt{n}` and :math:`\theta = 2\pi n (2 - \varphi) \approx 137.507764^\circ \cdot n`, where :math:`\varphi = (1 + \sqrt{5})/2` is the golden ratio. Because :math:`\varphi` has continued fraction :math:`[1; 1, 1, 1, \dots]`, its convergents yield Fibonacci parastichy families :math:`F_k`. Prime Fibonacci counts (:math:`13, 89, 233`) keep almost every arm alive with primes, whereas composite Fibonacci counts (:math:`21, 34, 55, 144`) carve wide dark ghost corridors.

.. image:: vogel_golden_spiral_plate.png
   :alt: P.18 — Vogel Golden-Angle Sunflower paired with Fibonacci parastichy arm survival ratios
   :width: 100%

.. tip::

   Sweep the divergence angle continuously between :math:`\varphi`, :math:`1/(2\pi)`, :math:`\sqrt{2}`, :math:`7/44`, and :math:`113/710` inside the :doc:`Interactive Spiral Galaxy Observatory <../observatory>`.

Fibonacci Parastichy Survival Certificate
-----------------------------------------

.. list-table:: Exact Survival Ratios :math:`\varphi(F_k) / F_k`
   :widths: 12 14 14 16 16 28
   :header-rows: 1

   * - Fibonacci
     - Value :math:`F_k`
     - Status
     - Prime Arms :math:`\varphi(F_k)`
     - Ghost Arms
     - Survival Ratio
   * - :math:`F_7`
     - 13
     - **Prime**
     - 12
     - 1
     - 92.3%
   * - :math:`F_8`
     - 21
     - Composite
     - 12
     - 9
     - 57.1%
   * - :math:`F_9`
     - 34
     - Composite
     - 16
     - 18
     - 47.1%
   * - :math:`F_{10}`
     - 55
     - Composite
     - 40
     - 15
     - 72.7%
   * - :math:`F_{11}`
     - 89
     - **Prime**
     - 88
     - 1
     - **98.9%**
   * - :math:`F_{12}`
     - 144
     - Composite
     - 48
     - 96
     - **33.3%**
   * - :math:`F_{13}`
     - 233
     - **Prime**
     - 232
     - 1
     - **99.6%**

Python Snippet
--------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import fibonacci_parastichy_survival, vogel_coords, vogel_polar_exact

   r, theta = vogel_polar_exact(9)
   assert r == sp.Integer(3)
   assert sp.simplify(theta - 18 * sp.pi * (2 - sp.GoldenRatio)) == 0

   rows = fibonacci_parastichy_survival(11)
   x, y = vogel_coords(113)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Vogel (1979) <vogel-1979>`, :cite:`Dirichlet (1837) <dirichlet-1837>`
- **Interactive Observatory**: :doc:`../observatory` · :doc:`../../crossroads`
- **Concepts**: :term:`Vogel Golden Spiral <vogel-golden-spiral>` · :term:`Sacks Spiral <sacks-spiral>`
