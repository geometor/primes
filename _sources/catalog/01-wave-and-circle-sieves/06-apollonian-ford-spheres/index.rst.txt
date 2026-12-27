:type: construction
:order: 6
:canonical_id: P.21
:canonical_name: apollonian_ford_spheres
:title: Apollonian Gasket & 3D Gaussian Ford Spheres
:subtitle: Descartes’ Circle Theorem, Integer Bends & Z[i] Sphere Packings
:family: 01-wave-and-circle-sieves
:featured_image: catalog/01-wave-and-circle-sieves/06-apollonian-ford-spheres/apollonian_ford_plate.png
:featured_image_alt: Apollonian Strip Gasket and 3D Gaussian Ford Spheres
:kicker: P.21 · Family 01 · Descartes (1643) & Ford (1938)
:description: Exact integer Descartes reflections filling the unit Ford strip [0, 1] × [0, 1] and 3D Ford spheres over the Gaussian integers Z[i].

P.21 · Apollonian Gasket & 3D Gaussian Ford Spheres
===================================================

.. image:: apollonian_ford_plate.png
   :alt: Apollonian–Ford strip gasket with integer Descartes bends and top-down plan view of 3D Gaussian Ford spheres over Z[i]
   :align: center
   :width: 100%

Exact Symbolic Geometry
-----------------------

Starting from the four mutually tangent generalized circles bounding the unit strip :math:`[0, 1] \times [0, 1]` — floor :math:`y = 0` (:math:`b = 0, w = -i`), ceiling :math:`y = 1` (:math:`b = 0, w = +i`), and Ford circles :math:`C(0/1), C(1/1)` (:math:`b = 2`) — **Descartes’ Circle Theorem** yields exact integer reflections:

.. math::

   b' = 2(b_1 + b_2 + b_3) - b_4, \qquad w' = 2(w_1 + w_2 + w_3) - w_4.

Every baseline Ford circle :math:`C(p/q)` appears natively with bend :math:`b = 2q^2` and height :math:`y = 1/(2q^2)`, while the upper interior cavities fill recursively with non-Ford Apollonian circles (starting with :math:`b = 24` centered at :math:`(1/2, 7/24)`).

.. picture:: apollonian_ford_gasket.svg
   :alt: Exact zero-float Explorer SVG of the Apollonian-Ford strip gasket

Lifting to :math:`\mathbb{Z}[i]` (3D Gaussian Ford Spheres)
------------------------------------------------------------

Replacing :math:`\mathbb{Q}` with reduced Gaussian fractions :math:`\alpha / \beta \in \mathbb{Q}(i)` generates a 3D packing of Ford spheres tangent to the complex plane :math:`z = 0`, each of radius :math:`1 / (2|\beta|^2)` — uniting **P.3** (Ford Circles) directly with **P.11** (Gaussian primes and moats).

Implemented in :mod:`geometor.primes.apollonian` (``descartes_fourth_bend``, ``apollonian_gasket_strip``, ``gaussian_ford_spheres``, ``are_ford_spheres_tangent``, and zero-float ``build_apollonian_ford_model``).

Cross-Links
-----------

- :doc:`../03-ford-circles/index` (**P.3**) — Base rational tangency packing.
- :doc:`../04-stern-brocot-poincare/index` (**P.15**) — Conformal Cayley lift into the Poincaré disk.
- :doc:`../../05-complex-lattices-and-spectral/01-complex-primes-moat/index` (**P.11**) — Gaussian integers :math:`\mathbb{Z}[i]`.
- :doc:`../../crossroads` — Live **Apollonian / GUE** Rosetta lens & **Bridge 11**.
