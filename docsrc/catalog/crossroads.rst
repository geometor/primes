:kicker: Unified Observatory · P.1–P.14 · Six Structural Bridges
:description: Explore a single integer simultaneously across all 14 geometric prime models, with an interactive Ford Circle Rosetta lens (Prime Comb, Water Drops, Butterfly/Quadrance), river-teeth Web Audio sonification, and six archival bridge plates.
:card_image: catalog/crossroads/bridge_04_ford_rosetta.png

Crossroads: How All 14 Prime Models Intersect
=============================================

*We learn when we dwell.* Across five geometric families (**P.1–P.14**), the same arithmetic events reappear in different clothes: a silent beat in Mac Baconai’s circular pool is an unbroken **Ford Prime Comb** on :math:`[0, 1]`, an untouched abscissa on Matiyasevich–Stechkin’s parabola, a **volume plateau** :math:`J(p) = 0` in HPIM-ATG-3D, a point inside one revolution on Sacks’s spiral, a resonance of Harper’s potential inside Hofstadter’s butterfly, and a constructive spike in Riemann’s zeta-zero harmonics.

1. Interactive Observatory: One Integer Across All 14 Worlds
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
       #crossroads-app button, #crossroads-app input[type="number"] {
         background: var(--xr-bg) !important; color: var(--xr-ink) !important; border: 1px solid var(--xr-border) !important;
         border-radius: 6px; padding: 5px 9px; font-size: 12.5px; cursor: pointer;
       }
       #crossroads-app button:hover { border-color: var(--xr-teal) !important; }
       #crossroads-app button.xr-active { background: var(--xr-teal) !important; color: #0c1218 !important; border-color: var(--xr-teal) !important; font-weight: 600; }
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

     <div class="xr-bar">
       <label>n = <input id="xr-n" type="number" min="4" max="200000" value="113"></label>
       <button id="xr-m2">−2</button>
       <button id="xr-p2">+2</button>
       <button id="xr-pp">Prev Prime</button>
       <button id="xr-np">Next Prime</button>
       <button id="xr-play">▶ Play</button>
       <button id="xr-audio">🔇 River Audio</button>
       <button id="xr-fs" style="margin-left:auto;" title="Toggle fullscreen observatory">⛶ Fullscreen</button>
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
       <div class="xr-box xr-wide">
         <div class="xr-bar" style="justify-content:space-between;margin-bottom:4px;">
           <h4 style="margin:0;">Ford Circle Rosetta Lens (P.3 · P.1–P.2 · P.13 · P.14)</h4>
           <div class="xr-bar" style="margin:0;">
             <button class="xr-fmode xr-active" data-mode="comb">Prime Comb (k/n)</button>
             <button class="xr-fmode" data-mode="drops">Water Drops (δ_k)</button>
             <button class="xr-fmode" data-mode="butterfly">Butterfly &amp; 4sin²</button>
           </div>
         </div>
         <div id="xr-ford-info" class="xr-kv xr-muted"></div>
         <canvas id="xr-ford" width="760" height="250"></canvas>
       </div>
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
         <h4>III · ATG &amp; HPIM Stone–Water (P.13)</h4>
         <div id="xr-f3"></div>
         <canvas id="xr-jag" width="340" height="185"></canvas>
       </div>
       <div class="xr-box">
         <h4>IV · Complex &amp; Spectral Dual (P.11 · P.12 · P.14)</h4>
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

     let fordMode = 'comb';
     function drawFordLens(n, isP, pairs) {
       const cv = document.getElementById('xr-ford');
       const ctx = cv.getContext('2d');
       const st = getComputedStyle(app);
       const W = cv.width, H = cv.height;
       ctx.clearRect(0, 0, W, H);
       const Q = Math.min(n, 20);
       const g = drawFordSkyline(ctx, W, H, Q, st);
       const info = document.getElementById('xr-ford-info');
       const emerald = st.getPropertyValue('--xr-emerald');
       const rose = st.getPropertyValue('--xr-rose');
       const teal = st.getPropertyValue('--xr-teal');
       const gold = st.getPropertyValue('--xr-gold');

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
         for (let k = 2; k <= maxK; k++) {
           const rem = n % k;
           if (rem === 0) continue;
           const gg = gcd(rem, k), q = k / gg, dx = rem / k, dr = 1 / (2 * q * q);
           const yTop = Math.min(2 * dr, 0.27);
           ctx.strokeStyle = teal; ctx.lineWidth = 0.8;
           ctx.beginPath(); ctx.moveTo(g.X(dx), g.Y(0)); ctx.lineTo(g.X(dx), g.Y(yTop)); ctx.stroke();
           ctx.fillStyle = teal;
           ctx.beginPath(); ctx.arc(g.X(dx), g.Y(yTop), 3.5, 0, Math.PI * 2); ctx.fill();
         }
         let allZeros = 0;
         for (let k = 2; k < n; k++) if (n % k === 0) allZeros++;
         if (allZeros > 0) {
           ctx.fillStyle = rose;
           ctx.beginPath(); ctx.arc(g.X(0), g.Y(0.02), 8.5, 0, Math.PI * 2); ctx.fill();
           ctx.font = 'bold 11px system-ui';
           ctx.fillText(allZeros + ' return' + (allZeros > 1 ? 's' : '') + ' on C(0/1)', g.X(0) + 14, g.Y(0.02) + 4);
         } else {
           ctx.strokeStyle = emerald; ctx.lineWidth = 2;
           ctx.beginPath(); ctx.arc(g.X(0), g.Y(0), 6, 0, Math.PI * 2); ctx.stroke();
           ctx.fillStyle = emerald; ctx.font = 'bold 11px system-ui';
           ctx.fillText('0 drops hit C(0/1) — silent!', g.X(0) + 12, g.Y(0.04));
         }
         info.innerHTML = '<b>Water Drops δ_k(' + n + ') = (n mod k)/k:</b> ' +
           (allZeros === 0 ? '<b style="color:' + emerald + '">0 returns</b> — every remainder hovers inside (0, 1)!' :
            '<b style="color:' + rose + '">' + allZeros + ' wave(s) collapse onto C(0/1)</b> (composite returns).');
       } else {
         ctx.strokeStyle = gold; ctx.lineWidth = 1.65;
         ctx.beginPath();
         const steps = 420;
         for (let i = 0; i <= steps; i++) {
           const a = i / steps;
           const v = 4 * Math.sin(Math.PI * Math.min(n, 24) * a) ** 2;
           const y = (v / 4) * 0.26;
           if (i === 0) ctx.moveTo(g.X(a), g.Y(y)); else ctx.lineTo(g.X(a), g.Y(y));
         }
         ctx.stroke();
         [[1/5,'1/5'],[1/4,'1/4'],[1/3,'1/3'],[2/5,'2/5'],[1/2,'1/2'],[3/5,'3/5'],[2/3,'2/3'],[3/4,'3/4'],[4/5,'4/5']].forEach(([v,lbl]) => {
           ctx.strokeStyle = gold; ctx.setLineDash([3, 3]); ctx.lineWidth = 0.8;
           ctx.beginPath(); ctx.moveTo(g.X(v), g.padT); ctx.lineTo(g.X(v), g.Y(0)); ctx.stroke();
           ctx.setLineDash([]);
           ctx.fillStyle = gold; ctx.font = 'bold 10px system-ui'; ctx.textAlign = 'center';
           ctx.fillText(lbl, g.X(v), g.padT - 5);
         });
         ctx.textAlign = 'left';
         const nDisp = Math.min(n, 24);
         info.innerHTML = '<b>Harper / One Ring Quadrance:</b> 2 − 2cos(2π·' + nDisp + '·α) = 4sin²(π·' + nDisp + '·α) overlaid on Farey/Ford tangency lines |ps − qr| = 1.';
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
       const L_n = hpimStone(n), A_n = hpimArea(n), R_n = A_n - L_n, J_n = L_n - hpimStone(n - 1);
       document.getElementById('xr-f3').innerHTML =
         '<div class="xr-kv"><b>Integer ruler (P.13):</b> h = ' + h + ', H = ' + bigH + ', tip R = (' + h + ', ' + bigH + ', ' + (h * bigH) + ')</div>' +
         '<div class="xr-kv"><b>HPIM Stone/Water:</b> L = ' + L_n + ' · R = ' + R_n.toFixed(2) + ' · J = ' + J_n + (J_n === 0 ? ' (plateau!)' : '') + '</div>' +
         '<div class="xr-kv"><b>Odd jagged (' + (n % 2 ? n : n - 1) + '):</b> D = ' + (jg.D ?? '—') + ' · T = ' + (jg.T ?? '—') + ' · R = ' + (jg.R ?? '—') + ' · odd hits = ' + oddPairs.length + '</div>';
       drawFordLens(n, isP, pairs);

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
     app.querySelectorAll('.xr-fmode').forEach(b => b.onclick = () => {
       fordMode = b.dataset.mode;
       app.querySelectorAll('.xr-fmode').forEach(x => x.classList.toggle('xr-active', x === b));
       render(false);
     });
     const fsBtn = document.getElementById('xr-fs');
     if (fsBtn) {
       fsBtn.onclick = () => {
         if (!document.fullscreenElement) {
           app.requestFullscreen && app.requestFullscreen();
         } else {
           document.exitFullscreen && document.exitFullscreen();
         }
       };
       document.addEventListener('fullscreenchange', () => {
         const active = document.fullscreenElement === app;
         fsBtn.textContent = active ? '⤫ Exit Fullscreen' : '⛶ Fullscreen';
         render(false);
       });
     }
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

8. Executable Python Bridge (``geometor.primes``)
-------------------------------------------------

.. code-block:: python

   from geometor.primes import (
       build_hpim_stone_water_model,
       build_hyperbola_triad_model,
       divisor_hyperbola_pairs,
       ford_prime_comb,
       ford_water_drops,
       franel_discrepancy,
       hofstadter_ford_gap_triples,
       hpim_page8_residual_identity,
       inspect_integer_across_worlds,
   )

   print(divisor_hyperbola_pairs(6251))         # [(7, 893), (19, 329), (47, 133)]
   print(round(franel_discrepancy(20), 4))      # Franel-Landau Farey discrepancy
   print(hpim_page8_residual_identity(113))     # Stone/Water conservation (< 1e-12 error)
   print(len(ford_prime_comb(13)))              # 12 fresh unbroken Ford slots
   print(ford_water_drops(12)[0])               # k=2 -> delta=0 (collapse onto C(0/1))
   print(hofstadter_ford_gap_triples(5)[:3])    # Farey/Ford tangent triples
   ledger = inspect_integer_across_worlds(121)  # roof_collapses_to_point == True
   triad_12 = build_hyperbola_triad_model(12)   # exact symbolic Model, zero floats
   sw_113 = build_hpim_stone_water_model(113)   # exact symbolic Stone-Water Model
