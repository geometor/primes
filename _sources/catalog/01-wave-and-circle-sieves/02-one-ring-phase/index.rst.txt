:type: construction
:order: 2
:canonical_id: P.2
:canonical_name: one_ring_phase
:excerpt: Wrapping each One Ring pulse round-trip onto the unit circle z_k(t) = exp(2πi(t−k)/k) turns Mac Baconai's silence product into a product of exact Rational Trigonometry chord quadrances Q(1, z_k).
:categories: 01-wave-and-circle-sieves
:tags: phase-ring, quadrance, baconai, wildberger

.. _one_ring_phase:
.. _P.2:

P.2 · Euler Phase Ring & Quadrance Product
==========================================

**Canonical**: ``one_ring_phase`` | **Originators**: :person:`Mac Baconai <mac-baconai>`, :person:`Norman J. Wildberger <norman-j-wildberger>` | **Date**: 2026 | **Field**: :math:`\mathbb{Q}(\zeta_k)` | **Module**: :mod:`geometor.primes.one_ring`

.. enunciation::

   Map each active pulse :math:`2 \le k < t` to its complex phase :math:`z_k(t) = e^{2\pi i (t-k)/k}` on the unit circle. The squared Euclidean distance from :math:`1 = (1, 0)` to :math:`z_k(t)` is the exact Rational Trigonometry :term:`quadrance <quadrance>` :math:`Q_k(t) = |1 - z_k(t)|^2 = 4\sin^2(\pi t / k)`, and the silence product :math:`\mathcal{R}(t) = \prod_{k=2}^{t-1} Q_k(t)` is strictly positive if and only if :math:`t` is prime.

.. picture:: model_phase_beat13.svg
   :alt: P.2 — Exact symbolic Euler phase ring and quadrance chords at beat t = 13

Exact Symbolic Certificate
--------------------------

.. list-table:: Machine-Verified Quadrance & Decay Milestones
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact / Verified Value
   * - Single-Factor Quadrance
     - :math:`Q_2(13) = 4`, :math:`Q_3(13) = 3`, :math:`Q_4(12) = 0`
   * - Silence Product at :math:`p = 13`
     - :math:`\mathcal{R}(13) \approx 710.312738` (:math:`\ln \mathcal{R}(13) \approx +6.5657`)
   * - Global Peak
     - :math:`p = 67` (:math:`\ln \mathcal{R}(67) \approx +10.889`, :math:`\mathcal{R} \approx 53{,}559`)
   * - First Sub-Unity Prime
     - :math:`p = 167` (:math:`\ln \mathcal{R}(167) \approx -2.617`)
   * - Float64 Underflow Mitigation
     - Use :func:`~geometor.primes.one_ring.silence_product_log` for :math:`\ln \mathcal{R}(t)`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import build_phase_model, quadrance_exact, silence_product_log

   assert quadrance_exact(2, 13) == 4
   assert quadrance_exact(3, 13) == 3
   assert silence_product_log(12) is None
   phase_13 = build_phase_model(13)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`One Ring to Rule Them All <baconai-2026>`, :cite:`Divine Proportions <wildberger-2005>`
- **Interactive Companion**: :doc:`../../../studies/one_ring/index`
- **Concepts**: :term:`Quadrance <quadrance>` · :term:`Silence Product <silence-product>`
