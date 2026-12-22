:type: construction
:order: 2
:canonical_id: P.12
:canonical_name: riemann_explicit_formula
:excerpt: Riemann's 1859 explicit formula reconstructs the prime-power staircase ψ(x) as a main linear term x minus harmonics oscillating at the nontrivial zeta zeros ρ_k = ½ + iγ_k.
:categories: 05-complex-lattices-and-spectral
:tags: riemann, zeta-zeros, spectral-dual

.. _riemann_explicit_formula:
.. _P.12:

P.12 · Riemann Explicit Formula (Spectral Dual)
===============================================

**Canonical**: ``riemann_explicit_formula`` | **Originator**: :person:`Bernhard Riemann <bernhard-riemann>` | **Date**: 1859 | **Domain**: :math:`\psi(x)` vs. :math:`\zeta(\rho)` | **Module**: :mod:`geometor.primes.spectral`

.. enunciation::

   For non-integer :math:`x > 1`, the Chebyshev prime-power step function :math:`\psi(x) = \sum_{p^k \le x} \ln p` equals the smooth main term :math:`x` modulated by a spectral superposition over the nontrivial zeros :math:`\rho_k = \frac{1}{2} + i\gamma_k` of :math:`\zeta(s)`:

   .. math::

      \psi(x) = x - \sum_{k=1}^{\infty} \frac{2\sqrt{x}\,\cos\!\bigl(\gamma_k \ln x - \arctan(2\gamma_k)\bigr)}{\sqrt{\tfrac{1}{4} + \gamma_k^2}} - \ln(2\pi) - \tfrac{1}{2}\ln\!\bigl(1 - x^{-2}\bigr).

.. image:: riemann_spectral_dual.png
   :alt: P.12 — Chebyshev psi(x) vs. 30-zero spectral sum and first 10 zeta harmonics
   :width: 100%

Spectral Certificate
--------------------

.. list-table:: Truncated Harmonic Reconstruction
   :widths: 32 68
   :header-rows: 1

   * - Invariant
     - Verified Value
   * - Included Zeros
     - First :math:`K = 30` zeros (:math:`\gamma_1 \approx 14.1347` through :math:`\gamma_{30} \approx 101.3179`)
   * - Precision vs. ``mpmath``
     - Max absolute discrepancy :math:`< 1.5 \times 10^{-14}` across all 30 ordinates
   * - Exact Jump Test (:math:`x = 13`)
     - :math:`\psi(13) = 3\ln 2 + 2\ln 3 + \ln 5 + \ln 7 + \ln 11 + \ln 13`
   * - Wave Interpretation
     - Companion frequency-domain dual to the real-space One Ring wave pool (**P.1**–**P.2**)

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import RIEMANN_ZEROS_30, chebyshev_psi_exact, chebyshev_psi_spectral

   exact = chebyshev_psi_exact(13)
   approx = chebyshev_psi_spectral(13.5, num_zeros=len(RIEMANN_ZEROS_30))

Attribution & Cross-References
------------------------------

- **Primary Source**: :cite:`Ueber die Anzahl der Primzahlen (Riemann, 1859) <riemann-1859>`
- **Concepts**: :term:`Riemann’s Explicit Formula <riemann-explicit-formula>` · :term:`Prime Number <prime-number>`
