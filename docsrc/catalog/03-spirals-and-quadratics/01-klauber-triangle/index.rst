:type: construction
:order: 1
:canonical_id: P.6
:canonical_name: klauber_triangle
:excerpt: Row r of the Klauber triangle arranges (r−1)² + 1 through r² symmetrically around r² − r + 1, turning Euler's prime-rich quadratic n² + n + 41 into a vertical column and diagonal streak.
:categories: 03-spirals-and-quadratics
:tags: klauber, euler, quadratics

.. _klauber_triangle:
.. _P.6:

P.6 · Klauber Prime Triangle
============================

**Canonical**: ``klauber_triangle`` | **Originator**: :person:`Laurence M. Klauber <laurence-klauber>` | **Date**: 1932 | **Domain**: :math:`\mathbb{Z}^2` | **Module**: :mod:`geometor.primes.spirals`

.. enunciation::

   Arrange the positive integers in centered rows so that row :math:`r \ge 1` contains :math:`2r - 1` integers running from :math:`(r - 1)^2 + 1` to :math:`r^2`. The central column (:math:`\text{col} = 0`) holds :math:`r^2 - r + 1`, and parallel diagonals trace quadratic polynomials :math:`n^2 + n + c`, aligning :person:`Leonhard Euler <leonhard-euler>`’s :math:`n^2 + n + 41` family thirty-one years before the Ulam spiral.

.. image:: klauber_triangle.png
   :alt: P.6 — Klauber prime triangle rows 1 through 30
   :width: 100%

Coordinate Certificate
----------------------

.. list-table:: Structural Invariants
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact Formula
   * - Row Index
     - :math:`r = \lfloor\sqrt{n - 1}\rfloor + 1`
   * - Central Spine
     - :math:`c(r) = r^2 - r + 1` (e.g., ``1, 3, 7, 13, 21, 31, 43``)
   * - Column Offset
     - :math:`\text{col}(n) = n - (r^2 - r + 1)`
   * - Euler Family
     - :math:`n^2 + n + 41` is prime for all :math:`0 \le n \le 39`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import klauber_coords

   assert klauber_coords(1) == (0, 1)
   assert klauber_coords(43) == (0, 7)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Klauber (1932) <klauber-1932>`, :cite:`Euler (1737) <euler-1737>`
- **Concepts**: :term:`Klauber Triangle <klauber-triangle>` · :term:`Ulam Spiral <ulam-spiral>`
