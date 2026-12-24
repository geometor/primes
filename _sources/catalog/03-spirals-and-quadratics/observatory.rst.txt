:kicker: Interactive Observatory · Family 03 · Five Spiral Worlds
:description: Interactive Dark Observatory for Polar Prime Galaxies (p, p), Vogel Golden-Angle Sunflowers with live Turn-Angle Sweep, Sacks Archimedean, Ulam Square, and Klauber Triangle spirals with Master Time Engine, residue colorizers, and QHD export.
:card_image: catalog/03-spirals-and-quadratics/04-polar-prime-galaxy/polar_prime_galaxy_plate.png

Interactive Spiral Galaxy Observatory
=====================================

Dwell across all five spiral embeddings of the integers—**Polar Galaxy** (:math:`(p, p)`), **Vogel Sunflower** (with live divergence-angle sweep across :math:`\varphi`, :math:`1/(2\pi)`, :math:`\sqrt{2}`, :math:`7/44`, and :math:`113/710`), **Sacks Archimedean**, **Ulam Square**, and **Klauber Triangle**—powered by the shared **Master Time Engine**, residue colorizers, Euler :math:`n^2+n+41` overlays, Presentation Stage Mode, and ``2560×1440`` QHD frame export.

.. raw:: html

   <div id="spiral-app" class="sp-app">
     <style>
       #spiral-app {
         --sp-bg: #0b0f14;
         --sp-panel: #121821;
         --sp-card: #0e131b;
         --sp-ink: #ece7dc;
         --sp-muted: #a8b4c6;
         --sp-border: #2c3646;
         --sp-gold: #f0be59;
         --sp-teal: #38bdf8;
         --sp-emerald: #4ade80;
         --sp-rose: #fb7185;
         background: var(--sp-panel);
         border: 1px solid var(--sp-border);
         border-radius: 12px;
         padding: 14px;
         width: 100%;
         max-width: min(70rem, 100%);
         margin: 1.4rem auto 2rem auto;
         box-sizing: border-box;
         color: var(--sp-ink);
         font-family: system-ui, -apple-system, sans-serif;
         font-size: 13px;
       }
       #spiral-app:fullscreen,
       #spiral-app:-webkit-full-screen {
         width: 100vw;
         height: 100vh;
         max-width: none !important;
         margin: 0 !important;
         border-radius: 0;
         overflow: auto;
         padding: 18px 24px;
       }
       #spiral-app:fullscreen #sp-canvas,
       #spiral-app:-webkit-full-screen #sp-canvas {
         height: 68vh;
       }
       #spiral-app .sp-bar {
         display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 9px;
       }
       #spiral-app button:not(.gt-btn--active):not(.sp-active),
       #spiral-app input[type="number"],
       #spiral-app select {
         background: var(--sp-bg) !important; color: var(--sp-ink) !important; border: 1px solid var(--sp-border) !important;
         border-radius: 6px; padding: 5px 9px; font-size: 12.2px; cursor: pointer;
       }
       #spiral-app button:hover { border-color: var(--sp-teal) !important; }
       #spiral-app button.sp-active,
       #spiral-app button.gt-btn--active {
         background: var(--sp-teal) !important; color: #0b0f14 !important; border-color: var(--sp-teal) !important; font-weight: 700 !important;
       }
       #spiral-app button.gt-btn--gold.gt-btn--active {
         background: var(--sp-gold) !important; color: #0b0f14 !important; border-color: var(--sp-gold) !important;
       }
       #spiral-app input[type="number"] { width: 92px; cursor: text; font-weight: 600; }
       #spiral-app .sp-chip {
         display: inline-flex; align-items: center; gap: 5px;
         padding: 3px 8px; border-radius: 6px; background: var(--sp-card); border: 1px solid var(--sp-border);
         color: var(--sp-muted); font-size: 12px; cursor: pointer;
       }
       #spiral-app .sp-readout {
         background: var(--sp-card); border: 1px solid var(--sp-border); border-radius: 8px;
         padding: 7px 11px; margin-bottom: 8px; color: var(--sp-muted); font-size: 12.2px; line-height: 1.45;
       }
       #spiral-app .sp-readout b { color: var(--sp-ink); }
       #spiral-app canvas {
         width: 100%; height: 540px; display: block; border-radius: 8px;
         background: #080b10; border: 1px solid var(--sp-border);
       }
       #spiral-app .sp-angle-box {
         display: none; flex-direction: column; gap: 6px;
         background: var(--sp-card); border: 1px solid var(--sp-border); border-radius: 8px;
         padding: 8px 11px; margin-bottom: 8px;
       }
       #spiral-app.gt-stage-mode #sp-canvas {
         height: min(72vh, 720px) !important;
       }
       #spiral-app .sp-mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; color: var(--sp-gold); }
       #spiral-app .sp-badge {
         display: inline-block; padding: 2px 8px; border-radius: 999px; font-weight: 700; font-size: 11.5px;
       }
       #spiral-app .sp-prime { background: rgba(74,222,128,0.18); color: var(--sp-emerald); border: 1px solid var(--sp-emerald); }
       #spiral-app .sp-comp { background: rgba(251,113,133,0.16); color: var(--sp-rose); border: 1px solid var(--sp-rose); }
     </style>

     <div class="gt-timebar" id="sp-timebar">
       <div class="gt-clock-tabs" title="Select temporal clock">
         <button type="button" class="gt-btn gt-clock gt-btn--active" data-clock="beat">Beat</button>
         <button type="button" class="gt-btn gt-clock" data-clock="flow">Flow</button>
         <button type="button" class="gt-btn gt-clock" data-clock="prime">Prime</button>
         <button type="button" class="gt-btn gt-clock" data-clock="root">√t</button>
       </div>
       <div class="gt-timebar-sep"></div>
       <div class="gt-timebar-group">
         <button type="button" class="gt-btn" id="sp-rev" title="Reverse time direction (R)">⇄ Fwd</button>
         <button type="button" class="gt-btn" id="sp-m2" title="Step back (←)">◀</button>
         <button type="button" class="gt-btn" id="sp-play" title="Play / Pause (Space)">▶ Play</button>
         <button type="button" class="gt-btn" id="sp-p2" title="Step forward (→)">▶|</button>
         <select id="sp-speed" class="gt-select" title="Playback speed">
           <option value="0.25">0.25×</option>
           <option value="0.5">0.5×</option>
           <option value="1" selected>1×</option>
           <option value="3">3×</option>
           <option value="10">10×</option>
         </select>
       </div>
       <span class="gt-time-readout" id="sp-t-readout">t = 113</span>
       <div class="gt-timebar-sep"></div>
       <div class="gt-timebar-group">
         <button type="button" class="gt-btn gt-btn--gold" id="sp-stage" title="Presentation Stage Mode (P)">◈ Stage</button>
         <button type="button" class="gt-btn" id="sp-export" title="Export 2560×1440 QHD PNG frame">📸 QHD</button>
         <button type="button" class="gt-btn" id="sp-fs" title="Toggle fullscreen (F)">⛶ Full</button>
       </div>
     </div>

     <div class="sp-bar">
       <button type="button" class="sp-mode sp-active" data-mode="polar">Polar Galaxy (p, p)</button>
       <button type="button" class="sp-mode" data-mode="vogel">Vogel Sunflower</button>
       <button type="button" class="sp-mode" data-mode="sacks">Sacks Archimedean</button>
       <button type="button" class="sp-mode" data-mode="ulam">Ulam Square</button>
       <button type="button" class="sp-mode" data-mode="klauber">Klauber Triangle</button>
       <span id="sp-status"></span>
     </div>

     <div class="sp-bar">
       <label>t = <input id="sp-n" type="number" min="4" max="100000" step="1" value="113"></label>
       <button type="button" id="sp-pp" title="Previous prime ([)">Prev Prime</button>
       <button type="button" id="sp-np" title="Next prime (])">Next Prime</button>
       <label class="sp-chip">Limit N = <input id="sp-zoom" type="range" min="200" max="100000" step="100" value="12000" style="width:150px;accent-color:#38bdf8;"> <span id="sp-zoom-lbl" class="sp-mono">12,000</span></label>
       <select id="sp-color" title="Residue colorizer">
         <option value="gold">Plain Gold</option>
         <option value="6">mod 6</option>
         <option value="44" selected>mod 44 (44/7)</option>
         <option value="55">mod 55 (F₁₀)</option>
         <option value="89">mod 89 (F₁₁)</option>
         <option value="113">mod 113 (710/113)</option>
       </select>
       <label class="sp-chip"><input id="sp-dust" type="checkbox" checked> Composites Dust</label>
       <label class="sp-chip"><input id="sp-euler" type="checkbox"> Euler n²+n+41</label>
     </div>

     <div class="sp-angle-box" id="sp-angle-box">
       <div class="sp-bar" style="margin:0;">
         <span style="color:var(--sp-muted);font-size:12px;">Divergence turn fraction θ/(2π) =</span>
         <input id="sp-turn" type="range" min="0" max="1" step="0.0001" value="0.3820" style="flex:1;min-width:180px;accent-color:#f0be59;">
         <span id="sp-turn-lbl" class="sp-mono">0.38197 (137.508°)</span>
       </div>
       <div class="sp-bar" style="margin:0;">
         <button type="button" class="sp-preset" data-turn="0.381966">φ (Golden 0.38197)</button>
         <button type="button" class="sp-preset" data-turn="0.159155">1/(2π) (0.15915)</button>
         <button type="button" class="sp-preset" data-turn="0.414214">√2 (0.41421)</button>
         <button type="button" class="sp-preset" data-turn="0.159091">7/44 (0.15909)</button>
         <button type="button" class="sp-preset" data-turn="0.159155">113/710 (0.15915)</button>
         <button type="button" class="sp-preset" data-turn="0.166667">1/6 (0.16667)</button>
       </div>
     </div>

     <div class="sp-readout" id="sp-readout"></div>
     <canvas id="sp-canvas" width="960" height="580"></canvas>
   </div>

   <script>
   function initSpiralObservatory() {
     const app = document.getElementById('spiral-app');
     if (!app) return;
     const canvas = document.getElementById('sp-canvas');
     const ctx = canvas.getContext('2d');
     const inp = document.getElementById('sp-n');
     const zoomSlider = document.getElementById('sp-zoom');
     const zoomLbl = document.getElementById('sp-zoom-lbl');
     const colorSel = document.getElementById('sp-color');
     const dustChk = document.getElementById('sp-dust');
     const eulerChk = document.getElementById('sp-euler');
     const angleBox = document.getElementById('sp-angle-box');
     const turnSlider = document.getElementById('sp-turn');
     const turnLbl = document.getElementById('sp-turn-lbl');
     const readout = document.getElementById('sp-readout');
     const statusEl = document.getElementById('sp-status');

     const MAX_LIMIT = 100000;
     const isPrimeArr = new Uint8Array(MAX_LIMIT + 1);
     isPrimeArr.fill(1);
     isPrimeArr[0] = 0; isPrimeArr[1] = 0;
     for (let i = 2; i * i <= MAX_LIMIT; i++) {
       if (isPrimeArr[i]) {
         for (let j = i * i; j <= MAX_LIMIT; j += i) isPrimeArr[j] = 0;
       }
     }
     const primesList = [];
     for (let i = 2; i <= MAX_LIMIT; i++) if (isPrimeArr[i]) primesList.push(i);

     const eulerSet = new Set();
     for (let k = 0; k <= 320; k++) {
       const v = k * k + k + 41;
       if (v <= MAX_LIMIT) eulerSet.add(v);
     }

     let mode = 'polar';
     let currentT = 113;
     let limitN = 12000;
     let turnFrac = 2 - (1 + Math.sqrt(5)) / 2; // 0.38196601...

     function isPrime(n) {
       const k = Math.floor(n);
       return k >= 2 && k <= MAX_LIMIT ? isPrimeArr[k] === 1 : false;
     }
     function gcd(a, b) {
       a = Math.abs(a); b = Math.abs(b);
       while (b) { const t = a % b; a = b; b = t; }
       return a;
     }
     function colorFor(n) {
       if (eulerChk.checked && eulerSet.has(n)) return '#fb7185';
       const cm = colorSel.value;
       if (cm === 'gold') return '#f0be59';
       const m = parseInt(cm, 10);
       const hue = ((n % m) / m) * 320 + 20;
       return 'hsl(' + hue.toFixed(0) + ', 82%, 64%)';
     }
     function ulamXY(n) {
       if (n <= 1) return [0, 0];
       const l = Math.ceil((Math.sqrt(n) - 1) / 2);
       const s = 2 * l, mx = (2 * l + 1) * (2 * l + 1);
       let d = mx - n;
       if (d < s) return [l - d, -l]; d -= s;
       if (d < s) return [-l, -l + d]; d -= s;
       if (d < s) return [-l + d, l]; d -= s;
       return [l, l - d];
     }
     function klauberXY(n) {
       const r = Math.floor(Math.sqrt(n - 1)) + 1;
       const c = n - (r * r - r + 1);
       return [c, r];
     }

     function draw(tOverride, source) {
       if (tOverride !== undefined) currentT = Math.max(4, Math.min(MAX_LIMIT, tOverride));
       const n = Math.round(currentT);
       if (tOverride !== undefined && source !== 'input') {
         inp.value = (engine && (engine.clock === 'flow' || engine.clock === 'root')) ? currentT.toFixed(2) : String(n);
       }
       document.getElementById('sp-t-readout').textContent = (engine && (engine.clock === 'flow' || engine.clock === 'root'))
         ? ('t = ' + currentT.toFixed(2)) : ('t = ' + n);
       const primeFlag = isPrime(n);
       statusEl.innerHTML = primeFlag
         ? '<span class="sp-badge sp-prime">PRIME</span>'
         : '<span class="sp-badge sp-comp">COMPOSITE</span>';

       angleBox.style.display = mode === 'vogel' ? 'flex' : 'none';
       zoomLbl.textContent = limitN.toLocaleString();
       turnLbl.textContent = turnFrac.toFixed(5) + ' (' + (turnFrac * 360).toFixed(3) + '°)';

       const W = canvas.width, H = canvas.height;
       const cx = W / 2, cy = H / 2;
       ctx.fillStyle = '#080b10';
       ctx.fillRect(0, 0, W, H);

       const showDust = dustChk.checked;
       let beacon = null;
       let desc = '';

       if (mode === 'polar') {
         const effN = Math.max(200, limitN);
         const scale = (Math.min(W, H) * 0.45) / effN;
         const ptSz = effN > 40000 ? 1.15 : (effN > 10000 ? 1.8 : 3.0);
         if (showDust && effN <= 10000) {
           ctx.fillStyle = 'rgba(86,104,130,0.22)';
           for (let k = 1; k <= effN; k++) {
             if (isPrimeArr[k]) continue;
             ctx.fillRect(cx + k * Math.cos(k) * scale, cy - k * Math.sin(k) * scale, 1.3, 1.3);
           }
         }
         for (let i = 0; i < primesList.length; i++) {
           const p = primesList[i];
           if (p > effN) break;
           const x = cx + p * Math.cos(p) * scale;
           const y = cy - p * Math.sin(p) * scale;
           ctx.fillStyle = colorFor(p);
           if (ptSz <= 2.0) ctx.fillRect(x - ptSz * 0.5, y - ptSz * 0.5, ptSz, ptSz);
           else { ctx.beginPath(); ctx.arc(x, y, ptSz * 0.55, 0, Math.PI * 2); ctx.fill(); }
         }
         if (n <= effN) beacon = [cx + n * Math.cos(n) * scale, cy - n * Math.sin(n) * scale];
         const fam = effN >= 25000 ? '710/113 (280 prime arms vs. 430 ghost)' : (effN >= 1500 ? '44/7 (20 prime arms vs. 24 ghost)' : '6/1 & 19/3 emergent arms');
         desc = '<b>Polar Prime Galaxy (p cos p, p sin p):</b> N = <b>' + effN.toLocaleString() +
           '</b> · Active 2π convergent: <b>' + fam + '</b> · n mod 44 = <b>' + (n % 44) +
           (gcd(n, 44) === 1 ? ' (prime arm)' : ' (ghost arm)') + '</b> · n mod 710 = <b>' + (n % 710) + '</b>.';
       } else if (mode === 'vogel') {
         const effN = Math.min(limitN, 20000);
         const angle = 2 * Math.PI * turnFrac;
         const scale = (Math.min(W, H) * 0.45) / Math.sqrt(effN);
         const ptSz = effN > 8000 ? 1.7 : (effN > 2500 ? 2.5 : 3.4);
         if (showDust) {
           ctx.fillStyle = 'rgba(86,104,130,0.28)';
           for (let k = 1; k <= effN; k++) {
             if (isPrimeArr[k]) continue;
             const r = Math.sqrt(k) * scale, th = k * angle;
             ctx.fillRect(cx + r * Math.cos(th), cy - r * Math.sin(th), 1.4, 1.4);
           }
         }
         for (let i = 0; i < primesList.length; i++) {
           const p = primesList[i];
           if (p > effN) break;
           const r = Math.sqrt(p) * scale, th = p * angle;
           ctx.fillStyle = colorFor(p);
           ctx.beginPath(); ctx.arc(cx + r * Math.cos(th), cy - r * Math.sin(th), ptSz * 0.58, 0, Math.PI * 2); ctx.fill();
         }
         if (n <= effN) {
           const r = Math.sqrt(n) * scale, th = n * angle;
           beacon = [cx + r * Math.cos(th), cy - r * Math.sin(th)];
         }
         desc = '<b>Vogel Phyllotaxis Spiral (r = √n, θ = 2π·n·' + turnFrac.toFixed(5) + '):</b> N = <b>' + effN.toLocaleString() +
           '</b> · Switch to <b>Flow</b> or drag the Turn slider to watch Fibonacci parastichy arms snap into rational spokes.';
       } else if (mode === 'sacks') {
         const effN = Math.min(limitN, 25000);
         const maxR = Math.sqrt(effN);
         const scale = (Math.min(W, H) * 0.45) / maxR;
         // Square ray & Andrica turn ring around floor(sqrt(n))
         ctx.strokeStyle = 'rgba(240,190,89,0.35)';
         ctx.setLineDash([4, 4]);
         ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + maxR * scale, cy); ctx.stroke();
         ctx.setLineDash([]);
         const h = Math.floor(Math.sqrt(n));
         ctx.strokeStyle = 'rgba(56,189,248,0.45)';
         ctx.beginPath(); ctx.arc(cx, cy, Math.min(maxR, h) * scale, 0, Math.PI * 2); ctx.stroke();
         ctx.beginPath(); ctx.arc(cx, cy, Math.min(maxR, h + 1) * scale, 0, Math.PI * 2); ctx.stroke();

         if (showDust && effN <= 8000) {
           ctx.fillStyle = 'rgba(86,104,130,0.25)';
           for (let k = 1; k <= effN; k++) {
             if (isPrimeArr[k]) continue;
             const r = Math.sqrt(k), th = 2 * Math.PI * r;
             ctx.fillRect(cx + r * scale * Math.cos(th), cy - r * scale * Math.sin(th), 1.3, 1.3);
           }
         }
         const ptSz = effN > 10000 ? 1.8 : 2.9;
         for (let i = 0; i < primesList.length; i++) {
           const p = primesList[i];
           if (p > effN) break;
           const r = Math.sqrt(p), th = 2 * Math.PI * r;
           ctx.fillStyle = colorFor(p);
           ctx.beginPath(); ctx.arc(cx + r * scale * Math.cos(th), cy - r * scale * Math.sin(th), ptSz * 0.55, 0, Math.PI * 2); ctx.fill();
         }
         if (n <= effN) {
           const r = Math.sqrt(n), th = 2 * Math.PI * r;
           beacon = [cx + r * scale * Math.cos(th), cy - r * scale * Math.sin(th)];
         }
         desc = '<b>Sacks Archimedean Spiral (√n, 2π√n):</b> N = <b>' + effN.toLocaleString() +
           '</b> · Active Andrica square bracket: <b>[' + (h * h) + ', ' + ((h + 1) * (h + 1)) + ']</b> (one revolution = Δ√n = 1).';
       } else if (mode === 'ulam') {
         const effN = Math.min(limitN, 22500);
         const half = Math.ceil((Math.sqrt(effN) - 1) / 2) + 1;
         const step = (Math.min(W, H) * 0.90) / (2 * half + 1);
         if (showDust && effN <= 6500) {
           ctx.fillStyle = 'rgba(86,104,130,0.22)';
           for (let k = 1; k <= effN; k++) {
             if (isPrimeArr[k]) continue;
             const [ux, uy] = ulamXY(k);
             ctx.fillRect(cx + ux * step - 0.8, cy - uy * step - 0.8, 1.6, 1.6);
           }
         }
         const sz = Math.max(1.5, Math.min(6.0, step * 0.72));
         for (let i = 0; i < primesList.length; i++) {
           const p = primesList[i];
           if (p > effN) break;
           const [ux, uy] = ulamXY(p);
           ctx.fillStyle = colorFor(p);
           ctx.fillRect(cx + ux * step - sz * 0.5, cy - uy * step - sz * 0.5, sz, sz);
         }
         if (n <= effN) {
           const [ux, uy] = ulamXY(n);
           beacon = [cx + ux * step, cy - uy * step];
         }
         desc = '<b>Ulam Square Spiral (Z²):</b> N = <b>' + effN.toLocaleString() +
           '</b> · Diagonal striations encode prime-rich quadratics 4n²+bn+c; toggle <b>Euler n²+n+41</b> to trace the classic golden streak.';
       } else {
         const effN = Math.min(limitN, 12000);
         const rows = Math.floor(Math.sqrt(effN - 1)) + 1;
         const dy = (H * 0.88) / rows;
         const dx = (W * 0.90) / (2 * rows);
         const topY = H * 0.06;
         if (showDust && effN <= 4500) {
           ctx.fillStyle = 'rgba(86,104,130,0.20)';
           for (let k = 1; k <= effN; k++) {
             if (isPrimeArr[k]) continue;
             const [kc, kr] = klauberXY(k);
             ctx.fillRect(cx + kc * dx - 0.8, topY + (kr - 1) * dy - 0.8, 1.6, 1.6);
           }
         }
         ctx.strokeStyle = 'rgba(240,190,89,0.25)';
         ctx.beginPath(); ctx.moveTo(cx, topY); ctx.lineTo(cx, topY + rows * dy); ctx.stroke();
         const sz = Math.max(1.6, Math.min(5.5, Math.min(dx, dy) * 0.72));
         for (let i = 0; i < primesList.length; i++) {
           const p = primesList[i];
           if (p > effN) break;
           const [kc, kr] = klauberXY(p);
           ctx.fillStyle = colorFor(p);
           ctx.fillRect(cx + kc * dx - sz * 0.5, topY + (kr - 1) * dy - sz * 0.5, sz, sz);
         }
         if (n <= effN) {
           const [kc, kr] = klauberXY(n);
           beacon = [cx + kc * dx, topY + (kr - 1) * dy];
         }
         desc = '<b>Klauber Prime Triangle (1932):</b> N = <b>' + effN.toLocaleString() +
           '</b> · Central column aligns r² − r + 1 (Euler’s quadratic family).';
       }

       if (beacon) {
         const [bx, by] = beacon;
         ctx.strokeStyle = primeFlag ? '#4ade80' : '#fb7185';
         ctx.lineWidth = 2.0;
         ctx.beginPath(); ctx.arc(bx, by, 9.5, 0, Math.PI * 2); ctx.stroke();
         ctx.fillStyle = primeFlag ? '#4ade80' : '#fb7185';
         ctx.beginPath(); ctx.arc(bx, by, 3.8, 0, Math.PI * 2); ctx.fill();
         ctx.font = 'bold 11px ui-monospace, monospace';
         ctx.fillText(String(n), bx + 13, by + 4);
       }
       readout.innerHTML = desc;
     }

     const engine = window.GeometorTimeEngine ? new window.GeometorTimeEngine({
       initial: 113,
       min: 4,
       max: MAX_LIMIT,
       clock: 'beat',
       onChange: (tVal, meta) => {
         const playBtn = document.getElementById('sp-play');
         if (playBtn) {
           playBtn.textContent = meta.playing ? '⏸ Pause' : '▶ Play';
           playBtn.classList.toggle('gt-btn--active', meta.playing);
         }
         const revBtn = document.getElementById('sp-rev');
         if (revBtn) revBtn.textContent = meta.direction === 1 ? '⇄ Fwd' : '⇄ Rev';
         if (mode === 'vogel' && meta.clock === 'flow' && meta.source === 'tick') {
           turnFrac = (turnFrac + meta.direction * 0.00018 * meta.speed + 1) % 1;
           turnSlider.value = turnFrac.toFixed(4);
         }
         draw(tVal, meta.source);
       }
     }) : null;

     function fallbackStep(dir) { draw(Math.max(4, Math.min(MAX_LIMIT, Math.round(currentT) + dir * 2)), 'step'); }
     function fallbackPrime(dir) {
       let v = Math.round(currentT) + dir;
       if (dir > 0) { while (v <= MAX_LIMIT && !isPrime(v)) v++; if (v > MAX_LIMIT) v = 99991; }
       else { while (v >= 5 && !isPrime(v)) v--; if (v < 5) v = 5; }
       draw(v, 'prime');
     }

     document.getElementById('sp-m2').onclick = () => engine ? engine.step(-1) : fallbackStep(-1);
     document.getElementById('sp-p2').onclick = () => engine ? engine.step(1) : fallbackStep(1);
     document.getElementById('sp-pp').onclick = () => engine ? engine.jumpPrime(-1) : fallbackPrime(-1);
     document.getElementById('sp-np').onclick = () => engine ? engine.jumpPrime(1) : fallbackPrime(1);
     document.getElementById('sp-play').onclick = () => engine && engine.togglePlay();
     document.getElementById('sp-rev').onclick = () => engine && engine.toggleDirection();
     document.getElementById('sp-speed').onchange = (e) => engine && engine.setSpeed(e.target.value);

     app.querySelectorAll('.gt-clock').forEach(b => b.onclick = () => {
       app.querySelectorAll('.gt-clock').forEach(x => x.classList.toggle('gt-btn--active', x === b));
       engine && engine.setClock(b.dataset.clock);
     });
     app.querySelectorAll('.sp-mode').forEach(b => b.onclick = () => {
       mode = b.dataset.mode;
       app.querySelectorAll('.sp-mode').forEach(x => x.classList.toggle('sp-active', x === b));
       draw(currentT, 'mode');
     });
     app.querySelectorAll('.sp-preset').forEach(b => b.onclick = () => {
       turnFrac = parseFloat(b.dataset.turn);
       turnSlider.value = turnFrac.toFixed(4);
       draw(currentT, 'turn');
     });
     turnSlider.oninput = () => { turnFrac = parseFloat(turnSlider.value); draw(currentT, 'turn'); };
     zoomSlider.oninput = () => { limitN = parseInt(zoomSlider.value, 10); draw(currentT, 'zoom'); };
     colorSel.onchange = () => draw(currentT, 'color');
     dustChk.onchange = () => draw(currentT, 'dust');
     eulerChk.onchange = () => draw(currentT, 'euler');

     inp.oninput = () => {
       const v = parseFloat(inp.value);
       if (Number.isFinite(v) && v >= 4) {
         if (engine) engine.setTime(v, { source: 'input' });
         else draw(v, 'input');
       }
     };
     inp.onchange = () => {
       const raw = parseFloat(inp.value);
       const v = Number.isFinite(raw) ? Math.max(4, Math.min(MAX_LIMIT, raw)) : currentT;
       if (engine) engine.setTime(v, { source: 'set' });
       else draw(v, 'set');
     };

     const stageBtn = document.getElementById('sp-stage');
     stageBtn.onclick = () => {
       const on = app.classList.toggle('gt-stage-mode');
       stageBtn.classList.toggle('gt-btn--active', on);
       draw(currentT, 'stage');
     };
     document.getElementById('sp-export').onclick = () => {
       if (window.GeometorTimeEngine) {
         window.GeometorTimeEngine.exportCanvasPng(
           canvas,
           'geometor_spiral_' + mode + '_t' + Math.round(currentT) + '_qhd.png',
           2560,
           1440
         );
       }
     };
     const fsBtn = document.getElementById('sp-fs');
     fsBtn.onclick = () => {
       if (!document.fullscreenElement) app.requestFullscreen && app.requestFullscreen();
       else document.exitFullscreen && document.exitFullscreen();
     };
     document.addEventListener('fullscreenchange', () => {
       fsBtn.textContent = document.fullscreenElement === app ? '⤫ Exit' : '⛶ Full';
       draw(currentT, 'fs');
     });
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
     });

     draw(113, 'init');
   }
   if (document.readyState === 'loading') {
     document.addEventListener('DOMContentLoaded', initSpiralObservatory);
   } else {
     initSpiralObservatory();
   }
   </script>

Related Catalog Models
----------------------

- :doc:`04-polar-prime-galaxy/index` (``P.17``) — Continued-fraction arm families of :math:`2\pi` (``44/7`` and ``710/113``)
- :doc:`05-vogel-golden-spiral/index` (``P.18``) — Golden-angle phyllotaxis and Fibonacci parastichy survival
- :doc:`03-sacks-spiral/index` (``P.8``) · :doc:`02-ulam-spiral/index` (``P.7``) · :doc:`01-klauber-triangle/index` (``P.6``)
- :doc:`../crossroads` — Unified 18-World Observatory & Bridge 9
