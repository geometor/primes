Comparative Table of All 23 Prime Models
=========================================

Side-by-side comparison of geometric families, domains, exact algebraic number fields, symbolic model availability, and governing :mod:`geometor.primes` modules for ``P.1`` through ``P.23``.

.. list-table::
   :widths: 6 22 21 15 9 13 14
   :header-rows: 1

   * - Index
     - Canonical Name
     - Model
     - Originator(s)
     - Year
     - Domain / Field
     - Module & Plate
   * - ``P.1``
     - ``one_ring_pool``
     - :doc:`One Ring Circular Pool <01-wave-and-circle-sieves/01-one-ring-pool/index>`
     - Baconai
     - 2026
     - Disk :math:`r = \frac{1}{2}`, :math:`\mathbb{Q}`
     - ``one_ring`` · SVG
   * - ``P.2``
     - ``one_ring_phase``
     - :doc:`Euler Phase Ring & Quadrance <01-wave-and-circle-sieves/02-one-ring-phase/index>`
     - Baconai, Wildberger
     - 2026
     - :math:`S^1`, :math:`\mathbb{Q}(\zeta_k)`
     - ``one_ring`` · SVG
   * - ``P.3``
     - ``ford_circles_farey``
     - :doc:`Ford Circles & Farey Packing <01-wave-and-circle-sieves/03-ford-circles/index>`
     - Ford
     - 1938
     - :math:`\mathbb{H}`, :math:`\mathbb{Q}`
     - ``ford`` · SVG + PNG
   * - ``P.4``
     - ``sieve_of_eratosthenes``
     - :doc:`Sieve of Eratosthenes <02-parabolic-and-classical-sieves/01-eratosthenes-sieve/index>`
     - Eratosthenes, Nicomachus
     - c. 200 BCE
     - :math:`\mathbb{N}` grid
     - ``sieves`` · PNG
   * - ``P.5``
     - ``parabola_sieve``
     - :doc:`Matiyasevich–Stechkin Parabola <02-parabolic-and-classical-sieves/02-parabola-sieve/index>`
     - Matiyasevich, Stechkin
     - 1999
     - :math:`x = y^2`, :math:`\mathbb{Z}`
     - ``sieves`` · SVG + PNG
   * - ``P.6``
     - ``klauber_triangle``
     - :doc:`Klauber Prime Triangle <03-spirals-and-quadratics/01-klauber-triangle/index>`
     - Klauber, Euler
     - 1932
     - :math:`\mathbb{Z}^2` triangle
     - ``spirals`` · PNG
   * - ``P.7``
     - ``ulam_spiral``
     - :doc:`Ulam Square Spiral <03-spirals-and-quadratics/02-ulam-spiral/index>`
     - Stein, Ulam, Wells
     - 1964
     - :math:`\mathbb{Z}^2` square
     - ``spirals`` · SVG + PNG
   * - ``P.8``
     - ``sacks_spiral``
     - :doc:`Sacks Archimedean Spiral <03-spirals-and-quadratics/03-sacks-spiral/index>`
     - Sacks
     - 1994
     - :math:`(\sqrt{n}, 2\pi\sqrt{n})`
     - ``spirals`` · PNG
   * - ``P.9``
     - ``andrica_sacks_bound``
     - :doc:`Andrica’s Conjecture <04-square-root-gap-bounds/01-andrica-conjecture/index>`
     - Andrica, Wolf, Visser
     - 1986
     - :math:`\mathbb{Q}(\sqrt{p_n})`
     - ``gaps`` · PNG
   * - ``P.10``
     - ``gap_conjectures_hierarchy``
     - :doc:`Gap Conjecture Hierarchy <04-square-root-gap-bounds/02-gap-conjectures-hierarchy/index>`
     - Legendre, Oppermann, Firoozbakht
     - 1798–1982
     - :math:`\mathbb{R}_{>0}`
     - ``gaps`` · PNG
   * - ``P.11``
     - ``complex_primes_moat``
     - :doc:`Gaussian & Eisenstein Moats <05-complex-lattices-and-spectral/01-complex-primes-moat/index>`
     - Gauss, Eisenstein, G–W–W
     - 1832–1998
     - :math:`\mathbb{Z}[i]`, :math:`\mathbb{Z}[\omega]`
     - ``spirals`` · PNG
   * - ``P.12``
     - ``riemann_explicit_formula``
     - :doc:`Riemann Spectral Dual <05-complex-lattices-and-spectral/02-riemann-explicit-formula/index>`
     - Riemann
     - 1859
     - :math:`\psi(x)` vs. :math:`\zeta(\rho)`
     - ``spectral`` · PNG
   * - ``P.13``
     - ``atg_jagged_surface``
     - :doc:`ATG Solid & Jagged Surface <04-square-root-gap-bounds/03-atg-jagged-surface/index>`
     - Baconai
     - 2026
     - :math:`K_n \subset \mathbb{Z}^3`, :math:`\mathbb{Q}`
     - ``jagged_surface`` · SVG + PNG
   * - ``P.14``
     - ``hofstadter_butterfly_ford``
     - :doc:`Hofstadter’s Butterfly & Ford Circles <05-complex-lattices-and-spectral/03-hofstadter-butterfly/index>`
     - Hofstadter, Ford, Baconai
     - 1976–2026
     - :math:`\alpha \in [0, 1],\; E \in [-4, 4]`
     - ``hofstadter`` · PNG
   * - ``P.15``
     - ``stern_brocot_poincare``
     - :doc:`Stern–Brocot & Poincaré Disk <01-wave-and-circle-sieves/04-stern-brocot-poincare/index>`
     - Stern, Brocot, Ford
     - 1858–1938
     - :math:`\mathbb{Q}`, :math:`\mathbb{D} \cong \mathbb{H}^2`
     - ``mertens`` · SVG + PNG
   * - ``P.16``
     - ``mertens_ford_ring``
     - :doc:`Redheffer & Mertens Center of Mass <05-complex-lattices-and-spectral/04-mertens-ford-ring/index>`
     - Mertens, Redheffer, Ford
     - 1897–2026
     - :math:`S^1`, :math:`M_n(\mathbb{Z})`
     - ``mertens`` · PNG
   * - ``P.17``
     - ``polar_prime_galaxy``
     - :doc:`Polar Prime Galaxy (p, p) <03-spirals-and-quadratics/04-polar-prime-galaxy/index>`
     - Dirichlet, Sanderson
     - 1837–2019
     - :math:`(p\cos p,\; p\sin p)`
     - ``spirals`` · PNG
   * - ``P.18``
     - ``vogel_golden_spiral``
     - :doc:`Vogel Golden-Angle Sunflower <03-spirals-and-quadratics/05-vogel-golden-spiral/index>`
     - Vogel
     - 1979
     - :math:`(\sqrt{n},\; 2\pi n(2-\varphi))`
     - ``spirals`` · PNG
   * - ``P.19``
     - ``modular_cardioids``
     - :doc:`Modular Cardioids & Caustics <01-wave-and-circle-sieves/05-modular-cardioids/index>`
     - One Ring × Modular
     - 2026
     - :math:`S^1,\; \mathbb{Z}/N\mathbb{Z}`
     - ``modular`` · PNG
   * - ``P.20``
     - ``primorial_wheel``
     - :doc:`Concentric Primorial Wheels <02-parabolic-and-classical-sieves/03-primorial-wheel/index>`
     - Eratosthenes, Mertens
     - 1874
     - :math:`\mathbb{Z}/P_k\#\mathbb{Z},\; \mathbb{Q}(\sqrt{3})`
     - ``modular`` · SVG + PNG
   * - ``P.21``
     - ``apollonian_ford_spheres``
     - :doc:`Apollonian Gasket & 3D Ford Spheres <01-wave-and-circle-sieves/06-apollonian-ford-spheres/index>`
     - Descartes, Ford
     - 1643–1938
     - :math:`\mathbb{Q}^2,\; \mathbb{Q}(i)^3`
     - ``apollonian`` · SVG + PNG
   * - ``P.22``
     - ``goldbach_mirror``
     - :doc:`Goldbach Comet & Twin One-Ring Mirror <01-wave-and-circle-sieves/07-goldbach-mirror/index>`
     - Goldbach, Hardy–Littlewood
     - 1742–1923
     - :math:`2\mathbb{N},\; S^1 \times S^1`
     - ``goldbach`` · PNG
   * - ``P.23``
     - ``gue_spectral_repulsion``
     - :doc:`GUE Zeta Repulsion & Butterfly <05-complex-lattices-and-spectral/05-gue-spectral-repulsion/index>`
     - Montgomery, Odlyzko
     - 1973–1987
     - :math:`\gamma_1\dots\gamma_{100},\; \mathbb{R}_{>0}`
     - ``spectral`` · PNG
