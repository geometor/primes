:type: construction
:order: 1
:canonical_id: P.1
:canonical_name: one_ring_pool
:excerpt: A circular disk of radius 1/2 emits a pulse at every integer beat k ≥ 2 traveling at speed 1/k. Beat t is prime if and only if zero earlier pulses return to the center.
:categories: 01-wave-and-circle-sieves
:tags: wave-sieve, rational-model, baconai

.. _one_ring_pool:
.. _P.1:

P.1 · One Ring Circular Wave Pool
=================================

**Canonical**: ``one_ring_pool`` | **Originator**: :person:`Mac Baconai <mac-baconai>` | **Date**: 2026 | **Field**: :math:`\mathbb{Q}` | **Module**: :mod:`geometor.primes.one_ring`

.. enunciation::

   At the center of a circular pool of radius :math:`\frac{1}{2}`, emit a pulse at every integer beat :math:`k \ge 2` traveling radially at constant speed :math:`1/k` and reflecting without loss off the rim. An integer :math:`t \ge 2` is prime if and only if no earlier pulse :math:`k < t` returns to the center at beat :math:`t`.

.. picture:: model_pool_beat13.svg
   :alt: P.1 — Exact symbolic One Ring circular pool at prime beat t = 13

Exact Symbolic Certificate
--------------------------

.. list-table:: Machine-Verified Invariants (Beat t = 13)
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact Value
   * - Pool Radius
     - :math:`R_{\text{disk}} = \frac{1}{2}` (exact rational diameter :math:`1`)
   * - Pulse Radius Law
     - :math:`r_k(t) = \min\!\left(\frac{t \bmod k}{k},\, 1 - \frac{t \bmod k}{k}\right) \in \mathbb{Q}`
   * - Return Condition
     - Pulse :math:`k` returns at :math:`t = k(r + 1)` with :math:`r \ge 1` (:math:`k \mid t,\; 2 \le k < t`)
   * - Beat 12 vs. Beat 13
     - ``proper_divisors(12) = [2, 3, 4, 6]`` (4 returns); ``proper_divisors(13) = []`` (silence)
   * - Symbolic Hygiene
     - Zero ``sp.Float`` values in :func:`~geometor.primes.one_ring.build_pool_model`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import build_pool_model, ripple_radius_exact, ripple_direction

   assert ripple_radius_exact(5, 12) == sp.Rational(2, 5)
   assert ripple_direction(7, 12) == "inward"
   pool_13 = build_pool_model(13)  # exact symbolic Model, auto_intersect=False

Attribution & Cross-References
------------------------------

- **Primary Source**: :cite:`One Ring to Rule Them All <baconai-2026>`
- **Interactive Companion**: :doc:`../../../studies/one_ring/index` (unbounded viewer for :math:`t = 250`, :math:`1{,}299{,}709`, and Web Audio)
- **Concepts**: :term:`Prime Number <prime-number>` · :term:`Silence Product <silence-product>`
