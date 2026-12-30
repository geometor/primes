:type: construction
:order: 3
:canonical_id: P.3
:canonical_name: ford_circles_farey
:excerpt: Each reduced fraction p/q carries a circle of radius 1/(2q²) tangent to the real axis at p/q. Two distinct Ford circles are mutually tangent if and only if \|ps − qr\| = 1.
:categories: 01-wave-and-circle-sieves
:tags: ford-circles, farey, rational-model

.. _ford_circles_farey:
.. _P.3:

P.3 · Ford Circles & Farey Sequence Packing
===========================================

**Canonical**: ``ford_circles_farey`` | **Originator**: :person:`Lester R. Ford Sr. <lester-r-ford>` | **Date**: 1938 | **Field**: :math:`\mathbb{Q}` | **Module**: :mod:`geometor.primes.ford`

.. enunciation::

   For every reduced fraction :math:`p/q \in \mathbb{Q}` with :math:`\gcd(p, q) = 1`, define the :term:`Ford circle <ford-circle>` :math:`C(p/q)` centered at :math:`\bigl(p/q,\, 1/(2q^2)\bigr)` with radius :math:`1/(2q^2)`. Every circle is tangent to the real line at :math:`p/q`, no two overlap, and two distinct circles :math:`C(p/q)` and :math:`C(r/s)` are mutually tangent if and only if :math:`|ps - qr| = 1`—that is, precisely when they are neighbors in a Farey sequence :math:`F_Q`.

.. image:: ford_circles_plate.png
   :alt: P.3 — Ford circles and Farey sequence F8 on [0, 1]
   :width: 100%

Exact Symbolic Explorer Plate (:math:`F_6`)
-------------------------------------------

.. picture:: ford_circles_q6.svg
   :alt: P.3 — Interactive Explorer SVG of exact rational Ford circles F6

PRIMER 01 · FORD CIRCLES & HOFSTADTER’S BUTTERFLY (Film)
--------------------------------------------------------

.. youtube:: HJDht7farJg
   :aspect: 16:9
   :width: 100%
   :align: center

Picking up directly from ``PRIMER 00``’s unrolled ring, this film constructs exact Euclidean Ford circles via Farey mediants (``|ps − qr| = 1``), animates the prime comb versus composite eclipse, and connects directly to Hofstadter’s butterfly and the Poincaré disk. :doc:`Release Log <../../../log/26.362-184800/index>`.

Exact Symbolic Certificate
--------------------------

.. list-table:: Machine-Verified Rational Invariants
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact Value
   * - Circle Center & Radius
     - :math:`\bigl(\frac{p}{q},\, \frac{1}{2q^2}\bigr),\; r = \frac{1}{2q^2}`
   * - Pairwise Tangency Criterion
     - :math:`|p_1 q_2 - p_2 q_1| = 1`
   * - Exact Tangency Point
     - :math:`\bigl(\frac{x_1 r_2 + x_2 r_1}{r_1 + r_2},\, \frac{y_1 r_2 + y_2 r_1}{r_1 + r_2}\bigr) \in \mathbb{Q}^2`
   * - Farey Order :math:`F_4` / :math:`F_8`
     - :math:`|F_4| = 7` fractions · :math:`|F_8| = 23` fractions
   * - Symbolic Hygiene
     - Zero ``sp.Float`` values in :func:`~geometor.primes.ford.build_ford_circles_model`

Python Snippet
--------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import are_ford_tangent, build_ford_circles_model, farey_sequence

   seq = farey_sequence(4)
   assert are_ford_tangent(sp.Rational(1, 3), sp.Rational(1, 2))
   assert not are_ford_tangent(sp.Rational(1, 4), sp.Rational(1, 2))
   model_f6 = build_ford_circles_model(6)

Attribution & Cross-References
------------------------------

- **Primary Source**: :cite:`Fractions (Ford, 1938) <ford-1938>`
- **Concepts**: :term:`Ford Circle <ford-circle>` · :term:`Prime Number <prime-number>`
