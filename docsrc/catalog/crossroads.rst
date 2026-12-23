:kicker: Unified Observatory · P.1–P.13 · Three Structural Bridges
:description: Explore a single integer simultaneously across all 13 geometric prime models, with river-teeth Web Audio sonification and three archival bridge plates.
:card_image: catalog/crossroads/bridge_03_farey_riemann_spectral.png

Crossroads: How All 13 Prime Models Intersect
=============================================

*We learn when we dwell.* Across five geometric families (**P.1–P.13**), the same arithmetic events reappear in different clothes: a silent beat in Mac Baconai’s circular pool is an untouched abscissa on Matiyasevich–Stechkin’s parabola, an empty hyperbola slice in the 3D ATG stone, a point inside one revolution on Sacks’s spiral, and a constructive spike in Riemann’s zeta-zero harmonics.

1. Interactive Observatory: One Integer Across All 13 Worlds
------------------------------------------------------------

Choose a milestone preset (**12**, **13**, **113**, **121**, **127**, **523**, **529**, or Mac’s river-stone frame **6,251**), type any integer :math:`n \ge 4`, step odd beats or jump between primes, and toggle **River Audio** to hear returning teeth ripple across the stone versus crystalline silence at every prime.

.. raw:: html

   <div id="crossroads-app" class="xr-app">
     <style>
       #crossroads-app {
         --xr-bg: #14181f;
         --xr-panel: #1b212b;
         --xr-card: #151a22;
         --xr-ink: #e8e3d8;
         --xr-muted: #98a2b3;
         --xr-border: #2e3746;
         --xr-teal: #38bdf8;
         --xr-gold: #e8b85a;
         --xr-emerald: #4ade80;
         --xr-rose: #fb7185;
         background: var(--xr-panel);
         border: 1px solid var(--xr-border);
         border-radius: 12px;
         padding: 14px;
         margin: 1.2rem 0 1.8rem 0;
         color: var(--xr-ink);
         font-family: system-ui, -apple-system, sans-serif;
         font-size: 13px;
       }
       #crossroads-app.xr-light {
         --xr-bg: #f8f5ee;
         --xr-panel: #fdfbf6;
         --xr-card: #f6f1e6;
         --xr-ink: #231f1a;
         --xr-muted: #6b6358;
         --xr-border: #d6cbb8;
         --xr-teal: #0e7490;
         --xr-gold: #b07f10;
         --xr-emerald: #15803d;
         --xr-rose: #9f1239;
       }
       #crossroads-app .xr-bar {
         display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 10px;
       }
       #crossroads-app button, #crossroads-app input[type="number"] {
         background: var(--xr-card); color: var(--xr-ink); border: 1px solid var(--xr-border);
         border-radius: 6px; padding: 5px 9px; font-size: 12.5px; cursor: pointer;
       }
       #crossroads-app button:hover { border-color: var(--xr-teal); }
       #crossroads-app button.xr-active { background: var(--xr-teal); color: #0c1218; border-color: var(--xr-teal); font-weight: 600; }
       #crossroads-app input[type="number"] { width: 92px; cursor: text; font-weight: 600; }
       #crossroads-app .xr-badge {
         display: inline-block; padding: 3px 9px; border-radius: 999px; font-weight: 700; font-size: 12px;
       }
       #crossroads-app .xr-prime { background: rgba(74,222,128,0.18); color: var(--xr-emerald); border: 1px solid var(--xr-emerald); }
       #crossroads-app .xr-comp { background: rgba(251,113,133,0.16); color: var(--xr-rose); border: 1px solid var(--xr-rose); }
       #crossroads-app .xr-sq { background: rgba(232,184,90,0.20); color: var(--xr-gold); border: 1px solid var(--xr-gold); }
       #crossroads-app .xr-grid {
         display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 10px;
       }
       #crossroads-app .xr-box {
         background: var(--xr-card); border: 1px solid var(--xr-border); border-radius: 9px; padding: 10px 12px;
       }
       #crossroads-app .xr-box h4 {
         margin: 0 0 6px 0; font-size: 12px; text-transform: uppercase; letter-spacing: 0.05em; color: var(--xr-gold);
       }
       #crossroads-app .xr-kv { margin: 3px 0; line-height: 1.45; }
       #crossroads-app .xr-kv b { color: var(--xr-ink); }
       #crossroads-app .xr-muted { color: var(--xr-muted); font-size: 11.8px; }
       #crossroads-app canvas { width: 100%; height: 185px; display: block; border-radius: 6px; background: var(--xr-bg); margin-top: 6px; }
     </style>

     <div class="xr-bar">
       <label>n = <input id="xr-n" type="number" min="4" max="200000" value="113"></label>
       <button id="xr-m2">−2</button>
       <button id="xr-p2">+2</button>
       <button id="xr-pp">Prev Prime</button>
       <button id="xr-np">Next Prime</button>
       <button id="xr-play">▶ Play</button>
       <button id="xr-audio">🔇 River Audio</button>
       <span id="xr-status"></span>
     </div>

     <div class="xr-bar">
       <span class="xr-muted">Milestones:</span>
       <button class="xr-pre" data-n="12">12</button>
       <button class="xr-pre" data-n="13">13</button>
       <button class="xr-pre" data-n="113">113</button>
       <button class="xr-pre" data-n="121">121 (11²)</button>
       <button class="xr-pre" data-n="127">127</button>
       <button class="xr-pre" data-n="523">523</button>
       <button class="xr-pre" data-n="529">529 (23²)</button>
       <button class="xr-pre" data-n="6251">6,251 (Mac)</button>
     </div>

     <div class="xr-grid">
       <div class="xr-box">
         <h4>I · Hyperbola Triad (P.1 · P.2 · P.5)</h4>
         <div id="xr-f1"></div>
       </div>
       <div class="xr-box">
         <h4>II · Square-Root Clock (P.6–P.10)</h4>
         <div id="xr-f2"></div>
         <canvas id="xr-sacks" width="340" height="185"></canvas>
       </div>
       <div class="xr-box">
         <h4>III · ATG Jagged Surface (P.13)</h4>
         <div id="xr-f3"></div>
         <canvas id="xr-jag" width="340" height="185"></canvas>
       </div>
       <div class="xr-box">
         <h4>IV · Complex &amp; Spectral Dual (P.11 · P.12)</h4>
         <div id="xr-f4"></div>
       </div>
     </div>
   </div>

   <script>
   (() => {
     const app = document.getElementById('crossroads-app');
     const inp = document.getElementById('xr-n');
     const ZEROS = [
       14.13472514, 21.02203964, 25.01085758, 30.42487613, 32.93506159,
       37.58617816, 40.91871901, 43.32707328, 48.00515088, 49.77383248,
       52.97032148, 56.44624770, 59.34704400, 60.83177852, 65.11254405,
       67.07981053, 69.54640171, 72.06715767, 75.70469070, 77.14484007,
       79.33737502, 82.91038085, 84.73549298, 87.42527461, 88.80911121,
       92.49189927, 94.65134404, 95.87063423, 98.83119422, 101.31785101
     ];

     function syncTheme() {
       const dt = document.documentElement.getAttribute('data-theme');
       const isLight = dt === 'light' || (!dt && window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches);
       app.classList.toggle('xr-light', !!isLight);
     }
     syncTheme();
     new MutationObserver(syncTheme).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });

     function isPrime(n) {
       if (n < 2) return false;
       if (n % 2 === 0) return n === 2;
       for (let d = 3; d * d <= n; d += 2) if (n % d === 0) return false;
       return true;
     }
     function hyperbolaPairs(n) {
       const out = [];
       for (let k = 2; k * k <= n; k++) if (n % k === 0) out.push([k, n / k]);
       return out;
     }
     function jaggedProfile(t) {
       const h = Math.floor(Math.sqrt(t));
       const arr = [];
       for (let k = 3; k <= h + 1; k += 2) {
         const q = Math.floor(t / k);
         const z = k * (2 * Math.floor((q - 1) / 2) + 1);
         arr.push({ k, z, u: z + 2 * k, sh: k > h });
       }
       return arr;
     }
     function psiSpectral(x) {
       const lx = Math.log(x), sx = Math.sqrt(x);
       let osc = 0;
       for (const g of ZEROS) {
         osc += (2 * sx / Math.sqrt(0.25 + g * g)) * Math.cos(g * lx - Math.atan(2 * g));
       }
       return x - osc - Math.log(2 * Math.PI);
     }
     function ulam(n) {
       if (n === 1) return [0, 0];
       const l = Math.ceil((Math.sqrt(n) - 1) / 2);
       const s = 2 * l, mx = (2 * l + 1) ** 2;
       let d = mx - n;
       if (d < s) return [l - d, -l]; d -= s;
       if (d < s) return [-l, -l + d]; d -= s;
       if (d < s) return [-l + d, l]; d -= s;
       return [l, l - d];
     }

     let audioOn = false, audioCtx = null, timer = null;
     function playRiverChord(n, pairs, roughness) {
       if (!audioOn) return;
       if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
       if (audioCtx.state === 'suspended') audioCtx.resume();
       const now = audioCtx.currentTime;
       if (pairs.length === 0) {
         // Crystalline prime stillness chime
         const o = audioCtx.createOscillator(), g = audioCtx.createGain();
         o.type = 'sine'; o.frequency.setValueAtTime(528, now);
         g.gain.setValueAtTime(0.06, now); g.gain.exponentialRampToValueAtTime(0.0008, now + 0.55);
         o.connect(g); g.connect(audioCtx.destination); o.start(now); o.stop(now + 0.56);
         return;
       }
       const active = pairs.slice(0, 8);
       active.forEach(([k], i) => {
         let freq = 1760 / k;
         while (freq < 130) freq *= 2;
         while (freq > 880) freq /= 2;
         const o = audioCtx.createOscillator(), g = audioCtx.createGain();
         o.type = 'triangle';
         o.frequency.setValueAtTime(freq, now + i * 0.025);
         const amp = Math.min(0.055, 0.22 / active.length);
         g.gain.setValueAtTime(amp, now + i * 0.025);
         g.gain.exponentialRampToValueAtTime(0.0008, now + 0.35 + Math.min(0.25, roughness * 0.004));
         o.connect(g); g.connect(audioCtx.destination);
         o.start(now + i * 0.025); o.stop(now + 0.62);
       });
     }

     function drawSacks(n, h, isP) {
       const cv = document.getElementById('xr-sacks');
       const ctx = cv.getContext('2d');
       const st = getComputedStyle(app);
       const W = cv.width, H = cv.height, cx = W / 2, cy = H / 2, R = 74;
       ctx.clearRect(0, 0, W, H);
       const rMin = Math.max(1, h - 1), rMax = h + 1;
       const scale = R / (rMax - rMin + 1.2);
       ctx.strokeStyle = st.getPropertyValue('--xr-border');
       ctx.lineWidth = 1;
       for (const rr of [h, h + 1]) {
         ctx.beginPath(); ctx.arc(cx, cy, (rr - rMin + 0.6) * scale, 0, Math.PI * 2); ctx.stroke();
       }
       ctx.strokeStyle = st.getPropertyValue('--xr-gold');
       ctx.setLineDash([4, 3]);
       ctx.beginPath(); ctx.moveTo(cx + 12, cy); ctx.lineTo(cx + R + 12, cy); ctx.stroke();
       ctx.setLineDash([]);

       const rn = Math.sqrt(n), th = 2 * Math.PI * rn;
       const px = cx + (rn - rMin + 0.6) * scale * Math.cos(th);
       const py = cy - (rn - rMin + 0.6) * scale * Math.sin(th);
       ctx.fillStyle = isP ? st.getPropertyValue('--xr-emerald') : st.getPropertyValue('--xr-rose');
       ctx.beginPath(); ctx.arc(px, py, 5.5, 0, Math.PI * 2); ctx.fill();
       ctx.fillStyle = st.getPropertyValue('--xr-muted');
       ctx.font = '11px system-ui';
       ctx.fillText('√n = ' + rn.toFixed(3) + '  (turn frac ' + (rn - Math.floor(rn)).toFixed(3) + ')', 10, 16);
       ctx.fillText(h + '² = ' + (h * h), cx + R - 38, cy - 6);
     }

     function drawJagged(n) {
       const cv = document.getElementById('xr-jag');
       const ctx = cv.getContext('2d');
       const st = getComputedStyle(app);
       const W = cv.width, H = cv.height;
       ctx.clearRect(0, 0, W, H);
       const t = n % 2 === 1 ? n : n - 1;
       if (t < 13) {
         ctx.fillStyle = st.getPropertyValue('--xr-muted');
         ctx.font = '12px system-ui';
         ctx.fillText('Odd jagged surface begins at t ≥ 13.', 14, 96);
         return { D: null, T: null, R: null };
       }
       const prof = jaggedProfile(t);
       const D = Math.max(...prof.map(e => t - e.z));
       const T = Math.min(...prof.map(e => e.u));
       let R = 0;
       for (let i = 0; i + 1 < prof.length; i++) R += Math.abs(prof[i + 1].z - prof[i].z);
       const show = prof.slice(0, 12);
       const minZ = Math.min(...show.map(e => e.z)) - 4;
       const maxZ = Math.max(t + 6, ...show.map(e => e.u)) + 4;
       const Y = z => H - 24 - ((z - minZ) / (maxZ - minZ)) * (H - 42);
       const dx = (W - 28) / show.length;

       ctx.strokeStyle = st.getPropertyValue('--xr-muted');
       ctx.beginPath(); ctx.moveTo(10, Y(t)); ctx.lineTo(W - 10, Y(t)); ctx.stroke();

       ctx.strokeStyle = st.getPropertyValue('--xr-rose');
       ctx.setLineDash([4, 3]);
       ctx.beginPath();
       ctx.moveTo(14 + dx * 0.5, Y(T - 2 * show[0].k));
       ctx.lineTo(14 + dx * (show.length - 0.5), Y(T - 2 * show[show.length - 1].k));
       ctx.stroke();
       ctx.setLineDash([]);

       show.forEach((e, i) => {
         const x = 14 + dx * (i + 0.5);
         ctx.fillStyle = e.sh ? st.getPropertyValue('--xr-gold') : st.getPropertyValue('--xr-teal');
         const bw = Math.max(6, Math.min(18, dx * 0.55));
         ctx.fillRect(x - bw / 2, Y(e.z), bw, H - 24 - Y(e.z));
         ctx.strokeStyle = st.getPropertyValue('--xr-rose');
         ctx.beginPath(); ctx.arc(x, Y(e.u), 3.5, 0, Math.PI * 2);
         if (e.u === T) { ctx.fillStyle = st.getPropertyValue('--xr-rose'); ctx.fill(); } else ctx.stroke();
         ctx.fillStyle = st.getPropertyValue('--xr-muted');
         ctx.font = '10px system-ui'; ctx.textAlign = 'center';
         ctx.fillText(e.k + (e.sh ? '*' : ''), x, H - 8);
       });
       ctx.textAlign = 'left';
       return { D, T, R };
     }

     function render(playSound) {
       let n = Math.max(4, Math.min(200000, Math.floor(+inp.value || 113)));
       inp.value = n;
       const isP = isPrime(n), h = Math.floor(Math.sqrt(n)), isSq = h * h === n;
       const pairs = hyperbolaPairs(n);
       const oddPairs = pairs.filter(([k, m]) => k % 2 === 1 && m % 2 === 1);
       const bigH = Math.floor(n / h);

       const badges = [
         isP ? '<span class="xr-badge xr-prime">PRIME · SILENT</span>' : '<span class="xr-badge xr-comp">COMPOSITE · ' + pairs.length + ' PAIR' + (pairs.length > 1 ? 'S' : '') + '</span>'
       ];
       if (isSq) badges.push('<span class="xr-badge xr-sq">SQUARE ' + h + '²' + (isPrime(h) ? ' · ATG ROOF = 0' : '') + '</span>');
       document.getElementById('xr-status').innerHTML = badges.join(' ');

       let logR = '−∞ (composite)';
       if (isP) {
         if (n <= 4000) {
           let s = 0; for (let k = 2; k < n; k++) s += Math.log(4 * Math.sin(Math.PI * n / k) ** 2);
           logR = s.toFixed(4);
         } else { logR = 'finite (> 0, prime)'; }
       }
       const pairStr = pairs.length ? pairs.slice(0, 6).map(([k, m]) => k + '×' + m).join(', ') + (pairs.length > 6 ? ' …' : '') : 'none (empty hyperbola km = ' + n + ')';
       document.getElementById('xr-f1').innerHTML =
         '<div class="xr-kv"><b>Hyperbola km = n:</b> ' + pairStr + '</div>' +
         '<div class="xr-kv"><b>One Ring (P.1–P.2):</b> ' + (isP ? '0 returns · ln ℛ(n) = ' + logR : (pairs.length * 2 - (isSq ? 1 : 0)) + ' returning waves') + '</div>' +
         '<div class="xr-kv"><b>Parabola Sieve (P.5):</b> ' + (isP ? 'untouched abscissa (' + n + ', 0)' : pairs.length + ' parabolic chord hit(s)') + '</div>' +
         '<div class="xr-kv"><b>Ford / Farey (P.3):</b> ' + (isP ? 'prime denominator family q = ' + n : 'composite denominator q = ' + n) + '</div>';

       let np = n + 1; while (!isPrime(np)) np++;
       let pp = n - 1; while (pp >= 2 && !isPrime(pp)) pp--;
       const [ux, uy] = ulam(n);
       const kr = Math.floor(Math.sqrt(n - 1)) + 1, kc = n - (kr * kr - kr + 1);
       const andr = Math.sqrt(np) - Math.sqrt(isP ? n : pp);
       document.getElementById('xr-f2').innerHTML =
         '<div class="xr-kv"><b>Square bracket:</b> [' + (h * h) + ', ' + ((h + 1) ** 2) + '] · <b>Ulam:</b> (' + ux + ', ' + uy + ') · <b>Klauber:</b> (' + kc + ', ' + kr + ')</div>' +
         '<div class="xr-kv"><b>Andrica Δ√p:</b> ' + andr.toFixed(5) + ' &lt; 1 (' + (isP ? n : pp) + ' → ' + np + ')</div>';
       drawSacks(n, h, isP);

       const jg = drawJagged(n);
       document.getElementById('xr-f3').innerHTML =
         '<div class="xr-kv"><b>Integer ruler (P.13):</b> h = ' + h + ', H = ' + bigH + ', tip R = (' + h + ', ' + bigH + ', ' + (h * bigH) + ')</div>' +
         '<div class="xr-kv"><b>Odd jagged (' + (n % 2 ? n : n - 1) + '):</b> D = ' + (jg.D ?? '—') + ' · T = ' + (jg.T ?? '—') + ' · R = ' + (jg.R ?? '—') + ' · odd hits = ' + oddPairs.length + '</div>';

       const gInert = isP && (n % 4 === 3);
       const eInert = isP && (n % 3 === 2);
       const psiS = psiSpectral(n + 0.5);
       document.getElementById('xr-f4').innerHTML =
         '<div class="xr-kv"><b>Gaussian ℤ[i] (P.11):</b> ' + (!isP ? 'composite in ℤ[i]' : (gInert ? 'inert prime (p ≡ 3 mod 4)' : 'splits in ℤ[i] (p = a² + b²)')) + '</div>' +
         '<div class="xr-kv"><b>Eisenstein ℤ[ω] (P.11):</b> ' + (!isP ? 'composite in ℤ[ω]' : (eInert ? 'inert prime (p ≡ 2 mod 3)' : 'splits / ramifies in ℤ[ω]')) + '</div>' +
         '<div class="xr-kv"><b>Riemann Spectral (P.12):</b> ψ₃₀(' + n + '.5) ≈ ' + psiS.toFixed(3) + ' (30 ζ-zeros)</div>' +
         '<div class="xr-kv xr-muted"><b>Bridge note:</b> Every jump in ψ(x) coincides with One Ring silence (at primes) or prime-power column births (like 121 = 11² and 529 = 23²).</div>';

       if (playSound) playRiverChord(n, pairs, jg.R || 0);
     }

     document.getElementById('xr-m2').onclick = () => { inp.value = Math.max(4, (+inp.value || 113) - 2); render(true); };
     document.getElementById('xr-p2').onclick = () => { inp.value = (+inp.value || 113) + 2; render(true); };
     document.getElementById('xr-pp').onclick = () => { let v = (+inp.value || 113) - 1; while (v > 2 && !isPrime(v)) v--; inp.value = Math.max(2, v); render(true); };
     document.getElementById('xr-np').onclick = () => { let v = (+inp.value || 113) + 1; while (!isPrime(v)) v++; inp.value = v; render(true); };
     document.getElementById('xr-audio').onclick = (e) => {
       audioOn = !audioOn;
       e.target.textContent = audioOn ? '🔊 River Audio' : '🔇 River Audio';
       e.target.classList.toggle('xr-active', audioOn);
       if (audioOn) render(true);
     };
     document.getElementById('xr-play').onclick = (e) => {
       if (timer) { clearInterval(timer); timer = null; e.target.textContent = '▶ Play'; e.target.classList.remove('xr-active'); return; }
       e.target.textContent = '⏸ Pause'; e.target.classList.add('xr-active');
       timer = setInterval(() => { inp.value = (+inp.value || 113) + 2; render(true); }, 700);
     };
     inp.oninput = () => render(false);
     app.querySelectorAll('.xr-pre').forEach(b => b.onclick = () => { inp.value = b.dataset.n; render(true); });
     render(false);
   })();
   </script>

2. Bridge 1 · The Divisor Hyperbola Triad (``P.1 ↔ P.5 ↔ P.13``)
----------------------------------------------------------------

Three seemingly unrelated geometric worlds share **the exact same underlying curve**—the divisor hyperbola :math:`k \cdot m = n` for integer sides :math:`2 \le k \le m`:

* **Periodic projection (P.1 · One Ring)**: Samples the fractional turn :math:`\varphi_k(n) = n/k - \lfloor n/k \rfloor`. A wave returns to the center precisely when :math:`(k, n/k)` lands on an integer point of :math:`km = n`.
* **Projective projection (P.5 · Parabola Sieve)**: Joins :math:`(k^2, -k)` and :math:`(m^2, m)` on :math:`x = y^2`. The straight chord cuts the :math:`x`-axis at :math:`x = km = n`.
* **Volumetric slice (P.13 · ATG Solid)**: Lifts :math:`(k, m)` directly to height :math:`z = km`, turning the floor :math:`k = m` into a parabola of births :math:`(k, k, k^2)` and every horizontal level :math:`z = n` into the hyperbola :math:`km = n`.

.. image:: crossroads/bridge_01_hyperbola_triad.png
   :alt: Bridge 1 — The Divisor Hyperbola Triad uniting One Ring, Parabola Sieve, and ATG Solid
   :width: 100%

Exact Symbolic Hyperbola Triad Plate (:math:`n = 12`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. picture:: crossroads/hyperbola_triad_12.svg
   :alt: Exact symbolic k-m divisor hyperbola Explorer SVG at n = 12

3. Bridge 2 · The Square-Root Clock (``P.6–P.8 ↔ P.9–P.10 ↔ P.13``)
-------------------------------------------------------------------

Wrapping integers in square-root coordinates :math:`\sqrt{n}` synchronizes spirals, classical prime-gap conjectures, and the growth of Mac’s 3D stone into a single clock where **one unit of** :math:`\sqrt{n}` **equals**:

* One full :math:`2\pi` revolution on the **Sacks spiral** (:doc:`P.8 <03-spirals-and-quadratics/03-sacks-spiral/index>`);
* One **Legendre square interval** :math:`(h^2, (h + 1)^2)` split at **Oppermann’s midpoint** :math:`h(h + 1)` (:doc:`P.10 <04-square-root-gap-bounds/02-gap-conjectures-hierarchy/index>`);
* **Andrica’s upper ceiling** :math:`\sqrt{p_{n+1}} - \sqrt{p_n} < 1` (:doc:`P.9 <04-square-root-gap-bounds/01-andrica-conjecture/index>`);
* The exact beat where the **ATG solid** births column :math:`P_h = (h, h, h^2)`—and when :math:`h` is prime (:math:`121 = 11^2`, :math:`529 = 23^2`), collapses its top roof area :math:`A_1` to zero while volume still increases (:doc:`P.13 <04-square-root-gap-bounds/03-atg-jagged-surface/index>`).

.. image:: crossroads/bridge_02_sqrt_clock.png
   :alt: Bridge 2 — The Square-Root Clock uniting Sacks spiral turns, Andrica/Oppermann bounds, and ATG column births
   :width: 100%

4. Bridge 3 · The Rational-to-Spectral Bridge (``P.2 ↔ P.3 ↔ P.12``)
--------------------------------------------------------------------

On Mac’s Euler phase ring (:doc:`P.2 <01-wave-and-circle-sieves/02-one-ring-phase/index>`), every active pulse :math:`k` sits at a reduced rational fraction :math:`(t \bmod k)/k`—the same Farey fractions whose tangent circles form **Ford’s packing** (:doc:`P.3 <01-wave-and-circle-sieves/03-ford-circles/index>`). In 1924, Jérôme Franel and Edmund Landau proved that the **Riemann Hypothesis is strictly equivalent** to the Farey spacing discrepancy growing no faster than :math:`O(Q^{1/2 + \varepsilon})`:

.. math::

   D_F(Q) = \sum_{j=1}^{M} \left|\, r_j - \frac{j}{M} \,\right| = O\!\left(Q^{\frac{1}{2} + \varepsilon}\right)
   \quad \Longleftrightarrow \quad \text{Riemann Hypothesis.}

Meanwhile, Mac’s direct-space waves (periods :math:`k \in \mathbb{N}`, silence at primes) are the time-domain mirror image of **Riemann’s explicit formula** (:doc:`P.12 <05-complex-lattices-and-spectral/02-riemann-explicit-formula/index>`), whose 30 zeta-zero harmonics :math:`-\sum \cos(\gamma_k \ln x)` spike sharply on every prime silence line.

.. image:: crossroads/bridge_03_farey_riemann_spectral.png
   :alt: Bridge 3 — Franel-Landau Farey discrepancy and One Ring direct-space silence vs. 30-zero Riemann spikes
   :width: 100%

5. Executable Python Bridge (``geometor.primes.bridges``)
---------------------------------------------------------

.. code-block:: python

   from geometor.primes import (
       build_hyperbola_triad_model,
       divisor_hyperbola_pairs,
       franel_discrepancy,
       inspect_integer_across_worlds,
   )

   print(divisor_hyperbola_pairs(6251))         # [(7, 893), (19, 329), (47, 133)]
   print(round(franel_discrepancy(20), 4))      # Franel-Landau Farey discrepancy
   ledger = inspect_integer_across_worlds(121)  # roof_collapses_to_point == True
   triad_12 = build_hyperbola_triad_model(12)   # exact symbolic Model, zero floats
