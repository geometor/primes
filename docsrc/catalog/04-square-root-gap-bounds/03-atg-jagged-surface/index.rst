:type: construction
:order: 3
:canonical_id: P.13
:canonical_name: atg_jagged_surface
:excerpt: A 3D convex hull K_n of composite rectangles (k, m, km) turns primality into zero volume gain, encodes Andrica's conjecture as an exact integer ruler H = floor(p / floor(sqrt(p))), and tracks odd-time gaps with the jagged-surface tilted ruler.
:categories: 04-square-root-gap-bounds
:tags: andrica, atg-solid, jagged-surface, baconai, exact-model

.. _atg_jagged_surface:
.. _P.13:

P.13 · ATG Solid & Jagged Surface (Tilted Ruler)
================================================

**Canonical**: ``atg_jagged_surface`` | **Originator**: :person:`Mac Baconai <mac-baconai>` | **Date**: 2026 | **Field**: :math:`\mathbb{Q}` (hull & :math:`k`–:math:`z` projection) | **Module**: :mod:`geometor.primes.jagged_surface`

.. enunciation::

   Form the 3D convex hull :math:`K_n = \operatorname{conv}\{(k, m, km) : k, m \in \mathbb{Z},\; 2 \le k \le m,\; km \le n\}` (:term:`ATG solid <atg-solid>`). For :math:`n \ge 13`, :math:`n` is prime iff :math:`K_n = K_{n-1}` (zero volume gain). For odd prime :math:`p \ge 13` with :math:`h = \lfloor\sqrt{p}\rfloor` and :math:`H = \lfloor p/h\rfloor`, Andrica’s inequality :math:`\sqrt{q} - \sqrt{p} < 1` is equivalent to :math:`(q - p)/2 \le H`. On the odd-time :term:`jagged surface <jagged-surface>`, the :term:`tilted ruler <tilted-ruler>` :math:`T(t) = \min_k (z_k(t) + 2k)` identifies the next occupied odd time.

.. image:: atg_jagged_surface_plate.png
   :alt: P.13 — Jagged surface odd profile, tilted ruler at t = 113, and non-accumulating roughness across 113 to 135
   :width: 100%

Exact Symbolic Explorer Plate (:math:`k`–:math:`z` Projection at :math:`n = 113`)
---------------------------------------------------------------------------------

.. picture:: atg_kz_projection_113.svg
   :alt: P.13 — Exact symbolic k–z projection of parabolic births and last returns at n = 113

Exact Symbolic & Ledger Certificate
-----------------------------------

.. list-table:: Machine-Verified Notebook Invariants (:math:`p = 113 \to 127`)
   :widths: 34 66
   :header-rows: 1

   * - Invariant
     - Exact / Verified Value
   * - Completed Volume :math:`T(113)`
     - :math:`\frac{109}{12}(113\alpha - C) \approx 5{,}447.332672` (:math:`h = 10`)
   * - Diameter Budget :math:`B(113)`
     - :math:`T_{10}(113 + 2\sqrt{113} + 1) - T_{10}(113) \approx 3{,}421.7697`
   * - Integer Ruler :math:`R = (h, H, hH)`
     - ``(10, 11, (10, 11, 110))`` — 7 of 11 odd steps used to ``127``
   * - Depth & Tilted Ruler
     - ``D(113) = 14`` · ``T(115) = 117`` · ``T(125) = 129`` (silence at ``127``)
   * - Roughness Sequence (113..127)
     - ``[12, 20, 42, 26, 12, 18, 14, 14]`` (resets at :math:`121 = 11^2`)
   * - Recovery Scale Bound
     - :math:`2h - 6\sqrt{2h} \le D(p) \le 2h` verified at ``13, 113, 523, 1009``
   * - Symbolic Hygiene
     - Zero ``sp.Float`` values in :func:`~geometor.primes.jagged_surface.build_atg_kz_model`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import (
       atg_completed_volume_exact,
       atg_diameter_budget,
       atg_integer_ruler,
       build_atg_kz_model,
       jagged_depth,
       jagged_roughness,
       tilted_ruler_next,
   )

   assert atg_integer_ruler(113) == (10, 11, (10, 11, 110))
   assert jagged_depth(113) == 14
   assert tilted_ruler_next(125) == 129
   assert [jagged_roughness(t) for t in range(113, 129, 2)] == [12, 20, 42, 26, 12, 18, 14, 14]
   kz_113 = build_atg_kz_model(113)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`ATG Andrica / The jagged surface <baconai-2026-jagged-surface>` · :cite:`HPIM-ATG-3D: The geometric residual <baconai-2026-hpim>`
- **Interactive Companion & Poetry**: :doc:`../../../studies/jagged_surface/index` (live 3D simulator, 29-page PDF, and *The Three-Surfaced Stone*)
- **Concepts**: :term:`ATG Solid <atg-solid>` · :term:`Jagged Surface <jagged-surface>` · :term:`Tilted Ruler <tilted-ruler>` · :term:`Andrica’s Conjecture <andrica-conjecture>`
