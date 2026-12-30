:kicker: Rational Trigonometry · 100k-Prime Census & Spectral Auras
:description: Study #4 explores consecutive prime-gap simplices — proving (6,8,10) is the unique equable prime-gap triangle (and discovering a quadruple 3-4-5 crystal at p=316,753), 2D cyclic quads, 3D Cayley–Menger tetrahedra with exact integer volumes, and a live Painted Triad Ribbon & 3D Tetrahedron Studio.
:card_image: studies/gap_triangles/gap_triangles_gallery.png

Prime-Gap Triangles & Combined Auras: The Equable 3-4-5 Theorem
===============================================================

*December 30, 2026* — Following :doc:`../elliptic_pool/index`, **Mac Baconai** turned the **Point → Edge** lens into a remarkable geometric question: *treat every prime gap as an edge with its own interior aura, then take 4 consecutive primes and 3 edges as a triangle and circle.* **phi ARCHITECT** answered: *“we paint with it.”* And Mac added one playful hunch: *“try some Pisagor 3-4-5 triangles made of gaps/edges.”*

Running a census across the **first 100,000 odd primes** (``100,017`` consecutive 4-prime windows up to :math:`p = 1{,}299{,}989`) struck absolute gold: Mac’s scaled 3-4-5 triangle ``(6, 8, 10)`` is not rare—it is the **#2 most common closed prime-gap triangle overall** (``1,206`` hits), and it is the **only equable consecutive prime-gap triangle in all of mathematics** (:math:`\Delta = 24 = P`).

PRIMER 04 · PRIME-GAP TRIANGLES & 3D SIMPLICES (Film)
-----------------------------------------------------

.. youtube:: lJ0BmPSnBUM
   :aspect: 16:9
   :width: 100%
   :align: center

A watchmaker-paced ``2560×1440`` journey from ``(7, 11, 13, 17)`` and the unique equable ``(6, 8, 10)`` 3-4-5 through painted ``1760/k`` spectral divisor auras, the quadruple 3-4-5 crystal (``p = 316,753``), the 16-triangle marathon ribbon (``p = 1,024,721``), exact integer-volume 3D Cayley–Menger tetrahedra (``2.22×`` closure surplus), and the primorial obstruction ladder. Part of the public `GEOMETOR Primes Playlist <https://www.youtube.com/playlist?list=PLdd0AmPJMULk>`_ · :doc:`Release Log <../../log/26.364-133000/index>`.

1. Interactive Prime-Gap Triangle & Spectral Aura Explorer
----------------------------------------------------------

Pick any preset milestone below—or type any odd prime :math:`p_0 \ge 3`—to inspect its three consecutive gap edges ``(a, b, c)``, circumcircle :math:`(O, R)`, incircle :math:`(I, r)`, exact integer :math:`\Delta^2`, Wildberger spreads, and **painted** ``1760/k`` composite aura arcs around the circumcircle. Toggle **Play Aura Chord** to hear the combined subharmonic bell chord sounding inside the triangle’s three gap edges.

.. raw:: html

   <div id="gap-tri-app" class="or-app">
     <style>
       #gap-tri-app {
         --gt-bg: #0e1217;
         --gt-panel: #141a22;
         --gt-ink: #ece7dc;
         --gt-muted: #9aa8bc;
         --gt-border: #2c3646;
         --gt-teal: #38bdf8;
         --gt-gold: #f0be59;
         --gt-emerald: #4ade80;
         --gt-violet: #c084fc;
         --gt-rose: #fb7185;
         background: var(--gt-panel);
         border: 1px solid var(--gt-border);
         border-radius: 10px;
         padding: 12px;
         color: var(--gt-ink);
         font-family: system-ui, -apple-system, sans-serif;
         font-size: 13px;
       }
       #gap-tri-app:fullscreen, #gap-tri-app:-webkit-full-screen {
         width: 100vw; height: 100vh; max-width: none !important;
         margin: 0 !important; border-radius: 0; overflow: auto; padding: 18px 26px;
       }
       #gap-tri-app .gt-row {
         display: flex; flex-wrap: wrap; align-items: center; gap: 6px 8px;
         padding-bottom: 8px; margin-bottom: 8px; border-bottom: 1px solid var(--gt-border);
       }
       #gap-tri-app button, #gap-tri-app input[type="number"] {
         background: var(--gt-bg); color: var(--gt-ink); border: 1px solid var(--gt-border);
         border-radius: 6px; padding: 4px 9px; font-size: 12px; cursor: pointer; font-family: inherit;
       }
       #gap-tri-app button:hover { border-color: var(--gt-gold); }
       #gap-tri-app button.active { border-color: var(--gt-gold); background: rgba(240,190,89,0.18); font-weight: 600; }
       #gap-tri-app input[type="number"] { width: 92px; cursor: text; font-family: ui-monospace, monospace; }
       #gap-tri-app canvas {
         width: 100%; height: 420px; display: block; border-radius: 6px; background: var(--gt-bg);
       }
       #gap-tri-app .gt-grid {
         display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
         gap: 8px; margin-top: 10px;
       }
       #gap-tri-app .gt-stat {
         background: var(--gt-bg); border: 1px solid var(--gt-border); border-radius: 6px; padding: 7px 10px;
       }
       #gap-tri-app .gt-lbl { font-size: 10.5px; color: var(--gt-muted); text-transform: uppercase; letter-spacing: 0.08em; }
       #gap-tri-app .gt-val { font-family: ui-monospace, monospace; font-size: 13.5px; color: var(--gt-gold); margin-top: 2px; font-weight: 600; }
     </style>

     <div class="gt-row">
       <span style="color:var(--gt-muted);font-size:11.5px;">Milestones:</span>
       <button data-gt-p="7" type="button">7 (4-2-4)</button>
       <button data-gt-p="107" type="button">107 (Broken)</button>
       <button data-gt-p="251" type="button">251 (6-6-6)</button>
       <button data-gt-p="677" type="button" class="active">677 (3-4-5!)</button>
       <button data-gt-p="709" type="button">709 (10-8-6)</button>
       <button data-gt-p="69557" type="button">69,557 (Δ=432)</button>
       <button id="gt-fs" type="button" style="margin-left:auto;">⛶ Fullscreen</button>
     </div>

     <div class="gt-row">
       <button id="gt-prev" type="button">← Prev Closed</button>
       <button id="gt-next" type="button">Next Closed →</button>
       <button id="gt-pyth" type="button">Next Pythagorean →</button>
       <button id="gt-audio" type="button">🔊 Play Aura Chord</button>
       <label style="display:flex;align-items:center;gap:5px;color:var(--gt-muted);font-size:12px;margin-left:auto;">
         p₀:
         <input id="gt-input" type="number" min="3" step="2" value="677" />
       </label>
       <button id="gt-go" type="button">Go</button>
     </div>

     <canvas id="gt-canvas"></canvas>

     <div class="gt-grid" id="gt-stats"></div>

     <script>
       (() => {
         const root = document.getElementById("gap-tri-app");
         const cv = document.getElementById("gt-canvas");
         const ctx = cv.getContext("2d");
         const statsEl = document.getElementById("gt-stats");
         const inputEl = document.getElementById("gt-input");
         let currentP = 677;
         let audioCtx = null;

         const isPrime = (n) => {
           if (n < 2) return false;
           if (n % 2 === 0) return n === 2;
           if (n % 3 === 0) return n === 3;
           for (let i = 5; i * i <= n; i += 6) {
             if (n % i === 0 || n % (i + 2) === 0) return false;
           }
           return true;
         };
         const nextPrime = (n) => { let x = Math.max(3, Math.floor(n) + 1); while (!isPrime(x)) x++; return x; };
         const prevPrime = (n) => { let x = Math.floor(n) - 1; while (x > 3 && !isPrime(x)) x--; return Math.max(3, x); };
         const windowFrom = (p0) => {
           if (!isPrime(p0) || p0 < 3) p0 = nextPrime(Math.max(2, p0));
           const p1 = nextPrime(p0), p2 = nextPrime(p1), p3 = nextPrime(p2);
           return [p0, p1, p2, p3];
         };
         const properDivs = (m) => {
           const out = [];
           for (let d = 2; d * d <= m; d++) {
             if (m % d === 0) { out.push(d); if (d !== m / d) out.push(m / d); }
           }
           return out;
         };
         const foldFreq = (k) => {
           let f = 1760 / Math.max(1, k);
           while (f < 110) f *= 2;
           while (f > 880) f /= 2;
           return f;
         };
         const auraInfo = (ps) => {
           const edges = [[ps[0], ps[1]], [ps[1], ps[2]], [ps[2], ps[3]]];
           const emitters = new Set();
           const edgeHits = [];
           const allHits = [];
           for (const [lo, hi] of edges) {
             let h = 0;
             for (let m = lo + 1; m < hi; m++) {
               const ds = properDivs(m);
               h += ds.length;
               for (const d of ds) { emitters.add(d); allHits.push(d); }
             }
             edgeHits.push(h);
           }
           return { edgeHits, total: edgeHits[0] + edgeHits[1] + edgeHits[2], emitters: [...emitters].sort((a, b) => a - b), allHits };
         };
         const playChord = (emitters) => {
           if (!emitters.length) return;
           const AC = window.AudioContext || window.webkitAudioContext;
           if (!AC) return;
           if (!audioCtx) audioCtx = new AC();
           if (audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
           const now = audioCtx.currentTime;
           const list = emitters.slice(0, 10);
           const gainScale = 0.16 / Math.sqrt(list.length);
           list.forEach((k, idx) => {
             const osc = audioCtx.createOscillator();
             const g = audioCtx.createGain();
             osc.type = idx % 2 === 0 ? "sine" : "triangle";
             osc.frequency.value = foldFreq(k);
             g.gain.setValueAtTime(0.0001, now);
             g.gain.linearRampToValueAtTime(gainScale, now + 0.015);
             g.gain.exponentialRampToValueAtTime(0.0001, now + 1.15);
             osc.connect(g); g.connect(audioCtx.destination);
             osc.start(now); osc.stop(now + 1.2);
           });
         };
         const draw = (p0) => {
           currentP = p0;
           inputEl.value = p0;
           const ps = windowFrom(p0);
           const a = ps[1] - ps[0], b = ps[2] - ps[1], c = ps[3] - ps[2];
           const sorted = [a, b, c].sort((x, y) => x - y);
           const status = sorted[0] + sorted[1] > sorted[2] ? "closed" : (sorted[0] + sorted[1] === sorted[2] ? "flat" : "broken");
           const P = a + b + c, s = P / 2;
           const areaSq = status === "closed" ? s * (s - a) * (s - b) * (s - c) : 0;
           const area = Math.sqrt(Math.max(0, areaSq));
           const R = status === "closed" ? (a * b * c) / (4 * area) : 0;
           const r = status === "closed" ? area / s : 0;
           const isRight = sorted[0] * sorted[0] + sorted[1] * sorted[1] === sorted[2] * sorted[2];
           const isEquable = status === "closed" && areaSq === P * P;
           const aura = auraInfo(ps);

           const dpr = Math.min(window.devicePixelRatio || 1, 2);
           const rect = cv.getBoundingClientRect();
           const W = Math.max(320, Math.round(rect.width)), H = Math.max(320, Math.round(rect.height));
           cv.width = W * dpr; cv.height = H * dpr;
           ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
           ctx.fillStyle = "#0e1217"; ctx.fillRect(0, 0, W, H);

           const palette = ["#38bdf8", "#5ce1e6", "#f0be59", "#4ade80", "#c084fc", "#fb7185"];
           ctx.textAlign = "left";
           ctx.font = "600 13px ui-monospace, monospace";
           ctx.fillStyle = "#f0be59";
           ctx.fillText(`(${ps.join(", ")})  →  edges (${a}, ${b}, ${c})`, 18, 26);

           if (status === "closed") {
             const bx = (b * b + c * c - a * a) / (2 * b);
             const by = 2 * area / b;
             const ox = b / 2, oy = (bx * bx + by * by - b * bx) / (2 * by);
             const ix = (b * bx + c * b) / P, iy = (b * by) / P;
             const sc = (Math.min(W, H) * 0.34) / Math.max(1, R);
             const cx = W * 0.5, cy = H * 0.53;
             const tx = (x) => cx + (x - ox) * sc;
             const ty = (y) => cy - (y - oy) * sc;

             // Painted spectral aura ring
             const segs = Math.max(6, Math.min(36, aura.emitters.length));
             const ringR = R * sc * 1.13;
             for (let k = 0; k < segs; k++) {
               const a0 = (k / segs) * Math.PI * 2;
               const a1 = a0 + (Math.PI * 2 / segs) * 0.78;
               const em = aura.emitters[k % aura.emitters.length] || 2;
               ctx.strokeStyle = palette[em % palette.length];
               ctx.lineWidth = 4.2;
               ctx.globalAlpha = 0.65;
               ctx.beginPath(); ctx.arc(tx(ox), ty(oy), ringR, a0, a1); ctx.stroke();
             }
             ctx.globalAlpha = 1;

             ctx.strokeStyle = isEquable ? "#f0be59" : "#38bdf8";
             ctx.lineWidth = 2;
             ctx.beginPath(); ctx.arc(tx(ox), ty(oy), R * sc, 0, Math.PI * 2); ctx.stroke();

             ctx.strokeStyle = "#4ade80";
             ctx.lineWidth = 1.8;
             ctx.beginPath(); ctx.arc(tx(ix), ty(iy), r * sc, 0, Math.PI * 2); ctx.stroke();

             ctx.fillStyle = isEquable ? "rgba(240,190,89,0.18)" : "rgba(56,189,248,0.15)";
             ctx.strokeStyle = isEquable ? "#f0be59" : "#ece7dc";
             ctx.lineWidth = 2.6;
             ctx.beginPath();
             ctx.moveTo(tx(0), ty(0)); ctx.lineTo(tx(b), ty(0)); ctx.lineTo(tx(bx), ty(by)); ctx.closePath();
             ctx.fill(); ctx.stroke();

             ctx.setLineDash([5, 4]); ctx.strokeStyle = "#c084fc"; ctx.lineWidth = 1.5;
             ctx.beginPath(); ctx.moveTo(tx(ox), ty(oy)); ctx.lineTo(tx(ix), ty(iy)); ctx.stroke();
             ctx.setLineDash([]);

             for (const [px, py, lbl] of [[0, 0, ps[1]], [b, 0, ps[2]], [bx, by, ps[3]]]) {
               ctx.beginPath(); ctx.arc(tx(px), ty(py), 5, 0, Math.PI * 2);
               ctx.fillStyle = "#f0be59"; ctx.fill();
             }
             if (isEquable) {
               ctx.textAlign = "right"; ctx.fillStyle = "#f0be59";
               ctx.fillText("★ UNIQUE EQUABLE 3-4-5: Δ = 24 = P", W - 18, 26);
             } else if (isRight) {
               ctx.textAlign = "right"; ctx.fillStyle = "#4ade80";
               ctx.fillText("PYTHAGOREAN RIGHT TRIANGLE", W - 18, 26);
             }
           } else {
             // Open / flat chain rendering
             const sc = (W * 0.72) / Math.max(1, P);
             const x0 = (W - P * sc) / 2, y0 = H * 0.56;
             const segColors = ["#38bdf8", "#f0be59", "#c084fc"];
             let curX = x0;
             [a, b, c].forEach((len, idx) => {
               const nx = curX + len * sc;
               ctx.strokeStyle = segColors[idx];
               ctx.lineWidth = 5;
               ctx.beginPath(); ctx.moveTo(curX, y0); ctx.lineTo(nx, y0); ctx.stroke();
               ctx.fillStyle = "#ece7dc"; ctx.font = "600 13px ui-monospace, monospace"; ctx.textAlign = "center";
               ctx.fillText(`g=${len}`, (curX + nx) / 2, y0 - 16);
               curX = nx;
             });
             ctx.fillStyle = "#fb7185"; ctx.textAlign = "center"; ctx.font = "700 16px system-ui, sans-serif";
             ctx.fillText(status === "flat" ? "FLAT (x + y = z) — Zero Area" : "BROKEN (x + y < z) — Cannot Close Triangle", W / 2, y0 + 48);
           }

           const sq = Math.round(areaSq);
           const isHeron = status === "closed" && Number.isInteger(Math.sqrt(sq));
           statsEl.innerHTML = [
             ["Status", status.toUpperCase() + (isEquable ? " · EQUABLE" : (isRight ? " · RIGHT" : (isHeron ? " · HERONIAN" : "")))],
             ["Perimeter P", P],
             ["Exact Δ² / Area", status === "closed" ? `${sq.toLocaleString()} (${area.toFixed(2)})` : "0"],
             ["R / r (min = 2.0)", status === "closed" ? `${R.toFixed(2)} / ${r.toFixed(2)} (${(R / r).toFixed(2)})` : "—"],
             ["Edge Hits", aura.edgeHits.join(" · ")],
             ["Total Aura Hits", `${aura.total} (${aura.emitters.length} emitters)`],
           ].map(([k, v]) => `<div class="gt-stat"><div class="gt-lbl">${k}</div><div class="gt-val">${v}</div></div>`).join("");

           root.querySelectorAll("[data-gt-p]").forEach((btn) => {
             btn.classList.toggle("active", Number(btn.dataset.gtP) === ps[0]);
           });
         };

         root.querySelectorAll("[data-gt-p]").forEach((btn) => {
           btn.addEventListener("click", () => draw(Number(btn.dataset.gtP)));
         });
         document.getElementById("gt-go").addEventListener("click", () => draw(Number(inputEl.value) || 677));
         document.getElementById("gt-next").addEventListener("click", () => {
           let p = nextPrime(currentP);
           for (let i = 0; i < 400; i++, p = nextPrime(p)) {
             const ps = windowFrom(p), s = [ps[1]-ps[0], ps[2]-ps[1], ps[3]-ps[2]].sort((x,y)=>x-y);
             if (s[0] + s[1] > s[2]) { draw(p); return; }
           }
         });
         document.getElementById("gt-prev").addEventListener("click", () => {
           let p = prevPrime(currentP);
           for (let i = 0; i < 400 && p > 3; i++, p = prevPrime(p)) {
             const ps = windowFrom(p), s = [ps[1]-ps[0], ps[2]-ps[1], ps[3]-ps[2]].sort((x,y)=>x-y);
             if (s[0] + s[1] > s[2]) { draw(p); return; }
           }
         });
         document.getElementById("gt-pyth").addEventListener("click", () => {
           let p = nextPrime(currentP);
           for (let i = 0; i < 2000; i++, p = nextPrime(p)) {
             const ps = windowFrom(p), s = [ps[1]-ps[0], ps[2]-ps[1], ps[3]-ps[2]].sort((x,y)=>x-y);
             if (s[0] + s[1] > s[2] && s[0]*s[0] + s[1]*s[1] === s[2]*s[2]) { draw(p); return; }
           }
         });
         document.getElementById("gt-audio").addEventListener("click", () => playChord(auraInfo(windowFrom(currentP)).emitters));
         document.getElementById("gt-fs").addEventListener("click", () => {
           if (!document.fullscreenElement) root.requestFullscreen && root.requestFullscreen();
           else document.exitFullscreen && document.exitFullscreen();
         });
         draw(677);
       })();
     </script>
   </div>

2. 100,000-Prime Census & Exact Theorems
----------------------------------------

Across all **100,017** consecutive 4-odd-prime windows up to :math:`p = 1{,}299{,}989`:

.. figure:: gap_triangles_taxonomy.png
   :alt: 2x2 census plate of 3-gap prime triangles across 100,000 odd primes
   :width: 98%

   *Left to right, top to bottom: (A) Real-prime closure surplus vs. Cramér’s 25% law, (B) Top 10 closed triangle shapes with ``(6, 8, 10)`` #2 overall, (C) Exact ``(677, 683, 691, 701)`` Pythagorean equable model, and (D) Combined composite aura correlations.*

.. figure:: gap_triangles_gallery.png
   :alt: 1x4 landmark gallery of prime-gap triangles with circumcircles, incircles, and spectral auras
   :width: 98%

   *Four landmark prime-gap triangles framed with circumcircles, incircles, Euler ``OI`` segments, and painted ``1760/k`` spectral aura rings.*

Key Verified Results
~~~~~~~~~~~~~~~~~~~~

- **The Unique Equable Prime-Gap Triangle Theorem:** Only **five** integer triangles in all of mathematics satisfy :math:`\Delta = P` (``(5,12,13), (6,8,10), (6,25,29), (7,15,20), (9,10,17)``). Because every odd-prime gap is even, **``(6, 8, 10)``** (:math:`\Delta = 24 = P,\, R = 5,\, r = 2`) is the **only equable consecutive prime-gap triangle that can ever exist**—and it appears **1,206 times** in the first 100,000 primes, first at ``(677, 683, 691, 701)``.
- **Real-Prime Closure Surplus (`31.97%` vs. `25.0%`):** Three independent exponential gaps close a triangle only ``25%`` of the time, yet real primes close **``31.97%``** (``31,977`` closed · ``9.29%`` flat · ``58.74%`` broken), holding steady at ``31.88%`` in ``[100k, 1.3M]``.
- **Pure Rational Trigonometry:** Because odd-prime gaps are even, the semiperimeter :math:`s = (p_3 - p_0)/2` is always an integer, :math:`\Delta^2 = s(s-a)(s-b)(s-c)` is **always an exact integer**, and :math:`R^2, r^2`, and all three Wildberger spreads lie strictly in :math:`\mathbb{Q}`.
- **Mod-6 Equilateral Theorem:** Any equilateral prime-gap triangle ``(g, g, g)`` with :math:`p_0 > 3` **must satisfy** :math:`6 \mid g` (else one of :math:`p_0, p_0+g, p_0+2g` is divisible by 3). Observed up to ``1.3M`` (``289`` total): ``g = 6`` (``234``), ``12`` (``38``), ``18`` (``15``), ``30`` (``2``).
- **Combined Aura Correlations (``p < 30,000``, ``1,131`` closed triangles):** Total composite proper-divisor hits :math:`\sum(\tau(m)-2)` inside ``(p₀, p₃)`` correlate at **``r = 0.962``** with Perimeter and **``r = 0.860``** with Area.

.. list-table:: All 6 Pythagorean Prime-Gap Families up to :math:`1{,}299{,}989` (``1,420`` Total)
   :widths: 28 20 26 26
   :header-rows: 1

   * - Sorted Sides
     - Count
     - Primitive Family
     - Area :math:`\Delta` / Perimeter :math:`P`
   * - ``(6, 8, 10)``
     - ``1,206``
     - ``2 × (3, 4, 5)``
     - **``24 / 24`` (Equable!)**
   * - ``(12, 16, 20)``
     - ``122``
     - ``4 × (3, 4, 5)``
     - ``96 / 48``
   * - ``(10, 24, 26)``
     - ``64``
     - ``2 × (5, 12, 13)``
     - ``120 / 60``
   * - ``(18, 24, 30)``
     - ``26``
     - ``6 × (3, 4, 5)``
     - ``216 / 72``
   * - ``(24, 32, 40)``
     - ``1``
     - ``8 × (3, 4, 5)``
     - ``384 / 96``
   * - ``(30, 40, 50)``
     - ``1``
     - ``10 × (3, 4, 5)``
     - ``600 / 120``

3. Painting with Prime Triads & 3D Prime-Gap Tetrahedra
-------------------------------------------------------

Hinging consecutive closed 3-gap triangles edge-to-edge along their shared middle gap :math:`g_{i+1}` turns prime-gap chains into **painted spectral ribbons**, while stepping up to 4-gap cyclic quadrilaterals (Brahmagupta) and 6-gap 3D tetrahedra (Cayley–Menger) uncovers an accelerating **dimensional closure surplus** over Cramér’s random model.

.. raw:: html

   <div id="sim-triad-painter" class="sim-applet-wrap">
     <div class="sim-applet-bar">
       <span class="sim-applet-title">Prime Triad Painter &amp; 3D Gap Tetrahedron Studio</span>
       <div class="sim-applet-actions">
         <button type="button" class="sim-btn" data-fs-target="sim-triad-painter">⛶ Fullscreen</button>
         <a href="../../_static/simulations/prime_triad_painter.html" target="_blank" rel="noopener" class="sim-btn sim-btn--accent">Open in New Tab &#8599;</a>
       </div>
     </div>
     <iframe src="../../_static/simulations/prime_triad_painter.html"
             title="Prime Triad Painter and 3D Gap Tetrahedron Studio"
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

.. figure:: gap_simplices_plate.png
   :alt: 2x2 archival plate of dimensional closure surplus, painted prime-triad ribbons, 3D Cayley-Menger prime-gap tetrahedra, and primorial regularity obstructions
   :width: 98%

   *Left to right, top to bottom: (A) Real-prime closure surplus across 2D triangles, 2D cyclic quads, and 3D tetrahedra; (B) Quadruple equable 3-4-5 crystal (``p = 316,753``) and 16-triangle marathon ribbon (``p = 1,024,721``); (C) Exact 3D Cayley–Menger projections of the first valid tetrahedron (``p = 349``) and first exact integer-volume tetrahedron (``p = 28,429, V = 48``); (D) Primorial regularity obstruction ladder.*

Dimensional Closure Surplus Ladder (:math:`p \le 1{,}299{,}989`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Real Primes vs. Cramér Random :math:`\mathrm{Exp}(1)` Gaps
   :widths: 26 18 18 14 24
   :header-rows: 1

   * - Simplex Family
     - Real Primes
     - Cramér Random
     - Surplus
     - Landmark / Exact Hits
   * - 2D Triangles (3 gaps)
     - ``31.97%``
     - ``25.00%``
     - **``1.28×``**
     - Quadruple ``3-4-5`` at ``316,753``
   * - 2D Cyclic Quads (4 gaps)
     - ``62.55%``
     - ``50.00%``
     - **``1.25×``**
     - ``1,944`` Brahmagupta int-area
   * - 3D Tetrahedra (6 gaps)
     - ``2.87%``
     - ``1.29%``
     - **``2.22×``**
     - ``2,874`` valid · ``4`` int-volume

Key Higher-Simplex Findings
~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Quadruple Equable 3-4-5 Crystal (``p = 316,753``):** The consecutive 6-gap run ``(6, 10, 8, 6, 10, 8)`` forms **four back-to-back equable ``(6, 8, 10)`` right triangles** (actually kicking off a **5-triangle** closed ribbon ending with ``(10, 8, 16)`` at ``p = 316,817``). The longest closed triad chain up to ``1.3M`` spans **16 consecutive triangles** starting at ``p = 1,024,721``.
- **Four Exact Integer-Volume 3D Prime-Gap Tetrahedra (``p ≤ 1,299,989``):**

  - ``p = 28,429`` · gaps ``(4, 6, 8, 16, 14, 16)`` · **``V = 48``** (``288V² = 663,552``)
  - ``p = 67,807`` · gaps ``(12, 10, 14, 10, 14, 16)`` · **``V = 192``**
  - ``p = 413,143`` · gaps ``(16, 8, 16, 14, 4, 6)`` · **``V = 48``**
  - ``p = 1,077,127`` · gaps ``(16, 18, 18, 12, 12, 18)`` · **``V = 384``**

- **Primorial Regularity Obstruction Ladder:** Any equal-gap prime simplex forces a primorial divisor on ``g``: equilateral 3-gap triangles require :math:`6 \mid g` (``289`` hits, first ``251``), equal-gap squares/rhombi require :math:`30 \mid g` (CPAP-5, ``0`` hits up to ``1.3M``; the unique all-even equable cyclic quad ``(4, 4, 4, 4)`` is **forbidden mod 3**), and regular 6-gap tetrahedra require :math:`210 \mid g` (CPAP-7, ``0`` hits up to ``1.3M``).

4. Exact Symbolic Verification (:mod:`geometor.primes.gap_triangles`)
---------------------------------------------------------------------

.. code-block:: python

   import sympy as sp
   from geometor.primes import (
       build_gap_triangle_model,
       combined_gap_aura,
       cyclic_quad_invariants,
       gap_tetrahedron_invariants,
       gap_triangle_invariants,
       scan_gap_triangles,
       scan_prime_simplices,
   )

   inv = gap_triangle_invariants(677, 683, 691, 701)
   assert inv["sides"] == (6, 8, 10)
   assert inv["is_pythagorean"] and inv["is_heronian"] and inv["is_equable"]
   assert inv["area_sq"] == 576 and inv["circumradius_sq"] == 25 and inv["inradius_sq"] == 4
   assert inv["spreads"] == (sp.Rational(9, 25), sp.Rational(16, 25), sp.Integer(1))

   t28429 = gap_tetrahedron_invariants(28429, 28433, 28439, 28447, 28463, 28477, 28493)
   assert t28429["is_integer_volume"] and t28429["volume_int"] == 48

   q_sq = cyclic_quad_invariants(101, 105, 109, 113, 117)
   assert q_sq["is_brahmagupta_integer"] and q_sq["is_equable"]

   aura = combined_gap_aura(677, 683, 691, 701)
   census = scan_gap_triangles(1000)
   simplices = scan_prime_simplices(1000)
   assert simplices["first_tets"][0]["p0"] == 349
   model = build_gap_triangle_model(6, 8, 10)  # Exact integer O=(4,3), I=(6,2)
