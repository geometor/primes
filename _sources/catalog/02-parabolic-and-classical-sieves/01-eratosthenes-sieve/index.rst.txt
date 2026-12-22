:type: construction
:order: 1
:canonical_id: P.4
:canonical_name: sieve_of_eratosthenes
:excerpt: Mark multiples of each surviving prime p ≤ √N starting at p². The uncrossed integers form the complete list of primes up to N in O(N log log N) operations.
:categories: 02-parabolic-and-classical-sieves
:tags: classical-sieve, eratosthenes, nicomachus

.. _sieve_of_eratosthenes:
.. _P.4:

P.4 · Sieve of Eratosthenes
===========================

**Canonical**: ``sieve_of_eratosthenes`` | **Originators**: :person:`Eratosthenes <eratosthenes>`, :person:`Nicomachus <nicomachus>` | **Date**: c. 200 BCE | **Domain**: :math:`\mathbb{N}` | **Module**: :mod:`geometor.primes.sieves`

.. enunciation::

   Arrange integers :math:`2, 3, \dots, N` in a tabular array. Repeatedly take the smallest uncrossed integer :math:`p \le \sqrt{N}` and eliminate every multiple :math:`p^2, p^2 + p, p^2 + 2p, \dots \le N`. Every surviving integer is prime.

.. image:: eratosthenes_grid.png
   :alt: P.4 — Sieve of Eratosthenes 10x10 grid for integers 1 to 100
   :width: 92%

Algorithmic Certificate
-----------------------

.. list-table:: Complexity & One Ring Correspondence
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Value
   * - Time Complexity
     - :math:`O(N \log \log N)` (array slice stride marking)
   * - Elimination Threshold
     - Sieving stops at :math:`p \le \lfloor\sqrt{N}\rfloor` (:math:`p \le 7` for :math:`N = 100`)
   * - Survivor Count (:math:`N = 100`)
     - :math:`\pi(100) = 25` primes
   * - One Ring Duality
     - Silence-triggered emission emits only surviving primes and counts :math:`\omega(t)`

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import eratosthenes_primes

   primes = eratosthenes_primes(100)
   assert len(primes) == 25
   assert primes[-1] == 97

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Introductio Arithmetica <nicomachus-introductio>`, :cite:`Elements <euclid-elements>`
- **Concepts**: :term:`Sieve of Eratosthenes <sieve-of-eratosthenes>` · :term:`Prime Number <prime-number>`
