:type: construction
:order: 1
:canonical_id: P.9
:canonical_name: andrica_sacks_bound
:excerpt: Andrica's conjecture asserts √p_{n+1} − √p_n < 1 for all n ≥ 1—equivalently g_n < 2√p_n + 1, or consecutive primes never skipping one full revolution on the Sacks spiral.
:categories: 04-square-root-gap-bounds
:tags: andrica, prime-gaps, sacks

.. _andrica_sacks_bound:
.. _P.9:

P.9 · Andrica’s Conjecture & Sacks One-Turn Bound
=================================================

**Canonical**: ``andrica_sacks_bound`` | **Originators**: :person:`Dorin Andrica <dorin-andrica>`, Marek Wolf, Matt Visser | **Date**: 1986 | **Field**: :math:`\mathbb{Q}(\sqrt{p_n})` | **Module**: :mod:`geometor.primes.gaps`

.. enunciation::

   For every index :math:`n \ge 1`, let :math:`p_n` denote the :math:`n`-th prime and :math:`g_n = p_{n+1} - p_n`. :term:`Andrica’s conjecture <andrica-conjecture>` states:

   .. math::

      A_n = \sqrt{p_{n+1}} - \sqrt{p_n} < 1 \quad \Longleftrightarrow \quad g_n < 2\sqrt{p_n} + 1.

   Geometrically, consecutive primes on the :term:`Sacks spiral <sacks-spiral>` never skip a full :math:`2\pi` revolution.

.. image:: andrica_sacks_gap.png
   :alt: P.9 — Andrica difference sequence A_n and Sacks revolution jump from 7 to 11
   :width: 100%

Exact Symbolic Certificate
--------------------------

.. list-table:: Verified Milestones
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact / Verified Value
   * - Global Known Maximum
     - :math:`n = 4`: :math:`\sqrt{11} - \sqrt{7} \approx 0.67087` (:math:`g_4 = 4`)
   * - Exact Gap Ceiling at :math:`p_4 = 7`
     - :math:`2\sqrt{7} + 1 \approx 6.29150`
   * - Strong Andrica (:cite:`Visser, 2018 <visser-2018>`)
     - :math:`A_n < \frac{1}{2}` verified for all primes up to :math:`2^{64}` (finite small exceptions)
   * - Asymptotic Heuristic (:cite:`Wolf, 2010 <wolf-2010>`)
     - Ties :math:`A_n` decay to Cramér-scale maximal gap growth :math:`O((\ln p_n)^2)`

Python Snippet
--------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import andrica_diff_exact, andrica_gap_bound, verify_andrica

   assert andrica_diff_exact(4) == sp.sqrt(11) - sp.sqrt(7)
   assert andrica_gap_bound(7) == 2 * sp.sqrt(7) + 1
   ok, argmax_n, max_val = verify_andrica(500)
   assert ok and argmax_n == 4

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Andrica (1986) <andrica-1986>`, :cite:`Wolf (2010) <wolf-2010>`, :cite:`Visser (2018) <visser-2018>`
- **Concepts**: :term:`Andrica’s Conjecture <andrica-conjecture>` · :term:`Sacks Spiral <sacks-spiral>`
