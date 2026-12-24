:kicker: Mac Baconai · 3D Convex Hull, River-Stone Poetry & Live Simulator
:description: Mac Baconai's 29-page ATG Andrica / The jagged surface notebook, self-contained 3D interactive simulator, river-stone poetic intuition, and exact Python verification.
:card_image: studies/jagged_surface/mac_river_stone_sketch.jpg

ATG Andrica & The Jagged Surface: The Stone in the River
========================================================

*December 22, 2026* — Following *One Ring to Rule Them All*, **Mac Baconai** extended the circular wave pool into a closed three-dimensional convex solid—the :term:`ATG solid <atg-solid>` :math:`K_n`—accompanied by a 29-page geometric research notebook (*ATG Andrica / The jagged surface*), a self-contained interactive 3D simulator, and a disarmingly poetic physical metaphor: **a pebble sitting in a river with its uppermost surface at the waterline**.

:download:`Download the 29-Page Research Notebook PDF (1.4 MB) <ATG_Andrica___The_jagged_surface.pdf>` · :download:`Download the 9-Page HPIM-ATG-3D Treatise PDF (290 KB) <HPIM-ATG-3D.pdf>`

1. The Pebble in the River — Mac Baconai’s Poetic Intuition
-----------------------------------------------------------

When asked what he wanted to achieve with the 3D solid, Mac sent this annotated screenshot at :math:`n = 6{,}251`—three new composite contacts (:math:`7 \times 893`, :math:`19 \times 329`, :math:`47 \times 133`) rippling beneath blue hand-drawn river currents sweeping across the flat waterline top:

.. figure:: mac_river_stone_sketch.jpg
   :alt: Mac Baconai's annotated ATG Andrica solid at n = 6,251 with blue river-current arrows over the waterline surface
   :width: 96%

   *Mac Baconai’s hand-annotated frame at* :math:`n = 6{,}251` *(3 new contacts, 4,930 total traces, volume* :math:`178{,}692{,}736` *): blue current lines flowing across the uppermost waterline plane.*

.. pull-quote::

   “I think this geometry is like a stone sitting in a river, with its uppermost surface at the waterline. The flowing water gradually wears it down. From one prime to the next, its surface becomes increasingly smooth.”

   — :person:`Mac Baconai <mac-baconai>`, *3:52 PM*

Pressed to set a goal—*“how smooth can you make the stone, grasshopper?”*—Mac answered with a prose poem that frames the entire investigation:

.. container:: admonition note

   .. rubric:: The Three-Surfaced Stone

   | *We have a pebble with three surfaces.*
   | *A single stone that contains the geometric information of all numbers.*
   |
   | *Two of its surfaces are smooth. The third lies at the waterline.*
   |
   | *As the water flows, time passes. The stone gradually erodes.*
   | *But paradoxically, the very process of erosion makes the stone grow.*
   | *Meanwhile, the surface exposed to the flowing water is continuously being worn down.*
   |
   | *Prime numbers are the moments when the stone’s surface becomes smooth.*
   |
   | *It’s almost as if time flows backward as the erosion continues.*
   | *Perhaps prime numbers are the collapses of a primordial geometry.*

   — :person:`Mac Baconai <mac-baconai>`, *December 22, 2026*

.. container:: admonition tip

   .. rubric:: Studio Exchange

   * **phi ARCHITECT**: *“this is a story to be told, Mac — you are a story teller in pictures”*

What makes Mac’s intuition so compelling mathematically is the exact tension it names: *erosion makes the stone grow*. Every composite beat adds a new vertex strictly above the old hull (:math:`K_n` expands, volume rises, the centroid climbs monotonically), while prime beats are the **silent pauses** where no new contact breaks the flat surface—and when we zoom out from :math:`p = 113` to :math:`n = 6{,}251` or :math:`n = 1{,}000{,}000`, the waterline chamfer converges ever closer to the limiting chord :math:`X + Y = 1`.

2. Interactive 3D Solid & Jagged-Surface Simulator
--------------------------------------------------

Explore Mac’s full standalone interactive simulation below—featuring the 3D rotatable convex hull (**Roof**, **B-Fan**, and **Opposite Shell**), the **Odd levels** waterline mode, million-scale top view, volume ledger, and the independent **Jagged surface · Negative gap and tilted ruler** panel (`113 → 127`).

.. raw:: html

   <div id="sim-atg-solid" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">ATG Andrica 3D Solid &amp; Jagged-Surface Simulator</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-atg-solid">⛶ Fullscreen</button>
         <a href="../../_static/simulations/atg_andrica_simulation.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/atg_andrica_simulation.html"
             title="ATG Andrica Interactive 3D Simulation"
             class="sim-applet-frame"
             allow="fullscreen"
             allowfullscreen
             loading="lazy">
     </iframe>
   </div>

Interactive Continuous Water Surface (*ATG / Stone & Water*)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Mac’s companion simulation (**December 24, 2026**) places the submerged 3D stone beneath an adaptive horizontal water sheet rising with the highest vertex, complete with streamlines, flow tracers, opacity slider, and top-view orbit—bundled offline inside this archive.

.. raw:: html

   <div id="sim-atg-water" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">ATG / Stone &amp; Water — Continuous Water Surface</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-atg-water">⛶ Fullscreen</button>
         <a href="../../_static/simulations/atg_continuous_water_surface.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/atg_continuous_water_surface.html"
             title="ATG Continuous Water Surface Simulation"
             class="sim-applet-frame sim-applet-frame--compact"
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
       document.addEventListener('fullscreenchange', () => {
         document.querySelectorAll('[data-fs-target]').forEach((btn) => {
           const active = document.fullscreenElement && document.fullscreenElement.id === btn.dataset.fsTarget;
           btn.textContent = active ? '⤫ Exit Fullscreen' : '⛶ Fullscreen';
         });
       });
     })();
   </script>

:download:`Download the 29-Page Research Notebook PDF (1.4 MB) <ATG_Andrica___The_jagged_surface.pdf>` · :download:`Download the 9-Page HPIM-ATG-3D Treatise PDF (290 KB) <HPIM-ATG-3D.pdf>`

Three-Step Experiment Guide (Notebook p. 27)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Read the solid**: In *Two primes*, select ``113``. Drag the solid to compare the **Roof** (red), **B-Fan** (orange), and **Opposite Shell** (green) in plan and back views. Step the slider through ``120``, ``121``, ``126``, and ``127``—confirm that ``126`` and ``127`` share identical centroids and volumes (:math:`6V = 44{,}917`).
2. **Separate the volumes**: In *Seam*, isolate wedge ``7 → 8`` (zero loss at ``112``). In *Volumes*, compare the real body :math:`V(113) \approx 5{,}245.33` against the completed ceiling :math:`T(113) \approx 5{,}447.33` and the diameter budget :math:`B(113) \approx 3{,}421.77`.
3. **Advance the teeth**: Open the upper **Jagged surface** panel. Inspect the double return at ``115``, step to ``125`` and watch the tilted ruler jump straight to ``129`` (revealing prime ``127`` one step ahead), build ``47`` to inspect the folded shadow :math:`7 \times 5`, and switch to *Top view* for the million-scale chamfer.

3. Digest of the 29-Page Geometric Research Notebook
----------------------------------------------------

Mac’s notebook (:cite:`ATG Andrica / The jagged surface <baconai-2026-jagged-surface>`) systematically builds, measures, and stress-tests the geometry—and is scrupulously honest about what is proved versus what remains open.

The Three-Region Solid :math:`K_n` (pp. 04–08)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each composite integer :math:`km \le n` with :math:`2 \le k \le m` enters as a 3D lattice point :math:`(k, m, km)`. Column :math:`k` begins at its parabolic birth :math:`P_k = (k, k, k^2)` and rises linearly to its last return :math:`Q_k(n) = (k, \lfloor n/k \rfloor, k\lfloor n/k \rfloor)`. Their convex hull is:

.. math::

   K_n = \operatorname{conv}\bigl\{(k, m, km) : k, m \in \mathbb{Z},\; 2 \le k \le m,\; km \le n\bigr\}.

Its boundary decomposes geometrically into three regions:

* **Roof** (red): triangles whose three vertices lie at the highest attained height :math:`z`. At :math:`N = 1{,}000{,}000` there are 24 distinct short sides in contact and real roof area :math:`243{,}652{,}125`.
* **B-Fan** (orange): non-red triangles joining :math:`B_n = (2, \lfloor n/2 \rfloor, 2\lfloor n/2 \rfloor)` to two consecutive births on :math:`k = m`.
* **Opposite Shell** (green): remaining shell, returns, and chamfer converging to :math:`X + Y = 1` in scaled plan coordinates :math:`(X, Y) = (k/\sqrt{N},\, 2m/N)`.

For :math:`n \ge 13`, **primality**, **unchanged hull** (:math:`K_n = K_{n-1}`), and **zero volume gain** (:math:`\Delta V = 0`) are strictly equivalent. Crucially, **zero roof area does not imply silence**: at squares like :math:`121 = 11^2` and :math:`529 = 23^2`, the newly born point collapses the top roof to a single point (:math:`A_1 = 0`) while volume still grows (:math:`\Delta V = +185.33` at :math:`121`).

Completed Volume, One-Sixth Bound & Centroid Rise (pp. 09–16)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Extending each real tip continuously to the ceiling :math:`Q_k^* = (k, x/k, x)` for frozen columns :math:`3 \le k \le h = \lfloor\sqrt{n}\rfloor` gives the exact closed-form volume polynomial:

.. math::

   12\,T_h(x) = (x - 4)(x\alpha - C), \qquad
   w_k = 2(k - 2)\;\;(3 \le k < h),\quad w_h = h - 2,

with :math:`\alpha = \sum w_k/k` and :math:`C = (2h^3 - 6h^2 + h + 6)/3`. The notebook **proves** two clean structural theorems:

* **One-sixth deficit bound** (pp. 12–13): For all :math:`n \ge 9`, the gap between the real solid and its ceiling completion never exceeds one-sixth of the one-unit root-diameter budget :math:`B(n) = T_h(n + 2\sqrt{n} + 1) - T_h(n)`:

  .. math::

     0 \le T(n) - V(n) < \frac{B(n)}{6}.

* **Monotonic centroid rise** (pp. 15–16): For :math:`n \ge 13` and every growth step :math:`\Delta V > 0`, the centroid :math:`E_z` of the newly added shell lies strictly at least :math:`1.5` units above the old centroid :math:`G_z(n - 1)`, with equality only at :math:`n = 15`.

Integer Ruler, Shears, Jagged Profile & Tilted Ruler (pp. 17–24)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For any odd prime :math:`p \ge 13`, setting :math:`h = \lfloor\sqrt{p}\rfloor` and :math:`H = \lfloor p/h \rfloor` turns Andrica’s inequality into an **exact integer step bound**:

.. math::

   \sqrt{q} - \sqrt{p} < 1 \iff j = \frac{q - p}{2} \le H.

On the odd-time :term:`jagged surface <jagged-surface>`, each odd tooth :math:`k \le h + 1` records its last odd return :math:`z_k(t) = k\bigl(2\lfloor(t/k - 1)/2\rfloor + 1\bigr)` and next odd return :math:`u_k(t) = z_k(t) + 2k`. Bringing the :term:`tilted ruler <tilted-ruler>` :math:`z = T - 2k` up from below yields the next occupied odd time :math:`T(t) = \min_k u_k(t)` (so :math:`T(t) > t + 2 \iff t + 2` is prime), while the recovery scale obeys :math:`2h - 6\sqrt{2h} \le D(p) \le 2h`.

Critically, **roughness does not accumulate**: :math:`R(t) = \sum |z_{k+2}(t) - z_k(t)|` surges to ``42`` at ``117`` and drops right back to ``12`` at ``121`` (:math:`11^2`), refuting any naive monotonic wear-cost argument.

Honest Proof Limits (pp. 01, 18, 25–27)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The notebook explicitly flags every barrier between geometry and a full proof of Andrica’s conjecture:

* **Not a proof**: Volume-preserving shears :math:`F_s(k, m, z) = (k, m + s, z + sk)` fit a second copy inside the deadline at :math:`p = 23` (:math:`\tau_2 = 28 < q = 29`), proving containment does not force an early pause.
* **No fixed jump limit**: Consecutive odd contacts satisfy :math:`\varepsilon = kv - un = \pm 1`, :math:`v > u`, and new jump classes emerge continually with scale.
* **Zero density ≠ no exceptions**: The density of failures of :math:`D(p)` recovery vanishes as :math:`O(\log X / \sqrt{X})`, but infinitely many sparse exceptions remain formally possible.

4. Machine-Verified Python Ledger (``geometor.primes.jagged_surface``)
----------------------------------------------------------------------

Every formula in Mac’s notebook is implemented and unit-tested inside :mod:`geometor.primes.jagged_surface` (and cataloged as :doc:`P.13 <../../catalog/04-square-root-gap-bounds/03-atg-jagged-surface/index>`):

.. code-block:: python

   from geometor.primes import (
       atg_completed_volume_exact,
       atg_diameter_budget,
       atg_integer_ruler,
       build_atg_kz_model,
       jagged_depth,
       jagged_roughness,
       tilted_ruler_next,
   )

   print(float(atg_completed_volume_exact(113)))  # 5447.332672
   print(round(atg_diameter_budget(113), 4))      # 3421.7697
   print(atg_integer_ruler(113))                  # (10, 11, (10, 11, 110))
   print(jagged_depth(113))                       # 14
   print(tilted_ruler_next(125))                  # 129 (reveals prime 127)
   print([jagged_roughness(t) for t in range(113, 129, 2)])
   # [12, 20, 42, 26, 12, 18, 14, 14]
   kz_model = build_atg_kz_model(113)             # exact symbolic Model, zero floats
