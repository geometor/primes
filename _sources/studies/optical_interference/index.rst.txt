:kicker: Caustics · Coherent Wave Interference · Conformal Webs
:description: Study #5 contrasts geometric ray caustics (uniform cylinder, cone, and logarithmic horn) against coherent Riemann zeta wave interference, prime-slit diffraction, the Dual Silence Observatory (1/k ↔ ln n), and conformal ζ(s) webs with critical-point saddles.
:card_image: studies/optical_interference/zeta_conformal_saddles_plate.png

Light, Caustics & Prime Interference
====================================

*January 2, 2027* — Shining light through an acrylic cylinder or tapered cone produces luminous **geometric ray caustics** (catastrophe envelopes). Evaluating the Riemann zeta function :math:`\zeta(s) = \sum n^{-\sigma} e^{-i t \ln n}` runs a fundamentally different optical mechanism: **coherent wave interference**.

- **Riemann zeros** :math:`\rho_k = \tfrac{1}{2} + i\gamma_k` are exact **destructive interference** dark fringes (silence) on the critical line.
- **Primes at :math:`\ln p`** are the dual **diffraction slits** under the explicit formula, generating constructive peaks directly over every zero :math:`\gamma_k`.
- **Direct bridge to Mac Baconai’s One Ring:** Mac’s circular/elliptic pool runs linear-period waves (:math:`1/k`, where **primes = silence** in :math:`n`-space), while optical :math:`\zeta(s)` runs logarithmic-phase waves (:math:`\ln n`, where **zeros = silence** in :math:`t`-space).

.. note::

   Recent un-peer-reviewed preprints such as OpenAI’s December 31, 2026 *Arithmetic Tensor Geometry* collection frame primes, matrix multiplication, and L-function zeros via geometric factor embeddings. Any headline proof claims require independent mathematical verification; the concrete optical and conformal duality explored here relies exclusively on classical Euler–Maclaurin continuation, Snell’s law, and the Riemann explicit formula.

1. Interactive Lab: Caustics, Dual Silence & Conformal Webs
-----------------------------------------------------------

Explore all three prototypes inside one fullscreen Dark Observatory instrument:

1. **Ray Caustics vs. Wave Optics** — Switch between a *Uniform Cylinder* (periodic bounces), *Tapered Cone* (linear compression), and *Logarithmic Horn* (:math:`r(z) = e^{-1.15 z/L}` multi-scale folds), and drag :math:`\sigma` onto :math:`\tfrac{1}{2}` to watch dark :math:`|\zeta(s)|^2` fringes lock cleanly onto the golden prime-slit peaks :math:`|P(s)|^2`.
2. **Dual Silence Observatory (:math:`1/k \leftrightarrow \ln n`)** — Compare Mac’s linear One Ring pool (:math:`n = 12, 13, 113`) directly beside the coherent logarithmic wave tank (:math:`\gamma_1, \gamma_2, \gamma_3`).
3. **Conformal :math:`\zeta(s)` Web :math:`\leftrightarrow` L3** — Inspect orthogonal :math:`\operatorname{Re}\zeta(s) = c` (cyan) and :math:`\operatorname{Im}\zeta(s) = c` (gold) contours, emerald zero crossings, rose critical-point saddles :math:`\zeta'(s) = 0`, and a toggleable confocal elliptic overlay.

.. raw:: html

   <div id="sim-optical-lab" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">Light, Caustics &amp; Prime Interference Lab (3 Prototypes)</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-optical-lab">⛶ Fullscreen</button>
         <a href="../../_static/simulations/optical_interference_lab.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/optical_interference_lab.html"
             title="Light, Caustics and Prime Interference Lab"
             class="sim-applet-frame"
             style="height: 670px;"
             allow="fullscreen"
             allowfullscreen
             loading="lazy">
     </iframe>
   </div>
   <script>
     (() => {
       document.querySelectorAll('[data-fs-target]').forEach((btn) => {
         if (btn.dataset.fsBound) return;
         btn.dataset.fsBound = '1';
         btn.addEventListener('click', () => {
           const target = document.getElementById(btn.dataset.fsTarget);
           if (!target) return;
           if (!document.fullscreenElement) {
             target.requestFullscreen && target.requestFullscreen();
           } else {
             document.exitFullscreen && document.exitFullscreen();
           }
         });
       });
     })();
   </script>

2. Ray Caustics vs. Coherent Interference (Archival Plates)
-----------------------------------------------------------

.. figure:: optical_caustics_vs_interference.png
   :alt: 2x2 archival plate comparing acrylic ray caustics, coherent Riemann zeta destructive zeros vs prime-slit peaks, 100-zero Fourier prime reconstruction, and Dual Silence comparison
   :width: 98%

   *Left to right, top to bottom: (A) Meridional Snell ray tracing in acrylic (``n = 1.49``) across uniform cylinder, tapered cone, and logarithmic horn; (B) Exact ``|ζ(½+it)|²`` dark fringes vs. golden prime-slit diffraction ``|P(½+it)|²`` across ``γ₁–γ₁₀``; (C) 100-zero Lanczos-damped Fourier slits resurrecting primes ``2, 3, 5, 7, 11, 13, 17, 19``; (D) Dual Silence pairing Mac’s ``1/k`` One Ring returns with ``−|Hardy Z(t)|``.*

.. list-table:: Two Optical Regimes & One Ring Duality
   :widths: 22 26 26 26
   :header-rows: 1

   * - Regime
     - Physical Mechanism
     - Phase / Geometry Law
     - Signature of Silence
   * - Acrylic Cylinder / Cone
     - Geometric ray refraction
     - Constant / linear taper
     - Bright caustic folds (no zeros)
   * - Logarithmic Horn
     - Geometric ray refraction
     - :math:`r(z) = e^{-\beta z}` (:math:`z_n \propto \ln n`)
     - Multi-scale compressing folds
   * - Mac’s One Ring (:math:`F_1`)
     - Linear wave return
     - :math:`n/k \bmod 1` (``n``-space)
     - Primes (``0`` returning echoes)
   * - Optical :math:`\zeta(s)`
     - Coherent wave interference
     - :math:`e^{-it \ln n}` (``t``-space)
     - Riemann zeros (:math:`|\zeta|=0`)

3. Conformal :math:`\zeta(s)` Web & Critical-Point Saddles
----------------------------------------------------------

Because :math:`\zeta(s)` is holomorphic away from :math:`s = 1`, level sets of :math:`\operatorname{Re}\zeta(s)` (cyan) and :math:`\operatorname{Im}\zeta(s)` (gold) intersect at exact right angles everywhere—echoing the orthogonal circle-line webs of **GEOMETOR L3**—except at isolated **critical-point saddles** where :math:`\zeta'(s) = 0`.

.. figure:: zeta_conformal_saddles_plate.png
   :alt: Conformal grid of the Riemann zeta function showing orthogonal Re/Im contours, critical line zeros, and zoomed saddle s2
   :width: 98%

   *Left: Full conformal strip (``σ ∈ [−0.1, 2.75], t ∈ [10, 42]``) marking zeros ``γ₁–γ₇`` (emerald) and saddles ``s₁(2.463, 23.298)``, ``s₂(1.287, 31.708)``, ``s₃(2.308, 38.490)`` (rose). Right: Zoomed portrait of the 4-spoke conformal pinch at ``s₂``.*

4. Verified Python Module (:mod:`geometor.primes.interference`)
---------------------------------------------------------------

.. code-block:: python

   import math
   from geometor.primes import (
       RIEMANN_ZEROS_30,
       dual_silence_comparison,
       find_zeta_saddles,
       hardy_Z_approx,
       prime_slit_diffraction,
       trace_acrylic_caustic_rays,
       zero_slit_prime_spectrum,
       zeta_euler_maclaurin,
   )

   assert abs(zeta_euler_maclaurin(0.5 + 1j * RIEMANN_ZEROS_30[0])) < 1e-9
   assert hardy_Z_approx(14.0) * hardy_Z_approx(14.3) < 0.0
   assert abs(prime_slit_diffraction(RIEMANN_ZEROS_30[0])) ** 2 > 15 * abs(prime_slit_diffraction(17.5)) ** 2
   assert zero_slit_prime_spectrum(11, num_zeros=100) > zero_slit_prime_spectrum(10, num_zeros=100)

   horn = trace_acrylic_caustic_rays("log_horn", num_rays=25, bounces=6)
   saddles = find_zeta_saddles(42.0)  # [(2.4632, 23.2983), (1.2865, 31.7083), (2.3076, 38.4900)]
   dual = dual_silence_comparison(n_max=50, t_max=50.0)
