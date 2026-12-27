:kicker: Unified Observatory · P.1–P.23 · Thirteen Structural Bridges
:description: Explore a single integer simultaneously across all 23 geometric prime models, with the Master Time Engine, Presentation Stage Mode, QHD frame export, eight live Rosetta lenses, river-teeth Web Audio, and thirteen dark archival bridges.
:card_image: catalog/crossroads/bridge_04_ford_rosetta.png

Crossroads: How All 23 Prime Models Intersect
=============================================

*We learn when we dwell.* Across five geometric families (**P.1–P.23**), the same arithmetic events reappear in different clothes: a silent beat in Mac Baconai’s circular pool is an unbroken **Ford Prime Comb** on :math:`[0, 1]`, a horocycle in the **Poincaré disk**, an integer **Apollonian–Ford** Descartes circle & 3D Gaussian sphere, a double-silence **Goldbach Mirror** chord, a prime-bearing arm in the **Polar Prime Galaxy** and **Vogel Golden-Angle Sunflower**, a coprime rail on the **Primorial Wheel**, a crisp bijection in **Modular Cardioids**, an untouched abscissa on Matiyasevich–Stechkin’s parabola, a **volume plateau** :math:`J(p) = 0` in HPIM-ATG-3D, a resonance of Harper’s potential inside Hofstadter’s butterfly, a balanced step in the **Mertens–Ford center of mass** :math:`M(Q)`, a level-repelled **GUE** spacing in Riemann’s zeros, and a constructive spike in Riemann’s zeta-zero harmonics.

1. Interactive Observatory: One Integer Across All 23 Worlds
------------------------------------------------------------

Choose a milestone preset (**12**, **13**, **113**, **121**, **127**, **523**, **529**, or Mac’s river-stone frame **6,251**), type any integer :math:`n \ge 4`, step odd beats or jump between primes, and toggle **River Audio** to hear returning teeth ripple across the stone versus crystalline silence at every prime.

.. raw:: html

   <div id="crossroads-app" class="xr-app">
     <style>
       #crossroads-app {
         --xr-bg: #0e1217;
         --xr-panel: #141a22;
         --xr-card: #10151c;
         --xr-ink: #ece7dc;
         --xr-muted: #a8b4c6;
         --xr-border: #2c3646;
         --xr-skyline: #566882;
         --xr-teal: #38bdf8;
         --xr-gold: #f0be59;
         --xr-emerald: #4ade80;
         --xr-rose: #fb7185;
         background: var(--xr-panel);
         border: 1px solid var(--xr-border);
         border-radius: 12px;
         padding: 14px;
         width: 100%;
         max-width: min(68rem, 100%);
         margin: 1.4rem auto 2rem auto;
         box-sizing: border-box;
         color: var(--xr-ink);
         font-family: system-ui, -apple-system, sans-serif;
         font-size: 13px;
       }
       #crossroads-app:fullscreen,
       #crossroads-app:-webkit-full-screen {
         width: 100vw;
         height: 100vh;
         max-width: none !important;
         margin: 0 !important;
         border-radius: 0;
         overflow: auto;
         padding: 18px 24px;
       }
       #crossroads-app:fullscreen #xr-ford,
       #crossroads-app:-webkit-full-screen #xr-ford {
         height: 40vh;
       }
       #crossroads-app.xr-light {
         --xr-bg: #f8f5ee;
         --xr-panel: #fdfbf6;
         --xr-card: #f6f1e6;
         --xr-ink: #231f1a;
         --xr-muted: #5a5248;
         --xr-border: #d6cbb8;
         --xr-skyline: #7a7266;
         --xr-teal: #0e7490;
         --xr-gold: #b07f10;
         --xr-emerald: #15803d;
         --xr-rose: #9f1239;
       }
       #crossroads-app .xr-bar {
         display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 10px;
       }
       #crossroads-app button:not(.gt-btn--active):not(.xr-active), #crossroads-app input[type="number"] {
         background: var(--xr-bg) !important; color: var(--xr-ink) !important; border: 1px solid var(--xr-border) !important;
         border-radius: 6px; padding: 5px 9px; font-size: 12.5px; cursor: pointer;
       }
       #crossroads-app button:hover { border-color: var(--xr-teal) !important; }
       #crossroads-app button.xr-active,
       #crossroads-app button.gt-btn--active { background: var(--xr-teal) !important; color: #0c1218 !important; border-color: var(--xr-teal) !important; font-weight: 700 !important; }
       #crossroads-app button.gt-btn--gold.gt-btn--active { background: var(--xr-gold) !important; color: #0c1218 !important; border-color: var(--xr-gold) !important; }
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
       #crossroads-app .xr-wide { grid-column: 1 / -1; }
       #crossroads-app #xr-ford { height: 250px; }
     </style>

     <div class="gt-timebar" id="xr-timebar">
       <div class="gt-clock-tabs" title="Select temporal clock">
         <button type="button" class="gt-btn gt-clock gt-btn--active" data-clock="beat">Beat</button>
         <button type="button" class="gt-btn gt-clock" data-clock="flow">Flow</button>
         <button type="button" class="gt-btn gt-clock" data-clock="prime">Prime</button>
         <button type="button" class="gt-btn gt-clock" data-clock="root">√t</button>
       </div>
       <div class="gt-timebar-sep"></div>
       <div class="gt-timebar-group">
         <button type="button" class="gt-btn" id="xr-rev" title="Reverse time direction (R)">⇄ Fwd</button>
         <button type="button" class="gt-btn" id="xr-m2" title="Step back (←)">◀</button>
         <button type="button" class="gt-btn" id="xr-play" title="Play / Pause (Space)">▶ Play</button>
         <button type="button" class="gt-btn" id="xr-p2" title="Step forward (→)">▶|</button>
         <select id="xr-speed" class="gt-select" title="Playback speed">
           <option value="0.25">0.25×</option>
           <option value="0.5">0.5×</option>
           <option value="1" selected>1×</option>
           <option value="3">3×</option>
           <option value="10">10×</option>
         </select>
       </div>
       <span class="gt-time-readout" id="xr-t-readout">t = 113</span>
       <div class="gt-timebar-sep"></div>
       <div class="gt-timebar-group">
         <button type="button" class="gt-btn" id="xr-audio" title="Toggle river audio (A)">🔇 Audio</button>
         <button type="button" class="gt-btn gt-btn--gold" id="xr-stage" title="Presentation Stage Mode (P)">◈ Stage</button>
         <button type="button" class="gt-btn" id="xr-export" title="Export 2560×1440 QHD PNG frame">📸 QHD</button>
         <button type="button" class="gt-btn" id="xr-fs" title="Toggle fullscreen (F)">⛶ Full</button>
       </div>
     </div>

     <div class="xr-bar">
       <label>t = <input id="xr-n" type="number" min="4" max="200000" step="any" value="113"></label>
       <button id="xr-pp" title="Previous prime ([)">Prev Prime</button>
       <button id="xr-np" title="Next prime (])">Next Prime</button>
       <span id="xr-status"></span>
       <span class="gt-kbd-hint">Space · ←/→ · R rev · P stage · H hud · F full</span>
     </div>

     <div class="xr-bar">
       <span class="xr-muted">Milestones:</span>
       <button class="xr-pre" data-n="12">12</button>
       <button class="xr-pre" data-n="13">13</button>
       <button class="xr-pre" data-n="67">67</button>
       <button class="xr-pre" data-n="113">113</button>
       <button class="xr-pre" data-n="121">121 (11²)</button>
       <button class="xr-pre" data-n="127">127</button>
       <button class="xr-pre" data-n="523">523</button>
       <button class="xr-pre" data-n="529">529 (23²)</button>
       <button class="xr-pre" data-n="6251">6,251 (Mac)</button>
     </div>

     <div class="xr-grid">
       <div class="xr-box xr-wide">
         <div class="xr-bar" style="justify-content:space-between;margin-bottom:4px;">
           <h4 style="margin:0;">Rosetta Lens (P.1–P.3 · P.13–P.23)</h4>
           <div class="xr-bar" style="margin:0;">
             <button class="xr-fmode xr-active" data-mode="comb">Prime Comb</button>
             <button class="xr-fmode" data-mode="drops">Water Drops</button>
             <button class="xr-fmode" data-mode="butterfly">Winged Shtuka</button>
             <button class="xr-fmode" data-mode="mertens">Balance M(Q)</button>
             <button class="xr-fmode" data-mode="poincare">Poincaré 𝔻</button>
             <button class="xr-fmode" data-mode="spiral">Spiral Galaxy</button>
             <button class="xr-fmode" data-mode="goldbach">Goldbach Mirror</button>
             <button class="xr-fmode" data-mode="apollonian">Apollonian / GUE</button>
           </div>
         </div>
         <div id="xr-flux-row" class="xr-bar" style="display:none;margin:4px 0;">
           <label class="xr-muted" style="display:flex;align-items:center;gap:8px;width:100%;">
             Flux cursor α = <input id="xr-alpha" type="range" min="0" max="1" step="0.002" value="0.333" style="flex:1;accent-color:#f0be59;">
             <span id="xr-alpha-lbl" style="color:var(--xr-gold);font-family:monospace;min-width:90px;">1/3 (0.333)</span>
           </label>
         </div>
         <div id="xr-ford-info" class="xr-kv xr-muted"></div>
         <canvas id="xr-ford" width="840" height="270"></canvas>
       </div>
       <div class="xr-box">
         <h4>I · Hyperbola Triad (P.1 · P.2 · P.5)</h4>
         <div id="xr-f1"></div>
       </div>
       <div class="xr-box">
         <h4>II · Square-Root Clock &amp; Spirals (P.6–P.10 · P.17–P.18)</h4>
         <div id="xr-f2"></div>
         <canvas id="xr-sacks" width="340" height="185"></canvas>
       </div>
       <div class="xr-box">
         <h4>III · ATG &amp; HPIM Stone–Water (P.13)</h4>
         <div id="xr-f3"></div>
         <canvas id="xr-jag" width="340" height="185"></canvas>
       </div>
       <div class="xr-box">
         <h4>IV · Complex, Spectral &amp; Mertens (P.11–P.16)</h4>
         <div id="xr-f4"></div>
       </div>
     </div>
   </div>

   <script>
   function initCrossroads() {
     const app = document.getElementById('crossroads-app');
     if (!app) return;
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
       const isLight = dt === 'light';
       app.classList.toggle('xr-light', isLight);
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

     function gcd(a, b) {
       a = Math.abs(a); b = Math.abs(b);
       while (b) { const t = a % b; a = b; b = t; }
       return a;
     }
     function hpimStone(t) {
       if (t < 4) return 0;
       const h = Math.floor(Math.sqrt(t));
       let s = 0;
       for (let k = 2; k <= h; k++) s += Math.floor(t / k) - 1;
       return 2 * s - (h - 1) * (h - 1);
     }
     function hpimArea(t) {
       return t * Math.log(t / 4) - t + 4;
     }
     function drawFordSkyline(ctx, W, H, maxQ, st) {
       const padL = 32, padR = 24, padT = 18, padB = 26;
       const yMax = 0.30;
       const X = a => padL + a * (W - padL - padR);
       const Y = y => (H - padB) - (y / yMax) * (H - padT - padB);
       const scaleX = W - padL - padR;
       const scaleY = (H - padT - padB) / yMax;

       ctx.strokeStyle = st.getPropertyValue('--xr-skyline') || '#566882';
       ctx.lineWidth = 1.05;
       for (let q = 1; q <= maxQ; q++) {
         const r = 1 / (2 * q * q);
         for (let p = 0; p <= q; p++) {
           if (gcd(p, q) !== 1) continue;
           ctx.beginPath();
           ctx.ellipse(X(p / q), Y(r), r * scaleX, r * scaleY, 0, 0, Math.PI * 2);
           ctx.stroke();
         }
       }
       ctx.strokeStyle = st.getPropertyValue('--xr-ink');
       ctx.lineWidth = 1.25;
       ctx.beginPath(); ctx.moveTo(padL - 8, Y(0)); ctx.lineTo(W - padR + 8, Y(0)); ctx.stroke();

       ctx.fillStyle = st.getPropertyValue('--xr-muted');
       ctx.font = '10.5px system-ui';
       ctx.textAlign = 'center';
       [[0, '0/1'], [0.25, '1/4'], [0.5, '1/2'], [0.75, '3/4'], [1, '1/1']].forEach(([v, lbl]) => {
         ctx.fillText(lbl, X(v), H - 8);
       });
       ctx.textAlign = 'left';
       return { X, Y, scaleX, scaleY, yMax, padL, padR, padT, padB };
     }

     function mobiusMu(n) {
       if (n === 1) return 1;
       let count = 0, x = n;
       for (let d = 2; d * d <= x; d++) {
         if (x % d === 0) {
           x /= d;
           if (x % d === 0) return 0;
           count++;
         }
       }
       if (x > 1) count++;
       return count % 2 === 0 ? 1 : -1;
     }
     function mertensM(Q) {
       let s = 0;
       for (let k = 1; k <= Q; k++) s += mobiusMu(k);
       return s;
     }
     function poincareMap(re, im) {
       const ux = 2 * re - 1, uy = 2 * im;
       const nr = ux, ni = uy - 1, dr = ux, di = uy + 1;
       const den = dr * dr + di * di || 1e-12;
       const qr = (nr * dr + ni * di) / den;
       const qi = (ni * dr - nr * di) / den;
       return [-qi, qr];
     }
     function nearestFarey(alpha, maxQ) {
       let best = { p: 0, q: 1, err: Math.abs(alpha) };
       for (let q = 1; q <= maxQ; q++) {
         const p = Math.max(0, Math.min(q, Math.round(alpha * q)));
         if (gcd(p, q) !== 1) continue;
         const err = Math.abs(alpha - p / q);
         if (err < best.err) best = { p, q, err };
       }
       return best;
     }

     let fordMode = 'comb';
     let fluxAlpha = 1 / 3;
     let currentT = 113;

     function drawFordLens(n, isP, pairs, tCont) {
       const cv = document.getElementById('xr-ford');
       const ctx = cv.getContext('2d');
       const st = getComputedStyle(app);
       const W = cv.width, H = cv.height;
       ctx.clearRect(0, 0, W, H);
       const info = document.getElementById('xr-ford-info');
       const emerald = st.getPropertyValue('--xr-emerald');
       const rose = st.getPropertyValue('--xr-rose');
       const teal = st.getPropertyValue('--xr-teal');
       const gold = st.getPropertyValue('--xr-gold');
       const ink = st.getPropertyValue('--xr-ink');
       const muted = st.getPropertyValue('--xr-muted');
       const skyline = st.getPropertyValue('--xr-skyline') || '#566882';
       document.getElementById('xr-flux-row').style.display = fordMode === 'butterfly' ? 'flex' : 'none';

       if (fordMode === 'mertens') {
         const Q = Math.max(2, Math.min(n, 36));
         const cx = W * 0.30, cy = H * 0.52, R = Math.min(W * 0.22, H * 0.39);
         ctx.strokeStyle = ink; ctx.lineWidth = 1.4;
         ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
         ctx.strokeStyle = skyline; ctx.lineWidth = 0.7;
         ctx.beginPath(); ctx.moveTo(cx - R - 10, cy); ctx.lineTo(cx + R + 10, cy); ctx.stroke();
         ctx.beginPath(); ctx.moveTo(cx, cy - R - 10); ctx.lineTo(cx, cy + R + 10); ctx.stroke();
         let sumX = 0, sumY = 0;
         for (let q = 1; q <= Q; q++) {
           const mu = mobiusMu(q);
           const col = mu > 0 ? emerald : (mu < 0 ? rose : skyline);
           for (let p = 1; p <= q; p++) {
             if (gcd(p, q) !== 1) continue;
             const th = 2 * Math.PI * p / q;
             const vx = Math.cos(th), vy = Math.sin(th);
             sumX += vx; sumY += vy;
             ctx.fillStyle = col;
             ctx.beginPath(); ctx.arc(cx + vx * R, cy - vy * R, q <= 10 ? 3.5 : 2.1, 0, Math.PI * 2); ctx.fill();
           }
         }
         const mVal = Math.round(sumX);
         const scale = R / Math.max(4, Math.abs(mVal) + 1);
         ctx.strokeStyle = gold; ctx.lineWidth = 3;
         ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + sumX * scale, cy); ctx.stroke();
         ctx.fillStyle = gold;
         ctx.beginPath(); ctx.arc(cx + sumX * scale, cy, 4.8, 0, Math.PI * 2); ctx.fill();
         ctx.fillStyle = gold; ctx.font = 'bold 11px system-ui'; ctx.textAlign = 'center';
         ctx.fillText('M(' + Q + ') = ' + mVal, cx, cy - R - 8);
         // Right plot: M(q) staircase inside +-0.55*sqrt(q)
         const px0 = W * 0.56, px1 = W - 26, py0 = 26, py1 = H - 28;
         const qMax = Math.max(40, Math.min(n, 140));
         const Xq = q => px0 + (q / qMax) * (px1 - px0);
         const Ym = m => 0.5 * (py0 + py1) - (m / 8) * 0.5 * (py1 - py0);
         ctx.fillStyle = 'rgba(240,190,89,0.12)';
         ctx.beginPath();
         for (let q = 1; q <= qMax; q++) {
           const e = 0.55 * Math.sqrt(q);
           if (q === 1) ctx.moveTo(Xq(q), Ym(e)); else ctx.lineTo(Xq(q), Ym(e));
         }
         for (let q = qMax; q >= 1; q--) ctx.lineTo(Xq(q), Ym(-0.55 * Math.sqrt(q)));
         ctx.closePath(); ctx.fill();
         ctx.strokeStyle = skyline; ctx.lineWidth = 0.8;
         ctx.beginPath(); ctx.moveTo(px0, Ym(0)); ctx.lineTo(px1, Ym(0)); ctx.stroke();
         ctx.strokeStyle = teal; ctx.lineWidth = 1.65;
         ctx.beginPath();
         let runM = 0;
         for (let q = 1; q <= qMax; q++) {
           runM += mobiusMu(q);
           if (q === 1) ctx.moveTo(Xq(q), Ym(runM));
           else { ctx.lineTo(Xq(q), Ym(runM - mobiusMu(q))); ctx.lineTo(Xq(q), Ym(runM)); }
         }
         ctx.stroke();
         ctx.fillStyle = gold;
         ctx.beginPath(); ctx.arc(Xq(Q), Ym(mVal), 4.5, 0, Math.PI * 2); ctx.fill();
         ctx.fillStyle = muted; ctx.font = '10.5px system-ui'; ctx.textAlign = 'left';
         ctx.fillText('M(q) inside ±0.55√q RH envelope (q ≤ ' + qMax + ')', px0, py0 - 8);
         info.innerHTML = '<b>Incantation I · Balance of the Ring (Q=' + Q + '):</b> Σ e^(2πi·p/q) = <b>(' + sumX.toFixed(4) + ', ' + sumY.toFixed(4) + ')</b> = <b>M(' + Q + ') = ' + mVal + '</b> (green μ=+1, rose μ=−1, slate μ=0).';
         return;
       }

       if (fordMode === 'poincare') {
         const cx = W / 2, cy = H / 2, R = Math.min(W, H) * 0.42;
         ctx.fillStyle = '#0a0e14';
         ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill();
         ctx.strokeStyle = gold; ctx.lineWidth = 1.8;
         ctx.stroke();
         const Q = Math.min(Math.max(4, Math.floor(Math.sqrt(n))), 9);
         for (let q = 1; q <= Q; q++) {
           const r = 1 / (2 * q * q);
           for (let p = 0; p <= q; p++) {
             if (gcd(p, q) !== 1) continue;
             ctx.strokeStyle = q === 1 ? gold : (q === 2 ? rose : (q <= 4 ? teal : skyline));
             ctx.lineWidth = q <= 2 ? 1.45 : 0.95;
             ctx.beginPath();
             for (let s = 0; s <= 48; s++) {
               const a = (s / 48) * Math.PI * 2;
               const [wx, wy] = poincareMap(p / q + r * Math.cos(a), r + r * Math.sin(a));
               if (s === 0) ctx.moveTo(cx + wx * R, cy - wy * R);
               else ctx.lineTo(cx + wx * R, cy - wy * R);
             }
             ctx.stroke();
           }
         }
         ctx.fillStyle = gold; ctx.font = 'bold 10.5px system-ui'; ctx.textAlign = 'center';
         [[0,'0/1'],[0.5,'1/2'],[1,'1/1']].forEach(([v, lbl]) => {
           const [wx, wy] = poincareMap(v, 0);
           ctx.fillText(lbl, cx + wx * R * 1.12, cy - wy * R * 1.12 + 3);
         });
         ctx.fillText('∞', cx, cy - R * 1.09);
         ctx.textAlign = 'left';
         info.innerHTML = '<b>Poincaré Disk Farey Mandala (P.15 · F_' + Q + '):</b> Conformal Cayley transform maps every Ford circle C(p/q) into a horocycle tangent to ∂𝔻.';
         return;
       }

       if (fordMode === 'spiral') {
         const effN = Math.max(400, Math.min(n * 4, 22000));
         const cx = W / 2, cy = H / 2, R = Math.min(W, H) * 0.44;
         const scale = R / effN;
         ctx.fillStyle = '#080b10';
         ctx.fillRect(0, 0, W, H);
         const palette = [teal, emerald, gold, '#60a5fa'];
         for (let p = 2; p <= effN; p++) {
           if (!isPrime(p)) continue;
           const sx = cx + p * Math.cos(p) * scale;
           const sy = cy - p * Math.sin(p) * scale;
           ctx.fillStyle = palette[p % 4];
           ctx.fillRect(sx - 1.0, sy - 1.0, 2.0, 2.0);
         }
         if (n <= effN) {
           const bx = cx + n * Math.cos(n) * scale;
           const by = cy - n * Math.sin(n) * scale;
           ctx.strokeStyle = isP ? emerald : rose;
           ctx.lineWidth = 2.0;
           ctx.beginPath(); ctx.arc(bx, by, 7.5, 0, Math.PI * 2); ctx.stroke();
           ctx.fillStyle = isP ? emerald : rose;
           ctx.beginPath(); ctx.arc(bx, by, 3.0, 0, Math.PI * 2); ctx.fill();
         }
         const fam = effN >= 1500 ? '44/7 (20 prime arms)' : '6/1 & 19/3 arms';
         info.innerHTML = '<b>Polar Prime Galaxy (P.17 · N≤' + effN.toLocaleString() + '):</b> ' + fam +
           ' · n=' + n + ' sits on arm <b>' + (n % 44) + ' mod 44</b> (' + (gcd(n, 44) === 1 ? 'coprime prime arm' : 'ghost arm') +
           '). Full 5-spiral explorer: <a href="03-spirals-and-quadratics/observatory.html" style="color:' + gold + ';">Spiral Galaxy Observatory →</a>';
         return;
       }

       if (fordMode === 'goldbach') {
         const evenT = n % 2 === 0 ? n : n + 1;
         const half = evenT / 2;
         const pairs = [];
         ctx.fillStyle = '#080b10';
         ctx.fillRect(0, 0, W, H);
         const padL = 36, padR = 24, yFwd = H * 0.28, yRev = H * 0.72, yMid = H * 0.50;
         const X = (v) => padL + ((v - 2) / Math.max(2, half - 2)) * (W - padL - padR);
         ctx.strokeStyle = skyline; ctx.lineWidth = 0.8; ctx.setLineDash([4, 4]);
         ctx.beginPath(); ctx.moveTo(padL, yFwd); ctx.lineTo(W - padR, yFwd);
         ctx.moveTo(padL, yRev); ctx.lineTo(W - padR, yRev); ctx.stroke(); ctx.setLineDash([]);
         ctx.strokeStyle = st.getPropertyValue('--xr-border');
         ctx.beginPath(); ctx.moveTo(padL, yMid); ctx.lineTo(W - padR, yMid); ctx.stroke();
         const stride = half > 240 ? Math.ceil(half / 240) : 1;
         for (let t = 2; t <= half; t++) {
           const pf = isPrime(t), pr = isPrime(evenT - t);
           const x = X(t);
           if (pf && pr) {
             pairs.push([t, evenT - t]);
             ctx.strokeStyle = gold; ctx.lineWidth = half <= 120 ? 2.0 : 1.1;
             ctx.beginPath(); ctx.moveTo(x, yFwd); ctx.lineTo(x, yRev); ctx.stroke();
             ctx.fillStyle = emerald;
             ctx.beginPath(); ctx.arc(x, yFwd, 3.6, 0, Math.PI * 2); ctx.fill();
             ctx.beginPath(); ctx.arc(x, yRev, 3.6, 0, Math.PI * 2); ctx.fill();
           } else if (t % stride === 0) {
             if (pf) { ctx.fillStyle = teal; ctx.beginPath(); ctx.arc(x, yFwd, 2.1, 0, Math.PI * 2); ctx.fill(); }
             if (pr) { ctx.fillStyle = rose; ctx.beginPath(); ctx.arc(x, yRev, 2.1, 0, Math.PI * 2); ctx.fill(); }
           }
         }
         ctx.fillStyle = teal; ctx.font = '10.5px monospace'; ctx.fillText('t', 12, yFwd + 3);
         ctx.fillStyle = rose; ctx.fillText('2n−t', 4, yRev + 3);
         const ex = pairs.slice(0, 5).map(([a, b]) => a + '+' + b).join(', ');
         info.innerHTML = '<b>Goldbach Twin One-Ring Mirror (P.22 · 2n = ' + evenT + '):</b> <b>' + pairs.length +
           '</b> double-silence chord' + (pairs.length === 1 ? '' : 's') + (ex ? ' — ' + ex + (pairs.length > 5 ? ' …' : '') : '') + '.';
         return;
       }

       if (fordMode === 'apollonian') {
         ctx.fillStyle = '#080b10';
         ctx.fillRect(0, 0, W, H);
         // Left half: Apollonian-Ford strip gasket via exact integer Descartes reflections
         const gw = W * 0.44, gh = H - 34, gx0 = 24, gy0 = H - 18;
         const GX = (x) => gx0 + x * gw, GY = (y) => gy0 - y * gh;
         ctx.strokeStyle = gold; ctx.lineWidth = 1.2;
         ctx.beginPath(); ctx.moveTo(gx0, GY(0)); ctx.lineTo(gx0 + gw, GY(0));
         ctx.moveTo(gx0, GY(1)); ctx.lineTo(gx0 + gw, GY(1)); ctx.stroke();
         const qSeed = [[0,0,-1],[0,0,1],[2,0,1],[2,2,1]];
         const seenC = new Map([['2,0,1', [2,0,1]], ['2,2,1', [2,2,1]]]);
         const seenQ = new Set();
         const bfs = [[qSeed, 0]];
         while (bfs.length > 0 && seenC.size < 220) {
           const [qd, dp] = bfs.shift();
           if (dp >= 5) continue;
           for (let i = 0; i < 4; i++) {
             const o = qd.filter((_, j) => j !== i), old = qd[i];
             const nb = 2 * (o[0][0] + o[1][0] + o[2][0]) - old[0];
             const nwx = 2 * (o[0][1] + o[1][1] + o[2][1]) - old[1];
             const nwy = 2 * (o[0][2] + o[1][2] + o[2][2]) - old[2];
             if (nb <= 0 || nb > 160 || nwx < 0 || nwx > nb || nwy <= 0 || nwy >= nb) continue;
             const key = nb + ',' + nwx + ',' + nwy;
             if (seenC.has(key)) continue;
             seenC.set(key, [nb, nwx, nwy]);
             const nq = [...o, [nb, nwx, nwy]];
             const qk = nq.map(c => c.join(',')).sort().join('|');
             if (!seenQ.has(qk)) { seenQ.add(qk); bfs.push([nq, dp + 1]); }
           }
         }
         seenC.forEach(([b, wx, wy]) => {
           const r = 1 / b, cx = wx / b, cy = wy / b;
           const isF = wy === 1 && Number.isInteger(Math.sqrt(b / 2));
           ctx.strokeStyle = b === 2 ? gold : (isF ? emerald : teal);
           ctx.lineWidth = b <= 8 ? 1.5 : 0.9;
           ctx.beginPath(); ctx.ellipse(GX(cx), GY(cy), r * gw, r * gh, 0, 0, Math.PI * 2); ctx.stroke();
         });
         // Right half: GUE Wigner surmise vs Poisson + unfolded zeta spacings (first 30)
         const rx0 = W * 0.54, rw = W * 0.43, ry0 = H - 24, rh = H - 46;
         const RX = (s) => rx0 + (s / 2.6) * rw, RY = (p) => ry0 - (p / 1.1) * rh;
         ctx.strokeStyle = skyline; ctx.lineWidth = 1;
         ctx.beginPath(); ctx.moveTo(rx0, ry0); ctx.lineTo(rx0 + rw, ry0); ctx.stroke();
         const sps = [];
         for (let i = 0; i + 1 < ZEROS.length; i++) {
           const d = Math.log((ZEROS[i] + ZEROS[i + 1]) / (4 * Math.PI)) / (2 * Math.PI);
           sps.push((ZEROS[i + 1] - ZEROS[i]) * d);
         }
         const bins = new Array(10).fill(0), bw = 2.6 / 10;
         sps.forEach(s => { const bi = Math.min(9, Math.floor(s / bw)); bins[bi]++; });
         ctx.fillStyle = 'rgba(56,189,248,0.34)'; ctx.strokeStyle = teal;
         bins.forEach((cnt, i) => {
           const dens = cnt / (sps.length * bw);
           ctx.fillRect(RX(i * bw), RY(dens), RX((i + 1) * bw) - RX(i * bw) - 2, ry0 - RY(dens));
           ctx.strokeRect(RX(i * bw), RY(dens), RX((i + 1) * bw) - RX(i * bw) - 2, ry0 - RY(dens));
         });
         ctx.strokeStyle = gold; ctx.lineWidth = 2.0; ctx.beginPath();
         for (let i = 0; i <= 100; i++) {
           const s = (i / 100) * 2.6, p = (32 / (Math.PI * Math.PI)) * s * s * Math.exp(-4 * s * s / Math.PI);
           if (i === 0) ctx.moveTo(RX(s), RY(p)); else ctx.lineTo(RX(s), RY(p));
         }
         ctx.stroke();
         ctx.strokeStyle = rose; ctx.lineWidth = 1.4; ctx.setLineDash([4, 3]); ctx.beginPath();
         for (let i = 0; i <= 80; i++) {
           const s = (i / 80) * 2.6, p = Math.exp(-s);
           if (i === 0) ctx.moveTo(RX(s), RY(p)); else ctx.lineTo(RX(s), RY(p));
         }
         ctx.stroke(); ctx.setLineDash([]);
         ctx.fillStyle = gold; ctx.font = 'bold 11px system-ui';
         ctx.fillText('Apollonian–Ford Strip (P.21)', gx0, 16);
         ctx.fillText('GUE Repulsion vs Poisson (P.23 · γ₁..γ₃₀)', rx0, 16);
         info.innerHTML = '<b>Apollonian–Ford &amp; GUE Repulsion (P.21 × P.23):</b> Exact Descartes strip bends (left, Ford circles emerald/gold) paired with unfolded Riemann zeta-zero spacings matching the GUE Wigner surmise P(0) = 0 (right).';
         return;
       }

       const Q = Math.min(n, 20);
       const g = drawFordSkyline(ctx, W, H, Q, st);

       if (fordMode === 'comb') {
         let fresh = 0, eclip = 0;
         const lim = n <= 40 ? n : 40;
         for (let k = 1; k < n; k++) {
           const d = gcd(k, n);
           if (d === 1) fresh++; else eclip++;
           if (n <= 60 || k <= 40) {
             const a = k / n, q = n / d, ar = 1 / (2 * q * q);
             if (d === 1) {
               ctx.fillStyle = emerald;
               ctx.beginPath(); ctx.arc(g.X(a), g.Y(0), n <= 25 ? 4.2 : 2.6, 0, Math.PI * 2); ctx.fill();
               if (n <= 20) {
                 ctx.strokeStyle = emerald; ctx.lineWidth = 1.4;
                 ctx.beginPath(); ctx.ellipse(g.X(a), g.Y(ar), ar * g.scaleX, ar * g.scaleY, 0, 0, Math.PI * 2); ctx.stroke();
               }
             } else {
               const topY = Math.min(ar, 0.275);
               ctx.strokeStyle = rose; ctx.lineWidth = 1.15;
               ctx.beginPath(); ctx.moveTo(g.X(a), g.Y(0)); ctx.lineTo(g.X(a), g.Y(topY)); ctx.stroke();
               ctx.fillStyle = rose;
               ctx.beginPath(); ctx.arc(g.X(a), g.Y(topY), 3.3, 0, Math.PI * 2); ctx.fill();
             }
           }
         }
         info.innerHTML = '<b>Prime Comb (n=' + n + '):</b> ' + fresh + ' fresh emerald slot' + (fresh === 1 ? '' : 's') +
           ' · ' + eclip + ' eclipsed by ancestor Ford circles' +
           (eclip === 0 ? ' — <b style="color:' + emerald + '">unbroken comb (PRIME)!</b>' : '') +
           (n > 60 ? ' <span class="xr-muted">(drawing first ' + Math.min(lim, n - 1) + ' slots for clarity)</span>' : '');
       } else if (fordMode === 'drops') {
         const maxK = Math.min(n - 1, 60);
         let allZeros = 0;
         for (let k = 2; k <= maxK; k++) {
           const raw = tCont / k;
           const rem = raw - Math.floor(raw);
           if (Math.abs(rem) < 1e-4 || Math.abs(1 - rem) < 1e-4) {
             allZeros++; continue;
           }
           const yTop = Math.min(1 / (k * k), 0.26);
           ctx.strokeStyle = teal; ctx.lineWidth = 0.85;
           ctx.beginPath(); ctx.moveTo(g.X(rem), g.Y(0)); ctx.lineTo(g.X(rem), g.Y(yTop)); ctx.stroke();
           ctx.fillStyle = teal;
           ctx.beginPath(); ctx.arc(g.X(rem), g.Y(yTop), 3.6, 0, Math.PI * 2); ctx.fill();
         }
         if (Math.abs(tCont - Math.round(tCont)) < 1e-3) {
           allZeros = 0;
           for (let k = 2; k < n; k++) if (n % k === 0) allZeros++;
         }
         if (allZeros > 0) {
           ctx.fillStyle = rose;
           ctx.beginPath(); ctx.arc(g.X(0), g.Y(0.02), 8.5, 0, Math.PI * 2); ctx.fill();
           ctx.font = 'bold 11px system-ui';
           ctx.fillText(allZeros + ' return' + (allZeros > 1 ? 's' : '') + ' on C(0/1)', g.X(0) + 14, g.Y(0.02) + 4);
         } else {
           ctx.strokeStyle = emerald; ctx.lineWidth = 2;
           ctx.beginPath(); ctx.arc(g.X(0), g.Y(0), 6, 0, Math.PI * 2); ctx.stroke();
           ctx.fillStyle = emerald; ctx.font = 'bold 11px system-ui';
           ctx.fillText('0 drops hit C(0/1) — pure flow!', g.X(0) + 12, g.Y(0.04));
         }
         info.innerHTML = '<b>Water Drops δ_k(' + tCont.toFixed(2) + ') = frac(t/k):</b> Switch to <b>Flow</b> clock &amp; press Play to watch drops glide continuously across the Ford skyline and snap into C(0/1) at composites.';
       } else {
         // Draw Harper/Butterfly spectral dots aligned over Ford circles
         const bandTop = g.padT + 4, bandH = (g.Y(0) - g.padT) * 0.56;
         ctx.fillStyle = 'rgba(56,189,248,0.52)';
         for (let q = 1; q <= 9; q++) {
           for (let p = 0; p <= q; p++) {
             if (gcd(p, q) !== 1) continue;
             const a = p / q;
             for (let m = 0; m < q; m++) {
               const u = q === 1 ? 0.5 : m / (q - 1);
               const yE = bandTop + u * bandH;
               ctx.fillRect(g.X(a) - 1.3, yE - 1.3, 2.6, 2.6);
             }
           }
         }
         ctx.strokeStyle = gold; ctx.lineWidth = 1.65;
         ctx.beginPath();
         const nDisp = Math.min(n, 24);
         for (let i = 0; i <= 420; i++) {
           const a = i / 420;
           const v = 4 * Math.sin(Math.PI * nDisp * a) ** 2;
           const y = (v / 4) * 0.26;
           if (i === 0) ctx.moveTo(g.X(a), g.Y(y)); else ctx.lineTo(g.X(a), g.Y(y));
         }
         ctx.stroke();
         const near = nearestFarey(fluxAlpha, 12);
         const ar = 1 / (2 * near.q * near.q);
         ctx.strokeStyle = rose; ctx.lineWidth = 1.8;
         ctx.beginPath(); ctx.moveTo(g.X(fluxAlpha), g.padT); ctx.lineTo(g.X(fluxAlpha), g.Y(0)); ctx.stroke();
         ctx.strokeStyle = emerald; ctx.lineWidth = 2.0;
         ctx.beginPath(); ctx.ellipse(g.X(near.p / near.q), g.Y(ar), ar * g.scaleX, ar * g.scaleY, 0, 0, Math.PI * 2); ctx.stroke();
         const qVal = 4 * Math.sin(Math.PI * nDisp * (near.p / near.q)) ** 2;
         document.getElementById('xr-alpha-lbl').textContent = near.p + '/' + near.q + ' (' + fluxAlpha.toFixed(3) + ')';
         info.innerHTML = '<b>Incantation III · Winged Shtuka &amp; Ford–Butterfly Cursor:</b> Nearest Farey/Ford circle <b>C(' + near.p + '/' + near.q + ')</b> (' + near.q + ' Bloch bands) · Harper/One Ring potential V = <b>' + qVal.toFixed(4) + '</b>.';
       }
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
       ctx.strokeStyle = st.getPropertyValue('--xr-skyline') || '#566882';
       ctx.lineWidth = 1.15;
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

       ctx.strokeStyle = st.getPropertyValue('--xr-ink');
       ctx.lineWidth = 1.3;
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

     function render(playSound, tOverride, source) {
       const tCont = tOverride !== undefined ? tOverride : (parseFloat(inp.value) || 113);
       currentT = Math.max(4, Math.min(200000, tCont));
       const n = Math.round(currentT);
       if (tOverride !== undefined && source !== 'input') {
         inp.value = (engine && (engine.clock === 'flow' || engine.clock === 'root')) ? currentT.toFixed(2) : String(n);
       }
       document.getElementById('xr-t-readout').textContent = (engine && (engine.clock === 'flow' || engine.clock === 'root')) ? ('t = ' + currentT.toFixed(2)) : ('t = ' + n);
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
       const vogelFrac = (n * (2 - (1 + Math.sqrt(5)) / 2)) % 1;
       document.getElementById('xr-f2').innerHTML =
         '<div class="xr-kv"><b>Square bracket:</b> [' + (h * h) + ', ' + ((h + 1) ** 2) + '] · <b>Ulam:</b> (' + ux + ', ' + uy + ') · <b>Klauber:</b> (' + kc + ', ' + kr + ')</div>' +
         '<div class="xr-kv"><b>Andrica Δ√p:</b> ' + andr.toFixed(5) + ' &lt; 1 (' + (isP ? n : pp) + ' → ' + np + ')</div>' +
         '<div class="xr-kv"><b>Polar mod 44 (P.17):</b> ' + (n % 44) + (gcd(n, 44) === 1 ? ' (prime arm)' : ' (ghost arm)') + ' · <b>Vogel φ-turn (P.18):</b> ' + vogelFrac.toFixed(4) + '</div>';
       drawSacks(n, h, isP);

       const jg = drawJagged(n);
       const L_n = hpimStone(n), A_n = hpimArea(n), R_n = A_n - L_n, J_n = L_n - hpimStone(n - 1);
       document.getElementById('xr-f3').innerHTML =
         '<div class="xr-kv"><b>Integer ruler (P.13):</b> h = ' + h + ', H = ' + bigH + ', tip R = (' + h + ', ' + bigH + ', ' + (h * bigH) + ')</div>' +
         '<div class="xr-kv"><b>HPIM Stone/Water:</b> L = ' + L_n + ' · R = ' + R_n.toFixed(2) + ' · J = ' + J_n + (J_n === 0 ? ' (plateau!)' : '') + '</div>' +
         '<div class="xr-kv"><b>Odd jagged (' + (n % 2 ? n : n - 1) + '):</b> D = ' + (jg.D ?? '—') + ' · T = ' + (jg.T ?? '—') + ' · R = ' + (jg.R ?? '—') + ' · odd hits = ' + oddPairs.length + '</div>';
       drawFordLens(n, isP, pairs, currentT);

       const gInert = isP && (n % 4 === 3);
       const eInert = isP && (n % 3 === 2);
       const psiS = psiSpectral(n + 0.5);
       const mQ = n <= 500 ? mertensM(n) : null;
       document.getElementById('xr-f4').innerHTML =
         '<div class="xr-kv"><b>Gaussian ℤ[i] (P.11):</b> ' + (!isP ? 'composite in ℤ[i]' : (gInert ? 'inert prime (p ≡ 3 mod 4)' : 'splits in ℤ[i] (p = a² + b²)')) + '</div>' +
         '<div class="xr-kv"><b>Eisenstein ℤ[ω] (P.11):</b> ' + (!isP ? 'composite in ℤ[ω]' : (eInert ? 'inert prime (p ≡ 2 mod 3)' : 'splits / ramifies in ℤ[ω]')) + '</div>' +
         '<div class="xr-kv"><b>Riemann Spectral (P.12):</b> ψ₃₀(' + n + '.5) ≈ ' + psiS.toFixed(3) + ' (30 ζ-zeros)</div>' +
         '<div class="xr-kv"><b>Mertens–Ford (P.16):</b> μ(n) = ' + mobiusMu(n) + (mQ !== null ? (' · M(n) = ' + mQ) : '') + '</div>';

       if (playSound) playRiverChord(n, pairs, jg.R || 0);
     }

     const engine = window.GeometorTimeEngine ? new window.GeometorTimeEngine({
       initial: 113,
       min: 4,
       max: 200000,
       clock: 'beat',
       onChange: (tVal, meta) => {
         const playBtn = document.getElementById('xr-play');
         if (playBtn) {
           playBtn.textContent = meta.playing ? '⏸ Pause' : '▶ Play';
           playBtn.classList.toggle('gt-btn--active', meta.playing);
         }
         const revBtn = document.getElementById('xr-rev');
         if (revBtn) revBtn.textContent = meta.direction === 1 ? '⇄ Fwd' : '⇄ Rev';
         const doAudio = meta.source === 'step' || meta.source === 'prime' || (meta.source === 'tick' && (meta.clock === 'beat' || meta.clock === 'prime'));
         render(doAudio, tVal, meta.source);
       }
     }) : null;

     function fallbackStep(dir) {
       render(true, Math.max(4, Math.min(200000, Math.round(currentT) + dir * 2)), 'step');
     }
     function fallbackPrime(dir) {
       let v = Math.round(currentT) + dir;
       if (dir > 0) {
         while (v <= 200000 && !isPrime(v)) v++;
         if (v > 200000) { v = 200000; while (v >= 5 && !isPrime(v)) v--; }
       } else {
         while (v >= 5 && !isPrime(v)) v--;
         if (v < 5) v = 5;
       }
       render(true, v, 'prime');
     }

     document.getElementById('xr-m2').onclick = () => engine ? engine.step(-1) : fallbackStep(-1);
     document.getElementById('xr-p2').onclick = () => engine ? engine.step(1) : fallbackStep(1);
     document.getElementById('xr-pp').onclick = () => engine ? engine.jumpPrime(-1) : fallbackPrime(-1);
     document.getElementById('xr-np').onclick = () => engine ? engine.jumpPrime(1) : fallbackPrime(1);
     document.getElementById('xr-play').onclick = () => engine && engine.togglePlay();
     document.getElementById('xr-rev').onclick = () => engine && engine.toggleDirection();
     document.getElementById('xr-speed').onchange = (e) => engine && engine.setSpeed(e.target.value);
     app.querySelectorAll('.gt-clock').forEach(b => b.onclick = () => {
       app.querySelectorAll('.gt-clock').forEach(x => x.classList.toggle('gt-btn--active', x === b));
       engine && engine.setClock(b.dataset.clock);
     });
     document.getElementById('xr-audio').onclick = (e) => {
       audioOn = !audioOn;
       e.target.textContent = audioOn ? '🔊 Audio' : '🔇 Audio';
       e.target.classList.toggle('gt-btn--active', audioOn);
       if (audioOn) render(true);
     };
     const stageBtn = document.getElementById('xr-stage');
     stageBtn.onclick = () => {
       const on = app.classList.toggle('gt-stage-mode');
       stageBtn.classList.toggle('gt-btn--active', on);
       render(false, currentT);
     };
     document.getElementById('xr-export').onclick = () => {
       const cv = document.getElementById('xr-ford');
       if (window.GeometorTimeEngine) {
         window.GeometorTimeEngine.exportCanvasPng(cv, 'geometor_crossroads_t' + Math.round(currentT) + '_qhd.png', 2560, 1440);
       }
     };
     const alphaSlider = document.getElementById('xr-alpha');
     alphaSlider.oninput = () => { fluxAlpha = parseFloat(alphaSlider.value); render(false, currentT); };
     inp.oninput = () => {
       const v = parseFloat(inp.value);
       if (Number.isFinite(v) && v >= 4) {
         if (engine) engine.setTime(v, { source: 'input' });
         else render(false, v, 'input');
       }
     };
     inp.onchange = () => {
       const raw = parseFloat(inp.value);
       const v = Number.isFinite(raw) ? Math.max(4, Math.min(200000, raw)) : currentT;
       if (engine) engine.setTime(v, { source: 'set' });
       else render(false, v, 'set');
     };
     app.querySelectorAll('.xr-pre').forEach(b => b.onclick = () => {
       const v = parseFloat(b.dataset.n);
       if (engine) engine.setTime(v, { source: 'prime' });
       else render(true, v, 'prime');
     });
     app.querySelectorAll('.xr-fmode').forEach(b => b.onclick = () => {
       fordMode = b.dataset.mode;
       app.querySelectorAll('.xr-fmode').forEach(x => x.classList.toggle('xr-active', x === b));
       render(false, currentT);
     });
     const fsBtn = document.getElementById('xr-fs');
     if (fsBtn) {
       fsBtn.onclick = () => {
         if (!document.fullscreenElement) app.requestFullscreen && app.requestFullscreen();
         else document.exitFullscreen && document.exitFullscreen();
       };
       document.addEventListener('fullscreenchange', () => {
         const active = document.fullscreenElement === app;
         fsBtn.textContent = active ? '⤫ Exit' : '⛶ Full';
         render(false, currentT);
       });
     }
     document.addEventListener('keydown', (ev) => {
       if (ev.target && /INPUT|SELECT|TEXTAREA/.test(ev.target.tagName)) return;
       if (!engine) return;
       if (ev.key === ' ') { ev.preventDefault(); engine.togglePlay(); }
       else if (ev.key === 'ArrowRight') engine.step(1);
       else if (ev.key === 'ArrowLeft') engine.step(-1);
       else if (ev.key === ']') engine.jumpPrime(1);
       else if (ev.key === '[') engine.jumpPrime(-1);
       else if (ev.key === 'r' || ev.key === 'R') engine.toggleDirection();
       else if (ev.key === 'p' || ev.key === 'P') stageBtn.click();
       else if (ev.key === 'h' || ev.key === 'H') app.classList.toggle('gt-hud-hidden');
       else if (ev.key === 'f' || ev.key === 'F') fsBtn.click();
       else if (ev.key === 'a' || ev.key === 'A') document.getElementById('xr-audio').click();
     });
     render(false, 113, 'init');
   }
   if (document.readyState === 'loading') {
     document.addEventListener('DOMContentLoaded', initCrossroads);
   } else {
     initCrossroads();
   }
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

5. Bridge 4 · The Ford Circle Rosetta Stone (``P.3 ↔ P.1–P.2 ↔ P.13``)
-----------------------------------------------------------------------

Lester Ford’s 1938 tangent circle packing turns both primality and fractional remainder flow into instant skyline geometry on :math:`[0, 1]`:

* **Prime Comb (** :math:`k/n` **):** For each slot :math:`1 \le k < n`, reduce :math:`k/n`. Fresh slots (:math:`\gcd(k, n) = 1`) bloom in emerald at height :math:`1/(2n^2)`; shared factors are **eclipsed vertically** by ancestor circles :math:`C(p/d)` strictly above them. Every slot blooms unbroken if and only if :math:`n` is prime (:math:`\varphi(n) = n - 1`).
* **Water Drops (** :math:`\delta_k(n)` **):** Every HPIM column shortfall :math:`\delta_k(n) = (n \bmod k)/k` equals the exact One Ring phase on :math:`[0, 1)` and perches on its own Ford circle :math:`C(\delta_k)`. Composite integers collapse returning drops onto :math:`C(0/1)`; primes keep every drop hovering strictly clear inside :math:`(0, 1)`.

.. image:: crossroads/bridge_04_ford_rosetta.png
   :alt: Bridge 4 — Ford Circle Rosetta Stone showing Prime Comb and Water Drops at n = 12 vs n = 13
   :width: 100%

6. Bridge 5 · Stone & Water: HPIM-ATG-3D Conservation (``P.13 ↔ P.1``)
----------------------------------------------------------------------

In Mac Baconai’s 9-page *HPIM-ATG-3D* treatise, continuous hyperbolic area :math:`A(t) = t\ln(t/4) - t + 4` (*Water*) and the symmetric divisor-lattice count :math:`L(t)` (*Stone*) satisfy an exact conservation law (**Page 8 identity**):

.. math::

   R(t) = A(t) - L(t)
   = \left[A(t) - 2\sum_{k=2}^{h}\left(\frac{t}{k} - k\right)\right]
   + 2\sum_{k=2}^{h} \delta_k(t) - (h - 1),
   \qquad \delta_k(t) = \frac{t}{k} - \left\lfloor \frac{t}{k} \right\rfloor.

Every dropped fractional shortfall :math:`\delta_k` that the integer Stone :math:`L(t)` discards is preserved verbatim inside the Water residual :math:`R(t)` as One Ring phase. Under the logarithmic flattening :math:`(u, v) = (\ln k, \ln m)`, every divisor hyperbola :math:`km = n` straightens into the parallel line :math:`u + v = \ln n`.

.. image:: crossroads/bridge_05_stone_water_hpim.png
   :alt: Bridge 5 — HPIM Stone L(t), Water residual R(t), and logarithmic flattening u + v = ln n
   :width: 100%

Exact Symbolic Stone & Water Shortfalls (:math:`n = 113`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. picture:: crossroads/hpim_stone_water_113.svg
   :alt: Exact symbolic HPIM Stone ceiling, Waterline, and shortfall segments at n = 113

.. note::

   **Interactive Companion & Primary Notebooks:** Explore Mac Baconai’s live 3D **Continuous Water Surface** simulator (*ATG / Stone & Water*) and **ATG Andrica 3D Simulation** inside :doc:`../studies/jagged_surface/index`, or download the :download:`29-page Research Notebook PDF (1.4 MB) <../studies/jagged_surface/ATG_Andrica___The_jagged_surface.pdf>` and the :download:`9-page HPIM-ATG-3D Treatise PDF (290 KB) <../studies/jagged_surface/HPIM-ATG-3D.pdf>`.

7. Bridge 6 · Hofstadter’s Butterfly on the Ford Baseline (``P.14 ↔ P.3 ↔ P.2``)
--------------------------------------------------------------------------------

At rational flux :math:`\alpha = 1/k`, Harper’s shifted Bloch potential :math:`2 - 2\cos(2\pi n/k) = 4\sin^2(\pi n/k)` is **algebraically identical** to Mac’s One Ring quadrance factor :math:`|1 - z_k(n)|^2`. Locking Hofstadter’s fractal spectrum (:doc:`P.14 <05-complex-lattices-and-spectral/03-hofstadter-butterfly/index>`) vertically over the Ford circle packing :math:`F_{12}` reveals how every forbidden gap and nested sub-butterfly centers on a Farey mediant :math:`(p + r)/(q + s)` born from mutually tangent circles :math:`|ps - qr| = 1`.

.. image:: 05-complex-lattices-and-spectral/03-hofstadter-butterfly/hofstadter_ford_plate.png
   :alt: Bridge 6 — Hofstadter's Butterfly aligned vertically over Ford Circle packing F12
   :width: 100%

8. Bridge 7 · The Balance of the Ring: Mertens–Ford–One Ring (``P.2 ↔ P.3 ↔ P.16``)
-------------------------------------------------------------------------------------

Wrapping every distinct :term:`Ford circle <ford-circle>` base point :math:`p/q \in \mathcal{F}_Q \setminus \{0\}` onto Mac Baconai’s Euler phase ring :math:`e^{2\pi i p/q}` turns the **Mertens function** :math:`M(Q) = \sum_{k=1}^{Q} \mu(k)` into an exact physical center-of-mass vector (:doc:`P.16 <05-complex-lattices-and-spectral/04-mertens-ford-ring/index>`). Staying balanced inside :math:`O(Q^{1/2 + \varepsilon})` is strictly equivalent to the **Riemann Hypothesis**.

.. image:: 05-complex-lattices-and-spectral/04-mertens-ford-ring/mertens_ford_ring_plate.png
   :alt: Bridge 7 — Mertens-Ford-One Ring Center of Mass inside the sqrt(Q) RH envelope
   :width: 100%

9. Bridge 8 · Stern–Brocot Tree & Poincaré Disk Farey Mandala (``P.3 ↔ P.15 ↔ P.14``)
-------------------------------------------------------------------------------------

Every Ford circle is a horocycle at a rational cusp of the upper half-plane :math:`\mathbb{H}^2`. Mapping the skyline through the symmetric Cayley transform folds all reduced fractions into a rose-window tessellation inside the **Poincaré disk** :math:`\mathbb{D}` (:doc:`P.15 <01-wave-and-circle-sieves/04-stern-brocot-poincare/index>`).

.. image:: 01-wave-and-circle-sieves/04-stern-brocot-poincare/stern_brocot_poincare_plate.png
   :alt: Bridge 8 — Stern-Brocot mediant tree paired with the Poincare disk Farey mandala
   :width: 100%

Exact Symbolic Mediant Tree (Depth 4)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. picture:: 01-wave-and-circle-sieves/04-stern-brocot-poincare/stern_brocot_d4.svg
   :alt: Exact symbolic Explorer SVG of the depth-4 Stern-Brocot mediant tree

10. Bridge 9 · Continued Fractions & Polar Spiral Arms (``P.3 ↔ P.15 ↔ P.17 ↔ P.18``)
--------------------------------------------------------------------------------------

The exact same **continued-fraction convergents** that organize Ford circles (:doc:`P.3 <01-wave-and-circle-sieves/03-ford-circles/index>`) and the Stern–Brocot tree (:doc:`P.15 <01-wave-and-circle-sieves/04-stern-brocot-poincare/index>`) sculpt prime galaxies in polar space:

* **Approximating** :math:`2\pi` **(** :doc:`P.17 <03-spirals-and-quadratics/04-polar-prime-galaxy/index>` **):** Plotting :math:`(p\cos p, p\sin p)` turns ``44/7`` into **20 prime arms** (plus 24 dark ghost corridors) and Zu Chongzhi’s ``710/113`` into **280 crystalline rays** (plus 430 ghost corridors).
* **Approximating** :math:`\varphi` **(** :doc:`P.18 <03-spirals-and-quadratics/05-vogel-golden-spiral/index>` **):** Vogel’s golden-angle sunflower packs seeds using :math:`[1;1,1,\dots]`, letting Fibonacci primes (:math:`13, 89, 233`) keep nearly every parastichy arm alive while composite Fibonacci counts (:math:`21, 34, 55, 144`) open dramatic shadow corridors.

.. image:: 03-spirals-and-quadratics/04-polar-prime-galaxy/polar_prime_galaxy_plate.png
   :alt: Bridge 9a — Polar Prime Galaxy across three scales revealing 44/7 and 710/113 arm families
   :width: 100%

.. image:: 03-spirals-and-quadratics/05-vogel-golden-spiral/vogel_golden_spiral_plate.png
   :alt: Bridge 9b — Vogel Golden-Angle Sunflower and Fibonacci parastichy survival ratios
   :width: 100%

.. tip::

   Launch the dedicated :doc:`Interactive Spiral Galaxy Observatory <03-spirals-and-quadratics/observatory>` to sweep continuously between :math:`\varphi`, :math:`1/(2\pi)`, :math:`\sqrt{2}`, :math:`7/44`, and :math:`113/710`.

11. Bridge 10 · Primorial Wheels & Modular Caustics (``P.1–P.2 ↔ P.17–P.20``)
------------------------------------------------------------------------------

The exact same modular residue sieving that carves dark **ghost corridors** into Polar Prime Galaxies (**P.17**) and Fibonacci sunflowers (**P.18**) appears stripped bare on **concentric Primorial Wheels** (:doc:`P.20 <02-parabolic-and-classical-sieves/03-primorial-wheel/index>`), while adding multiplication chords :math:`k \mapsto m\cdot k \pmod N` across Mac Baconai’s unit circle :math:`S^1` turns primality into crisp **caustic symmetry** (:doc:`P.19 <01-wave-and-circle-sieves/05-modular-cardioids/index>`).

.. image:: 02-parabolic-and-classical-sieves/03-primorial-wheel/primorial_wheel_plate.png
   :alt: Bridge 10a — Concentric Primorial Wheels (6, 30, 210) paired with Mertens third theorem decay
   :width: 100%

.. image:: 01-wave-and-circle-sieves/05-modular-cardioids/modular_cardioids_plate.png
   :alt: Bridge 10b — Modular cardioid, nephroid, and composite 114 fracture
   :width: 100%

Exact Symbolic :math:`P_2\# = 6` Hexagon
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. picture:: 02-parabolic-and-classical-sieves/03-primorial-wheel/primorial_wheel_6.svg
   :alt: Exact zero-float Explorer SVG of the P_2# = 6 Primorial Wheel

12. Bridge 11 · Apollonian Gasket & 3D Gaussian Ford Spheres (``P.3 ↔ P.11 ↔ P.21``)
-------------------------------------------------------------------------------------

Applying Descartes’ Circle Theorem to the unit Ford strip fills ``[0, 1] × [0, 1]`` with exact integer bends — every Ford circle :math:`C(p/q)` rises organically alongside interior non-Ford cavities, while lifting :math:`\mathbb{Q}` to :math:`\mathbb{Q}(i)` generates tangent **3D Ford spheres** over :math:`\mathbb{Z}[i]` (:doc:`P.21 <01-wave-and-circle-sieves/06-apollonian-ford-spheres/index>`).

.. image:: 01-wave-and-circle-sieves/06-apollonian-ford-spheres/apollonian_ford_plate.png
   :alt: Bridge 11 — Apollonian strip gasket and 3D Gaussian Ford spheres
   :width: 100%

.. picture:: 01-wave-and-circle-sieves/06-apollonian-ford-spheres/apollonian_ford_gasket.svg
   :alt: Exact zero-float Explorer SVG of the Apollonian-Ford strip gasket

13. Bridge 12 · Goldbach Twin One-Ring Mirror (``P.1 ↔ P.20 ↔ P.22``)
---------------------------------------------------------------------

Counter-propagating two copies of the One Ring pool (:math:`t` forward, :math:`2n - t` backward) maps **Goldbach partitions** :math:`2n = p + q` onto simultaneous double-silence chords, stratified mod :math:`6` by the same :math:`P_2\# = 6` primorial wheel symmetry (:doc:`P.22 <01-wave-and-circle-sieves/07-goldbach-mirror/index>`).

.. image:: 01-wave-and-circle-sieves/07-goldbach-mirror/goldbach_comet_plate.png
   :alt: Bridge 12 — Goldbach Comet and Twin One-Ring Mirror at 2n = 100
   :width: 100%

14. Bridge 13 · GUE Zeta Repulsion & Butterfly Spacings (``P.3 ↔ P.12 ↔ P.14 ↔ P.23``)
---------------------------------------------------------------------------------------

Unfolding the first **100** nontrivial Riemann zeta zeros exposes strong level repulsion :math:`P(0) = 0` matching the **GUE Wigner surmise**, placed beside the edge-clustered band-center spacings of Hofstadter’s Butterfly at prime flux :math:`q = 37` (:doc:`P.23 <05-complex-lattices-and-spectral/05-gue-spectral-repulsion/index>`).

.. image:: 05-complex-lattices-and-spectral/05-gue-spectral-repulsion/gue_butterfly_plate.png
   :alt: Bridge 13 — GUE zeta-zero spacing histogram vs Hofstadter q=37 band spacings
   :width: 100%

15. Executable Python Bridge (``geometor.primes``)
--------------------------------------------------

.. code-block:: python

   from geometor.primes import (
       build_hpim_stone_water_model,
       build_hyperbola_triad_model,
       build_stern_brocot_model,
       build_ulam_spiral_model,
       divisor_hyperbola_pairs,
       farey_exponential_sum,
       fibonacci_parastichy_survival,
       ford_prime_comb,
       ford_water_drops,
       franel_discrepancy,
       hofstadter_ford_gap_triples,
       hpim_page8_residual_identity,
       inspect_integer_across_worlds,
       mertens_M,
       pi_convergent_arm_families,
       redheffer_matrix,
   )

   print(pi_convergent_arm_families(6)[5]["arms"])        # 710 (turns=113, 280 prime arms)
   print(fibonacci_parastichy_survival(11)[-1])           # F_13=233, 232 prime arms (99.6%)
   ulam_7 = build_ulam_spiral_model(49)                   # exact symbolic Z^2, zero floats
   print(mertens_M(12), int(redheffer_matrix(12).det()))  # -2, -2
   print(round(farey_exponential_sum(25).real, 6))        # == M(25)
   print(divisor_hyperbola_pairs(6251))                   # [(7, 893), (19, 329), (47, 133)]
   print(round(franel_discrepancy(20), 4))                # Franel-Landau Farey discrepancy
   print(hpim_page8_residual_identity(113))               # Stone/Water conservation (< 1e-12)
   print(len(ford_prime_comb(13)))                        # 12 fresh unbroken Ford slots
   print(ford_water_drops(12)[0])                         # k=2 -> delta=0 (collapse onto C(0/1))
   print(hofstadter_ford_gap_triples(5)[:3])              # Farey/Ford tangent triples
   sb_4 = build_stern_brocot_model(4)                     # exact symbolic Q^2, zero floats
