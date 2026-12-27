:type: construction
:order: 5
:canonical_id: P.23
:canonical_name: gue_spectral_repulsion
:title: Montgomery–Odlyzko GUE & Butterfly Repulsion
:subtitle: Zeta-Zero Level Repulsion & Hofstadter Quantum Band Spacings
:family: 05-complex-lattices-and-spectral
:featured_image: catalog/05-complex-lattices-and-spectral/05-gue-spectral-repulsion/gue_butterfly_plate.png
:featured_image_alt: Riemann zeta-zero spacing histogram against GUE Wigner surmise and Hofstadter band-center spacings at q = 37
:kicker: P.23 · Family 05 · Montgomery (1973) & Odlyzko (1987)
:description: Unfolded spacing statistics of the first 100 Riemann zeta zeros matching the GUE Wigner surmise P(0) = 0, contrasted with Hofstadter's butterfly spectrum.

P.23 · Montgomery–Odlyzko GUE & Butterfly Repulsion
===================================================

.. image:: gue_butterfly_plate.png
   :alt: Unfolded spacing histogram for the first 100 Riemann zeta zeros matching the GUE Wigner surmise, Montgomery R2 inset, and Hofstadter q=37 band spacings
   :align: center
   :width: 100%

Spectral Repulsion of Zeta Zeros
--------------------------------

Rescaling raw gaps between the first **100** nontrivial zeros :math:`\rho_k = \tfrac{1}{2} + i\gamma_k` of :math:`\zeta(s)` by the Riemann–von Mangoldt local density :math:`\ln\!\bigl((\gamma_k + \gamma_{k+1}) / 4\pi\bigr) / (2\pi)` reveals a dramatic departure from uncorrelated Poisson gaps :math:`e^{-s}`. The zeros *repel each other* near :math:`s = 0` and closely trace the **Gaussian Unitary Ensemble (GUE)** Wigner surmise:

.. math::

   P_{\mathrm{GUE}}(s) = \frac{32}{\pi^2} s^2 e^{-4s^2/\pi}, \qquad R_2(u) = 1 - \left(\frac{\sin \pi u}{\pi u}\right)^2.

Quantum Comparison with Hofstadter’s Butterfly
----------------------------------------------

At prime flux denominator :math:`q = 37` (:math:`\alpha = 1/37, 5/37`), the unfolded band-center spacings of **P.14** (Hofstadter’s Butterfly) show pronounced edge-band clustering at low :math:`s` (Landau-like levels near :math:`E = \pm 4`) contrasting visibly with the uniform bulk repulsion of Riemann’s zeros.

Implemented in :mod:`geometor.primes.spectral` (``RIEMANN_ZEROS_100``, ``unfolded_zeta_spacings``, ``gue_wigner_surmise``, ``poisson_spacing_density``, ``montgomery_pair_correlation``, ``hofstadter_level_spacings``).

Cross-Links
-----------

- :doc:`../02-riemann-explicit-formula/index` (**P.12**) — Direct-to-spectral Chebyshev synthesis.
- :doc:`../03-hofstadter-butterfly/index` (**P.14**) — Harper–Bloch fractal spectrum over Ford circles.
- :doc:`../../crossroads` — Live **Apollonian / GUE** Rosetta lens & **Bridge 13**.
