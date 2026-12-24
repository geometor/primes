:type: construction
:order: 4
:canonical_id: P.15
:canonical_name: stern_brocot_poincare
:excerpt: The Stern–Brocot mediant tree generates every reduced rational in [0, 1] by exact addition (p+r)/(q+s). Under the Cayley transform into the Poincaré disk D, Ford circles become horocycles and Farey neighbors form a symmetric hyperbolic mandala.
:categories: 01-wave-and-circle-sieves
:tags: stern-brocot, poincare-disk, ford-circles, farey, exact-model

.. _stern_brocot_poincare:
.. _P.15:

P.15 · Stern–Brocot Tree & Poincaré Disk Farey Mandala
======================================================

**Canonical**: ``stern_brocot_poincare`` | **Originators**: :person:`Moritz Stern <moritz-stern>`, :person:`Achille Brocot <achille-brocot>` & :person:`Lester R. Ford Sr. <lester-r-ford>` | **Date**: 1858–1938 | **Field**: :math:`\mathbb{Q}` / :math:`\mathbb{H}^2` | **Module**: :mod:`geometor.primes.mertens`

.. enunciation::

   Starting from the boundary pair :math:`(0/1, 1/1)`, recursively inserting the Farey mediant :math:`(p + r)/(q + s)` between every adjacent pair generates every positive reduced rational in :math:`[0, 1]` exactly once inside the **Stern–Brocot tree**. Applying the symmetric Cayley transform

   .. math::

      w(z) = i\,\frac{(2z - 1) - i}{(2z - 1) + i}

   maps the upper half-plane :math:`\mathbb{H}^2` conformally onto the **Poincaré disk** :math:`\mathbb{D}`: every Ford circle :math:`C(p/q)` becomes a horocycle tangent to the rim :math:`\partial\mathbb{D}`, and every Farey tangency :math:`|ps - qr| = 1` becomes a hyperbolic geodesic.

.. image:: stern_brocot_poincare_plate.png
   :alt: P.15 — Stern-Brocot mediant tree paired with the conformal Poincare disk Farey mandala
   :width: 100%

Exact Symbolic Explorer Plate (Depth 4 Mediant Tree)
----------------------------------------------------

.. picture:: stern_brocot_d4.svg
   :alt: P.15 — Exact symbolic Explorer SVG of the depth-4 Stern-Brocot tree in Q^2

Exact Symbolic Certificate
--------------------------

.. list-table:: Verified Rational & Hyperbolic Invariants
   :widths: 34 66
   :header-rows: 1

   * - Invariant
     - Exact Value
   * - Cayley Anchor Points
     - :math:`0 \mapsto -1,\; \frac{1}{2} \mapsto -i,\; 1 \mapsto +1,\; \infty \mapsto +i`
   * - Depth-4 Mediant Count
     - ``15`` newly inserted fractions (:math:`1 + 2 + 4 + 8`)
   * - Geodesic Criterion
     - :math:`|p_1 q_2 - p_2 q_1| = 1` (identical to Ford tangency, :doc:`P.3 <../03-ford-circles/index>`)
   * - Symbolic Hygiene
     - Zero ``sp.Float`` values in :func:`~geometor.primes.mertens.build_stern_brocot_model`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import build_stern_brocot_model, poincare_disk_map, stern_brocot_tree

   triples = stern_brocot_tree(4)
   assert poincare_disk_map(0.5) == -1j
   sb_model = build_stern_brocot_model(4)  # exact Q^2, zero floats

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Stern (1858) / Brocot (1861) <stern-1858-brocot-1861>` · :cite:`Fractions (Ford, 1938) <ford-1938>`
- **Concepts**: :term:`Stern–Brocot Tree <stern-brocot-tree>` · :term:`Ford Circle <ford-circle>`
