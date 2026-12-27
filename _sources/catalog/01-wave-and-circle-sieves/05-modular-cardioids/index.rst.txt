:type: construction
:order: 5
:canonical_id: P.19
:canonical_name: modular_cardioids
:excerpt: Connecting each residue k on S¹ to m·k (mod N) generates luminous (m−1)-cusp caustic envelopes (cardioid at m=2, nephroid at m=3); prime moduli yield clean bijections and single-orbit primitive-root webs while composite moduli fracture along divisors.
:categories: 01-wave-and-circle-sieves
:tags: modular-arithmetic, cardioids, nephroid, primitive-roots, one-ring

.. _modular_cardioids:
.. _P.19:

P.19 · Modular Multiplication Cardioids & Primitive-Root Webs
=============================================================

**Canonical**: ``modular_cardioids`` | **Lineage**: One Ring :math:`S^1` × Modular Arithmetic | **Domain**: :math:`k \mapsto m\cdot k \pmod N` on :math:`S^1` | **Module**: :mod:`geometor.primes.modular`

.. enunciation::

   Place :math:`N` evenly spaced points around Mac Baconai’s unit circle :math:`S^1` and draw the straight chord connecting :math:`k` to :math:`m \cdot k \pmod N`. When :math:`N = p` is **prime**, every nonzero multiplier :math:`m` produces a bijection whose chord envelope forms a crisp :math:`(m - 1)`-cusp caustic (**cardioid** at :math:`m = 2`, **nephroid** at :math:`m = 3`). Every **primitive root** :math:`g` modulo :math:`p` visits all :math:`p - 1` nonzero residues in one unbroken Hamiltonian cycle. When :math:`N` is **composite**, divisors collapse chords into fractured collisions.

.. image:: modular_cardioids_plate.png
   :alt: P.19 — Modular cardioid (N=113, m=2), nephroid (N=113, m=3), and composite fracture (N=114, m=3)
   :width: 100%

Primitive-Root Certificate (:math:`p = 113`)
--------------------------------------------

.. list-table:: Exact Modular Properties
   :widths: 34 66
   :header-rows: 1

   * - Invariant
     - Exact Value
   * - Cardioid Multiplier
     - :math:`m = 2` (1 cusp; order of ``2 mod 113`` is ``28``)
   * - Nephroid Multiplier
     - :math:`m = 3` (2 cusps; ``3`` **is a primitive root** mod ``113``, order ``112``)
   * - Primitive Root Count
     - :math:`\varphi(112) = 48` generators in :math:`(\mathbb{Z}/113\mathbb{Z})^\times`
   * - Composite Contrast
     - ``N = 114 = 2·3·19`` collapses multiples of ``3`` into ``38``-fold cycles

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import is_primitive_root, modular_multiplication_chords, primitive_roots

   assert primitive_roots(13) == [2, 6, 7, 11]
   assert is_primitive_root(3, 113) is True
   assert len(modular_multiplication_chords(113, 3)) == 113

Attribution & Cross-References
------------------------------

- **Related Models**: :doc:`../02-one-ring-phase/index` (``P.2``) · :doc:`../../02-parabolic-and-classical-sieves/03-primorial-wheel/index` (``P.20``) · :doc:`../../crossroads`
- **Concepts**: :term:`Modular Cardioid <modular-cardioid>` · :term:`Quadrance <quadrance>`
