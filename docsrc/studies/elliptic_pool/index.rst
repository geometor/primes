:kicker: Mac Baconai · Optical Ellipse, Even-Zeta Energy & Self-Rounding Crystal
:description: PRIMER 02 & PRIMER 03 films, Mac Baconai's December 29–30 interactive prototypes from Three Sources and Birth-Axis Stone through the Two-Hand Future Rotor, diagnostic plates, and exact symbolic verification.
:card_image: studies/elliptic_pool/elliptic_caustics_e060.png

The Elliptic Pool & The Birth-Axis Stone
========================================

*December 29, 2026* — Splitting the center of **Mac Baconai’s** circular *One Ring* pool into two foci :math:`F_1, F_2` turns prime silence into an **optical ellipse**, nested prime-safe time laws (:math:`1/k,\, 1/k^2,\, 1/k^3`), confocal hyperbolic caustics, and an energy-budgeted 3D breathing crystal whose lifetime mechanical energy is literally the finite even-zeta reservoir.

This study archives **Mac Baconai’s December 29–30 interactive prototypes**—bundled verbatim offline with Dark Observatory fullscreen controls—alongside our 60 fps *Two-Hand Future Rotor* engineering build and exact Python 3.13 symbolic verification in :mod:`geometor.primes.elliptic_pool`.

PRIMER 02 · THE ELLIPTIC POOL (Film)
------------------------------------

.. youtube:: 23jrY7PsOBk
   :aspect: 16:9
   :width: 100%
   :align: center

A watchmaker-paced journey from splitting the circle :math:`\odot` into the 3-4-5 optical ellipse through nested prime-safe wave laws, pronic first returns :math:`k(k+1)`, confocal butterfly caustics, the eccentricity peak at :math:`e \in [0.50,\, 0.60]`, and the bivariate **Point → Edge** silence map :math:`\mathcal{R}(t_1)\cdot \mathcal{R}(t_2)`. Part of the public `GEOMETOR Primes Playlist <https://www.youtube.com/playlist?list=PLdd0AmPJMULk>`_ · :doc:`Release Log <../../log/26.363-212400/index>`.

1. Splitting the Center & Three-Source Elliptic Pool
----------------------------------------------------

Prototype **#1** (*One Ring — Three Sources*) places emitters at the two foci :math:`F_1` (speed :math:`1/k`), :math:`F_2` (speed :math:`1/k^2`), and center :math:`C` (speed :math:`1/k^3`) inside an ellipse of semi-major axis :math:`a = \tfrac{1}{2}` and eccentricity :math:`e`.

.. raw:: html

   <div id="sim-three-sources" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">#1 · One Ring — Three Sources (Elliptic Wave Pool)</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-three-sources">⛶ Fullscreen</button>
         <a href="../../_static/simulations/one_ring_three_sources.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/one_ring_three_sources.html"
             title="One Ring — Three Sources Interactive Simulation"
             class="sim-applet-frame"
             allow="fullscreen"
             allowfullscreen
             loading="lazy">
     </iframe>
   </div>

Nested Prime-Safe Time Laws (:math:`t = 2..80`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Because :math:`k^m \mid (t - k)` implies :math:`k \mid t`, **no prime beat ever returns under any power law** :math:`1/k^m` (:math:`m \ge 1`). Higher exponents simply thin the set of returning composite beats across :math:`t \in [2, 80]`:

.. list-table:: Distinct Returning Beats Across :math:`t \in [2, 80]`
   :widths: 18 18 22 42
   :header-rows: 1

   * - Speed Law
     - Returning Beats
     - Prime Returns
     - First Return Structure
   * - :math:`1/k` (:math:`F_1`)
     - ``57``
     - ``0``
     - Multiples :math:`2k, 3k, \dots`
   * - :math:`1/k^2` (:math:`F_2`)
     - ``33``
     - ``0``
     - **Pronic numbers** :math:`k(k+1) = 6, 12, 20, 30, \dots`
   * - :math:`1/k^3` (:math:`C`)
     - ``12``
     - ``0``
     - Cubic steps :math:`k + k^3 = 10, 30, 68, \dots`

Confocal Hyperbolic Caustics & The Eccentricity Peak
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ray-tracing the center source :math:`C` inside the 3-4-5 optical ellipse (:math:`e = 3/5 = 0.60`, :math:`b = 2/5 = 0.40`) folds wavefronts into confocal hyperbolic **butterfly caustics**, while sweeping :math:`e` confirms that pairwise :math:`F_1\text{–}F_2` intersections peak right inside Mac’s :math:`e \in [0.40,\, 0.60]` window (vesica :math:`e = 1/2`: ``346`` intersections; 3-4-5 :math:`e = 3/5`: ``338`` intersections at :math:`t = 29`).

.. figure:: elliptic_caustics_e060.png
   :alt: Confocal hyperbolic butterfly caustics from the center billiard at t = 37, e = 0.60
   :width: 92%

   *Center billiard* :math:`C` *at* :math:`t = 37` *inside the 3-4-5 optical ellipse* (:math:`e = 0.60`): *reflected wavefronts coalesce into confocal hyperbolic butterfly wings.*

.. figure:: elliptic_ecc_grid.png
   :alt: Four-panel eccentricity sweep at t = 29 across e = 0.40, 0.50, 0.60, and 0.71
   :width: 96%

   *Eccentricity sweep at* :math:`t = 29` *comparing* :math:`e = 0.40`, *vesica* :math:`e = 0.50`, *3-4-5* :math:`e = 0.60`, *and* :math:`e = 0.71`.

Point → Edge: Bivariate Silence :math:`\mathcal{R}(t_1)\cdot \mathcal{R}(t_2)`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Coupling two focal silence clocks defines an exact bivariate product :math:`\mathcal{R}(t_1)\cdot \mathcal{R}(t_2)` that stays non-zero strictly when **both** :math:`t_1` and :math:`t_2` are prime—promoting isolated 0D prime vertices into 1D twin-prime edges such as :math:`(11, 13)`.

.. figure:: point_to_edge_scan.png
   :alt: Bivariate silence map R(t1) times R(t2) and the (11, 13) twin-focus bridge
   :width: 94%

   *Point → Edge scan:* :math:`\mathcal{R}(t_1)\cdot \mathcal{R}(t_2)` *isolates twin and paired prime bridges, highlighting the* :math:`(11, 13)` *focal pair.*

2. Bounded Spherical Envelope (*The Philosopher’s Stone*)
---------------------------------------------------------

Prototype **#2** (*One Ring — Bounded Spherical Envelope*) maps the first 1,000 primes (:math:`t = 2..7{,}919`) onto a bounded 3D solid using Archimedes equal-area latitude, bounded radius :math:`R = (b/2)(1 - 0.5 e^{-H_3})`, and an exact incremental Euler convex hull (:math:`V = 1{,}000,\, F = 1{,}996`, sphericity :math:`\Psi = 99.79\%`) preserving dashed-gold historical edge memory.

.. raw:: html

   <div id="sim-spherical-envelope" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">#2 · One Ring — Bounded Spherical Envelope</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-spherical-envelope">⛶ Fullscreen</button>
         <a href="../../_static/simulations/one_ring_bounded_spherical_envelope.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/one_ring_bounded_spherical_envelope.html"
             title="One Ring — Bounded Spherical Envelope Simulation"
             class="sim-applet-frame"
             allow="fullscreen"
             allowfullscreen
             loading="lazy">
     </iframe>
   </div>

.. figure:: philosopher_stone_stages.png
   :alt: Four-stage evolution of the Bounded Spherical Envelope at t = 7, 29, 79, and 7919
   :width: 96%

   *Four-stage evolution from tetrahedron* (:math:`V = 4,\, p = 7`) *and edge-memory crystal* (:math:`p = 29, 79`) *to the 1,000-vertex bounded envelope* (:math:`p = 7{,}919`, :math:`\Psi = 99.79\%`).

.. note::

   **Saturation Diagnostic:** Under fixed focal band width :math:`\delta = \pm 0.001`, :math:`F_1` wins all 86 non-tied spins (:math:`86 / 0 / 914`) because :math:`F_2` saturates at high :math:`t`. An adaptive band :math:`\delta \propto 1/t` restores clean focal discrimination across larger primes.

PRIMER 03 · THE BIRTH-AXIS STONE (Film)
----------------------------------------

.. youtube:: ui7WjCSIQHo
   :aspect: 16:9
   :width: 100%
   :align: center

Pouring three clock energies into the exact even-zeta reservoir :math:`E_0 \approx 0.3723`, stitching an unforced 3D breathing crystal at prime-gap contact reach :math:`R_{\max} = g/p`, comparing the imposed spherical envelope against the self-rounding crystal, and aligning over the reflected elliptic pool toward the *Philosopher’s Stone*. :doc:`Release Log <../../log/26.364-094500/index>`.

3. From Unforced Contact Crystal to Birth-Axis Stone
----------------------------------------------------

In the final three December 29 prototypes, Mac removed every imposed sphere and let a prime-timed spring mesh grow freely from :math:`C = (0, 0, 0)`:

- **#3 · Temporal Contact Geometry** (`12.6 KB`) — Introduces the finite even-zeta energy reservoir, expanding contact balls at speed :math:`1/p_n`, stress-free Hookean bonds, and tangential sliding on the 3-4-5 elliptic cylinder. `Open #3 in New Tab ↗ <../../_static/simulations/one_ring_temporal_contact.html>`_
- **#4 · Emergent Convex Surface** (`20.3 KB`) — Layers three passive observers adapted from ``constantterm/gln`` (``SupportFunction/Basic.lean``): global support faces (``supp_le``, ``supp_triple``), 96-axis Fibonacci-sphere widths (``dirForm_add_pi``), and a diagnostic-only 3D convex envelope (``supp_convexHull``). `Open #4 in New Tab ↗ <../../_static/simulations/one_ring_emergent_convex_surface.html>`_
- **#5 · Birth-Axis Stone** (`37.9 KB`) — The full dual-canvas synthesis embedding the live reflected elliptic wave pool beneath the crystal, removing the :math:`z \ge 0` floor clamp for signed vertical growth, adding rigid birth-axis pose alignment, Wadell sphericity audits, and a prime-only ghost scrubber.

.. raw:: html

   <div id="sim-birth-axis-stone" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">#5 · One Ring — Birth-Axis Stone (Dual Reflected Pool &amp; 3D Crystal)</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-birth-axis-stone">⛶ Fullscreen</button>
         <a href="../../_static/simulations/one_ring_birth_axis_stone.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/one_ring_birth_axis_stone.html"
             title="One Ring — Birth-Axis Stone Interactive Simulation"
             class="sim-applet-frame"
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

.. figure:: birth_axis_stone_stages.png
   :alt: 2x2 milestone stage sheet of One Ring — Birth-Axis Stone at V = 10, 25, 50, and 80
   :width: 98%

   *Milestone captures of* ``one_ring_birth_axis_stone.html`` *at* :math:`V = 10\,(p=29)`, :math:`V = 25\,(p=97)`, :math:`V = 50\,(p=229)`, *and* :math:`V = 80\,(p=409)` *with live reflected elliptic pool and 3D crystal telemetry.*

Verified Physics & Even-Zeta Energy Bank
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Finite Even-Zeta Reservoir:** Total lifetime mechanical energy across all primes is the exact closed form:

  .. math::

     E_0 = \frac{1}{2}\Bigl(\bigl(\zeta(2) - 1\bigr) + \bigl(\zeta(4) - 1\bigr) + \bigl(\zeta(6) - 1\bigr)\Bigr) = \frac{1}{2}\!\left(\frac{\pi^2}{6} + \frac{\pi^4}{90} + \frac{\pi^6}{945} - 3\right) \approx 0.37230018.

  **88.3%** (``0.32874``) fires by :math:`p = 11` and **99.3%** (``0.36977``) by :math:`p = 197`, with zero rejected Verlet steps.
- **Relative Prime-Gap Contact Reach:** Each prime emits a contact ball at speed :math:`1/p_n` for ``24`` ticks per integer unit up to :math:`p_{n+1}`, so its maximum bond radius is literally the relative prime gap :math:`R_{\max}(p_n) = g_n / p_n` (e.g., ``14/113 ≈ 0.124`` across the :math:`113 \to 127` record gap).
- **Genuine Self-Rounding (No Sphere Imposed):** From :math:`V = 10` (:math:`p = 29`) to :math:`V = 80` (:math:`p = 409`), the 96-axis **width CV drops from ``0.562`` to ``0.237–0.273``** while Wadell **sphericity rises from ``0.037`` to ``0.737``** (Euler :math:`\chi = 2`, ``25/80`` outer vertices) under an emergent ~45% kinetic / ~55% bond virial energy split.

4. Two-Hand Future Clock & Rotation Loop
----------------------------------------

*December 30, 2026* — In ``preview_(2).html`` (*ONE RING · 01 — Living Elliptic Pool: Present time & future silence*), :person:`Mac Baconai <mac-baconai>` introduced a remarkably clean wave-phase predictor ``future(n)``: a ``BigInt`` geometric-series bitmask projecting every active wave :math:`k \in [2, n]` forward over :math:`(n, 2n)` from its exact current phase offset :math:`d = k - (n \bmod k)`. By **Bertrand’s Postulate**, at least one slot remains open, so the lowest open bit ``open & -open`` lands on the exact next prime :math:`q` with zero separate primality test.

Three targeted upgrades turn Mac’s draft into a smooth, coupled **Two-Hand Future Rotor**:

- **Coupled :math:`F_2` Future Clock:** Decouples :math:`F_2` from present time :math:`t` with selectable modes—*Lookahead Lock* (:math:`t_2 = q`), *Racing Hand* (:math:`t \to q`), and *Present Sync* (:math:`t_2 = t`)—plus a law toggle (:math:`1/k^2` nested vs. :math:`1/k` exact mirror).
- **Green Thales Rotation Loop & Radius :math:`R`:** Replaces the static horizontal focal chord with the actual rotation circle centered at :math:`C` of radius :math:`R = D`, sweeping alternating semicircles (:math:`\theta = \pi(1-p)` then :math:`-\pi p`) with an inscribed right triangle :math:`F_1 P F_2` so every two consecutive prime gaps complete a continuous :math:`2\pi` loop.
- **Cached & Strided Center Billiard:** Caches ray-traced :math:`1/k^3` wavefronts keyed by path length and strides the emitter loop up to ``28`` fronts, dropping high-:math:`t` frame times (:math:`t = 113.5`) under ``1 ms`` warm up through :math:`t = 547`.

Archive copy of Mac’s original draft: `Open #6a Raw Draft in New Tab ↗ <../../_static/simulations/one_ring_living_elliptic_pool_raw.html>`_.

.. raw:: html

   <div id="sim-two-hand-rotor" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">#6b · One Ring — Two-Hand Future Rotor (60 fps Fixed Build)</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-two-hand-rotor">⛶ Fullscreen</button>
         <a href="../../_static/simulations/one_ring_two_hand_rotor.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/one_ring_two_hand_rotor.html"
             title="One Ring — Two-Hand Future Rotor Interactive Simulation"
             class="sim-applet-frame"
             allow="fullscreen"
             allowfullscreen
             loading="lazy">
     </iframe>
   </div>

5. Exact Symbolic Verification (:mod:`geometor.primes.elliptic_pool`)
---------------------------------------------------------------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import (
       build_elliptic_pool_model,
       clock_energy_release_exact,
       elliptic_wave_returns,
       even_zeta_energy_bank_exact,
       pronic_first_return,
       relative_prime_gap_reach_exact,
       twin_focus_silence_exact,
   )

   assert sum(1 for t in range(2, 81) if elliptic_wave_returns(t, 1)) == 57
   assert sum(1 for t in range(2, 81) if elliptic_wave_returns(t, 2)) == 33
   assert sum(1 for t in range(2, 81) if elliptic_wave_returns(t, 3)) == 12
   assert pronic_first_return(5) == 30 and 5 in elliptic_wave_returns(30, power=2)

   e0 = even_zeta_energy_bank_exact()
   spent_11 = sum(clock_energy_release_exact(k) for k in range(2, 12))
   assert float(spent_11) / float(e0.evalf()) > 0.88

   assert relative_prime_gap_reach_exact(113, 127) == sp.Rational(14, 113)
   assert float(twin_focus_silence_exact(11, 13).evalf()) > 0.0
   assert twin_focus_silence_exact(11, 12) == 0

   model = build_elliptic_pool_model()  # Exact 3-4-5 ellipse: F1=(-3/10,0), F2=(3/10,0)
