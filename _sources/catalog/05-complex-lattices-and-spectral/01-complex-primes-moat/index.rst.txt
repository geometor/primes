:type: construction
:order: 1
:canonical_id: P.11
:canonical_name: complex_primes_moat
:excerpt: Extending primality to Z[i] and Z[ω] transforms primes into 4-fold Gaussian and 6-fold Eisenstein crystal lattices, raising the open Gaussian moat percolation problem.
:categories: 05-complex-lattices-and-spectral
:tags: gaussian-primes, eisenstein-primes, moat-problem

.. _complex_primes_moat:
.. _P.11:

P.11 · Gaussian & Eisenstein Prime Lattices & Moat Problem
==========================================================

**Canonical**: ``complex_primes_moat`` | **Originators**: :person:`Carl Friedrich Gauss <carl-friedrich-gauss>`, :person:`Gotthold Eisenstein <gotthold-eisenstein>`, :person:`Ellen Gethner <ellen-gethner>`, :person:`Stan Wagon <stan-wagon>` | **Date**: 1832–1998 | **Domain**: :math:`\mathbb{Z}[i]`, :math:`\mathbb{Z}[\omega]` | **Module**: :mod:`geometor.primes.spirals`

.. enunciation::

   Classify irreducible elements in the two principal quadratic rings of highest plane symmetry:

   - **Gaussian Integers** :math:`\mathbb{Z}[i]`: :math:`a + bi` is prime iff :math:`a^2 + b^2` is a rational prime (when :math:`a, b \ne 0`), or one coordinate vanishes and the other has prime magnitude :math:`p \equiv 3 \pmod{4}`.
   - **Eisenstein Integers** :math:`\mathbb{Z}[\omega]`, :math:`\omega = e^{2\pi i/3}`: :math:`a + b\omega` is prime iff norm :math:`a^2 - ab + b^2` is prime or equals :math:`p^2` for a rational prime :math:`p \equiv 2 \pmod{3}`.

   The :term:`Gaussian moat problem <gaussian-moat>` asks whether one can walk to infinity across Gaussian primes taking bounded steps of Euclidean length :math:`\le k`.

.. image:: complex_primes_moat.png
   :alt: P.11 — Gaussian moat island (step <= sqrt(2)) and Eisenstein hexagonal prime lattice
   :width: 100%

Percolation Certificate
-----------------------

.. list-table:: Lattice & Moat Invariants
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Exact / Computed Value
   * - Symmetry Group
     - :math:`D_4` (square, :math:`\mathbb{Z}[i]`) · :math:`D_6` (hexagonal, :math:`\mathbb{Z}[\omega]`)
   * - Moat Island (:math:`k = \sqrt{2}`)
     - Connected component of :math:`(1, 1)` is trapped with :math:`|C| = 100` and :math:`\max r < 12`
   * - Constellations (:cite:`Tao, 2005 <tao-2005>`)
     - Gaussian primes contain arbitrarily shaped finite constellations
   * - Generalization (:cite:`Prasad, 2014 <prasad-2014>`)
     - Delaunay triangulation extends moat walks to :math:`\mathbb{Z}[\omega]`

Python Snippet
--------------

.. code-block:: python

   import math
   from geometor.primes import gaussian_moat_component, is_eisenstein_prime, is_gaussian_prime

   assert is_gaussian_prime(1, 1) and is_gaussian_prime(3, 0)
   assert is_eisenstein_prime(2, 0) and is_eisenstein_prime(2, 1)
   island = gaussian_moat_component(math.sqrt(2), max_norm=400)
   assert max(math.hypot(a, b) for a, b in island) < 12.0

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Gauss (1832) <gauss-1832>`, :cite:`Eisenstein (1844) <eisenstein-1844>`, :cite:`Gethner, Wagon & Wick (1998) <gethner-wagon-wick-1998>`, :cite:`Tao (2005) <tao-2005>`, :cite:`Prasad (2014) <prasad-2014>`
- **Concepts**: :term:`Gaussian Prime <gaussian-prime>` · :term:`Gaussian Moat Problem <gaussian-moat>` · :term:`Eisenstein Prime <eisenstein-prime>`
