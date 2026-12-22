:type: construction
:order: 2
:canonical_id: P.10
:canonical_name: gap_conjectures_hierarchy
:excerpt: A comparative geometric hierarchy linking Legendre's consecutive squares, Oppermann's split intervals, Brocard's prime squares, and Firoozbakht's monotonic n-th roots.
:categories: 04-square-root-gap-bounds
:tags: legendre, oppermann, brocard, firoozbakht, cramer

.. _gap_conjectures_hierarchy:
.. _P.10:

P.10 · Prime-Gap Conjecture Hierarchy
=====================================

**Canonical**: ``gap_conjectures_hierarchy`` | **Originators**: :person:`Adrien-Marie Legendre <adrien-marie-legendre>`, :person:`Ludvig Oppermann <ludvig-oppermann>`, :person:`Henri Brocard <henri-brocard>`, :person:`Farideh Firoozbakht <farideh-firoozbakht>` | **Date**: 1798–1982 | **Domain**: :math:`\mathbb{R}_{>0}` | **Module**: :mod:`geometor.primes.gaps`

.. enunciation::

   Four classical conjectures bound the spacing of primes between consecutive squares or powers:

   - **Legendre (1798)**: at least one prime lies in :math:`(n^2, (n+1)^2)` for all :math:`n \ge 1`.
   - **Oppermann (1882)**: at least one prime lies in each half :math:`(n^2, n(n+1))` and :math:`(n(n+1), (n+1)^2)` for all :math:`n > 1` (implies both Legendre and Andrica).
   - **Brocard (1904)**: at least four primes lie in :math:`(p_n^2, p_{n+1}^2)` for all :math:`n \ge 2`.
   - **Firoozbakht (1982)**: the root sequence :math:`p_n^{1/n}` strictly decreases for all :math:`n \ge 1`.

.. image:: gap_conjectures_hierarchy.png
   :alt: P.10 — Legendre/Oppermann prime counts and Firoozbakht monotonic decay
   :width: 100%

Verification Certificate
------------------------

.. list-table:: Implication Strength & Finite Checks
   :widths: 30 35 35
   :header-rows: 1

   * - Conjecture
     - Geometric Interval / Bound
     - Verifier in ``geometor.primes.gaps``
   * - :term:`Legendre <legendre-conjecture>`
     - :math:`(n^2, (n+1)^2)` (1 turn on Sacks)
     - ``verify_legendre(100) == True``
   * - :term:`Oppermann <oppermann-conjecture>`
     - :math:`(n^2, n(n+1))` & :math:`(n(n+1), (n+1)^2)`
     - ``verify_oppermann(100) == True``
   * - :term:`Brocard <brocard-conjecture>`
     - :math:`\pi(p_{n+1}^2) - \pi(p_n^2) \ge 4`
     - Cross-referenced (implies Oppermann scale)
   * - :term:`Firoozbakht <firoozbakht-conjecture>`
     - :math:`p_{n+1}^{1/(n+1)} < p_n^{1/n}`
     - ``verify_firoozbakht(200) == True``

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import verify_firoozbakht, verify_legendre, verify_oppermann

   assert verify_legendre(100)
   assert verify_oppermann(100)
   assert verify_firoozbakht(200)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Legendre (1798) <legendre-1798>`, :cite:`Oppermann (1882) <oppermann-1882>`, :cite:`Cramér (1936) <cramer-1936>`
- **Concepts**: :term:`Legendre’s Conjecture <legendre-conjecture>` · :term:`Oppermann’s Conjecture <oppermann-conjecture>` · :term:`Brocard’s Conjecture <brocard-conjecture>` · :term:`Firoozbakht’s Conjecture <firoozbakht-conjecture>`
