:type: construction
:order: 3
:canonical_id: P.14
:canonical_name: hofstadter_butterfly_ford
:excerpt: Harper's Bloch potential 2 − 2cos(2πn/k) = 4sin²(πn/k) equals the One Ring quadrance factor, while the fractal gaps of Hofstadter's butterfly lock onto Farey/Ford circle tangency \|ps − qr\| = 1.
:categories: 05-complex-lattices-and-spectral
:tags: hofstadter, ford-circles, one-ring, spectral

.. _hofstadter_butterfly_ford:
.. _P.14:

P.14 · Hofstadter’s Butterfly & Ford Circles
============================================

**Canonical**: ``hofstadter_butterfly_ford`` | **Originator**: :person:`Douglas R. Hofstadter <douglas-hofstadter>` | **Date**: 1976 | **Domain**: :math:`\alpha = p/q \in [0, 1],\; E \in [-4, 4]` | **Module**: :mod:`geometor.primes.hofstadter`

.. enunciation::

   For a Bloch electron on a 2D square lattice threaded by rational magnetic flux :math:`\alpha = p/q` (:math:`\gcd(p, q) = 1`), the Harper eigenvalue spectrum breaks into :math:`q` bands inside :math:`[-4, 4]` whose shifted on-site potential equals the One Ring quadrance factor at :math:`\alpha = 1/k`:

   .. math::

      V(n) = 2 - 2\cos\!\left(\frac{2\pi n}{k}\right) = 4\sin^2\!\left(\frac{\pi n}{k}\right) = \bigl|1 - z_k(n)\bigr|^2.

   Across the flux axis :math:`\alpha \in [0, 1]`, the largest forbidden spectral gaps and nested sub-butterflies organize along Farey-adjacent rational pairs :math:`(p/q, r/s)` satisfying :math:`|ps - qr| = 1`—the exact mutual tangency criterion of :term:`Ford circles <ford-circle>` :math:`C(p/q)` and :math:`C(r/s)` (:doc:`P.3 <../../01-wave-and-circle-sieves/03-ford-circles/index>`).

.. image:: hofstadter_ford_plate.png
   :alt: P.14 — Hofstadter's Butterfly aligned vertically over Ford Circle packing F12
   :width: 100%

PRIMER 01 · FORD CIRCLES & HOFSTADTER’S BUTTERFLY (Film)
--------------------------------------------------------

.. youtube:: HJDht7farJg
   :aspect: 16:9
   :width: 100%
   :align: center

Watch the live :math:`F_{36}` butterfly lock over the Euclidean Ford skyline, fold through the Cayley transform into the Poincaré disk, and resolve into Riemann GUE level repulsion. :doc:`Release Log <../../../log/26.362-184800/index>`.

Quantum–Rational Certificate
----------------------------

.. list-table:: Verified Structural Correspondences
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Verified Value
   * - Potential–Quadrance Lock
     - :math:`2 - 2\cos(2\pi n/k) = 4\sin^2(\pi n/k)` exact in SymPy (:math:`k \in \{2..7\}`)
   * - Band Count at Flux :math:`p/q`
     - Exactly :math:`q` energy bands, symmetric under :math:`E \leftrightarrow -E`
   * - Gap / Circle Tangency
     - Every Farey neighbor pair obeys :math:`|ps - qr| = 1` with mediant :math:`(p+r)/(q+s)`
   * - Plate Resolution
     - :math:`F_{48}` butterfly locked vertically over :math:`F_{12}` Ford circle baseline

Python Snippet
--------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import (
       harper_potential_quadrance_exact,
       hofstadter_bands,
       hofstadter_ford_gap_triples,
       quadrance_exact,
   )

   assert sp.simplify(
       harper_potential_quadrance_exact(13, sp.Rational(1, 5)) - quadrance_exact(5, 13)
   ) == 0
   bands_1_3 = hofstadter_bands(1, 3)
   triples = hofstadter_ford_gap_triples(5)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Energy levels of Bloch electrons (Hofstadter, 1976) <hofstadter-1976>` · :cite:`Fractions (Ford, 1938) <ford-1938>` · :cite:`One Ring (Baconai, 2026) <baconai-2026>`
- **Concepts**: :term:`Hofstadter Butterfly <hofstadter-butterfly>` · :term:`Ford Circle <ford-circle>` · :term:`Quadrance <quadrance>`
