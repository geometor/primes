:type: construction
:order: 2
:canonical_id: P.5
:canonical_name: parabola_sieve
:excerpt: Every straight chord joining (i², −i) to (j², j) on the parabola x = y² for integers i, j ≥ 2 intersects the x-axis at the exact composite product i·j, leaving primes untouched.
:categories: 02-parabolic-and-classical-sieves
:tags: parabola-sieve, exact-model, matiyasevich, stechkin

.. _parabola_sieve:
.. _P.5:

P.5 · Matiyasevich–Stechkin Parabola Sieve
==========================================

**Canonical**: ``parabola_sieve`` | **Originators**: :person:`Yuri Matiyasevich <yuri-matiyasevich>`, :person:`Boris Stechkin <boris-stechkin>` | **Date**: 1999 (nomogram 1971) | **Field**: :math:`\mathbb{Q}` | **Module**: :mod:`geometor.primes.sieves`

.. enunciation::

   Plot the parabola :math:`x = y^2` and mark the integer lattice points :math:`L_i = (i^2, -i)` on its lower branch and :math:`U_j = (j^2, j)` on its upper branch for integers :math:`i, j \ge 2`. Every straight chord :math:`L_i U_j` crosses the horizontal axis :math:`y = 0` at the exact product :math:`x = i \cdot j`. Consequently, an integer :math:`n \ge 2` on the :math:`x`-axis is prime if and only if no chord passes through :math:`(n, 0)`.

.. image:: parabola_sieve_plate.png
   :alt: P.5 — Matiyasevich-Stechkin parabola sieve x = y² up to x = 24
   :width: 100%

Exact Symbolic Explorer Plate (:math:`x \le 12`)
------------------------------------------------

.. picture:: parabola_sieve_12.svg
   :alt: P.5 — Interactive Explorer SVG of exact symbolic parabola sieve up to x = 12

Exact Algebraic Proof & Certificate
-----------------------------------

By similar right triangles, the chord joining :math:`(i^2, -i)` and :math:`(j^2, j)` satisfies:

.. math::

   x_0 = i^2 - (-i)\,\frac{j^2 - i^2}{j - (-i)} = i^2 + i(j - i) = i \cdot j.

.. list-table:: Machine-Verified Symbolic Certificate
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact Value
   * - Parabola Curve
     - :math:`x = y^2` (rational parametrization :math:`(t^2, t)`)
   * - Chord Intercept Formula
     - :func:`~geometor.primes.sieves.parabola_chord_intercept`: exact :math:`i \cdot j \in \mathbb{Z}`
   * - Untouched Primes (:math:`x \le 24`)
     - ``2, 3, 5, 7, 11, 13, 17, 19, 23`` (9 primes)
   * - Symbolic Hygiene
     - Zero ``sp.Float`` values in :func:`~geometor.primes.sieves.build_parabola_sieve_model`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import build_parabola_sieve_model, parabola_chord_intercept

   assert parabola_chord_intercept(3, 5) == 15
   model_12 = build_parabola_sieve_model(12)

Attribution & Cross-References
------------------------------

- **Primary Source**: :cite:`A Visual Sieve for Prime Numbers <matiyasevich-stechkin-1999>`
- **Concepts**: :term:`Parabola Sieve <parabola-sieve>` · :term:`Prime Number <prime-number>`
