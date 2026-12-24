:type: construction
:order: 4
:canonical_id: P.17
:canonical_name: polar_prime_galaxy
:excerpt: Plotting primes at polar coordinates (r, θ) = (p, p) radians exposes multi-armed galaxies driven by the continued-fraction convergents of 2π (44/7 and Zu Chongzhi's 710/113) and Dirichlet's totient arm theorem.
:categories: 03-spirals-and-quadratics
:tags: polar-galaxy, dirichlet, continued-fractions, spirals

.. _polar_prime_galaxy:
.. _P.17:

P.17 · Polar Prime Galaxy (``(p, p)``)
======================================

**Canonical**: ``polar_prime_galaxy`` | **Originators**: :person:`Peter Gustav Lejeune Dirichlet <dirichlet-1837>`, Grant Sanderson | **Date**: 1837–2019 | **Domain**: :math:`(p\cos p,\; p\sin p)` | **Module**: :mod:`geometor.primes.spirals`

.. enunciation::

   Plot each prime :math:`p` at polar radius :math:`r = p` and angle :math:`\theta = p` **radians**. Rather than scattering randomly, primes organize into breathtaking galactic arms. Every close rational approximation :math:`m/k \approx 2\pi` wraps :math:`m` nearly radial rays around :math:`k` turns; by **Dirichlet’s theorem on primes in arithmetic progressions**, exactly :math:`\varphi(m)` of those arms sustain infinitely many primes while :math:`m - \varphi(m)` vanish as dark composite ghost corridors.

.. image:: polar_prime_galaxy_plate.png
   :alt: P.17 — Polar Prime Galaxy across three scales revealing 44/7 (20 prime arms) and 710/113 (280 crystalline rays)
   :width: 100%

.. tip::

   Explore this galaxy interactively with zoom up to :math:`N = 100{,}000`, residue colorizers, live turn-angle sweeps, and QHD frame export in the :doc:`Interactive Spiral Galaxy Observatory <../observatory>`.

Continued-Fraction Arm Families of :math:`2\pi`
-----------------------------------------------

.. list-table:: Exact Convergent Families of :math:`2\pi`
   :widths: 14 10 14 14 14 34
   :header-rows: 1

   * - Convergent :math:`m/k`
     - Turns :math:`k`
     - Arms :math:`m`
     - Prime Arms :math:`\varphi(m)`
     - Ghost Arms
     - Angular Drift :math:`m - 2\pi k`
   * - ``6/1``
     - 1
     - 6
     - 2
     - 4
     - :math:`-0.283185` rad
   * - ``19/3``
     - 3
     - 19
     - 18
     - 1
     - :math:`+0.483559` rad
   * - ``25/4``
     - 4
     - 25
     - 20
     - 5
     - :math:`-0.132741` rad
   * - ``44/7``
     - 7
     - 44
     - **20**
     - **24**
     - :math:`+0.017703` rad
   * - ``333/53``
     - 53
     - 333
     - 216
     - 117
     - :math:`-0.008821` rad
   * - ``710/113``
     - **113**
     - **710**
     - **280**
     - **430**
     - :math:`+0.000060` rad

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import pi_convergent_arm_families, polar_prime_coords, spiral_residue_arms

   families = pi_convergent_arm_families(6)
   assert families[3]["arms"] == 44 and families[3]["prime_arms"] == 20
   assert families[5]["arms"] == 710 and families[5]["turns"] == 113

   res_44 = spiral_residue_arms(44, 1000)
   x, y = polar_prime_coords(113)

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Dirichlet (1837) <dirichlet-1837>`, :cite:`Sanderson (2019) <sanderson-2019>`
- **Interactive Observatory**: :doc:`../observatory` · :doc:`../../crossroads`
- **Concepts**: :term:`Polar Prime Galaxy <polar-prime-galaxy>` · :term:`Dirichlet’s Theorem <polar-prime-galaxy>` · :term:`Stern–Brocot Tree <stern-brocot-tree>`
