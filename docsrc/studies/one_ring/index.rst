:kicker: Mac Baconai · Circular Pool & Euler Phase Ring
:description: PRIMER 00 film, unbounded interactive ripple and quadrance instrument (t = 250, 1,299,709+), six archival plates, four Explorer SVGs, and 12-page Development Log PDF.
:card_image: studies/one_ring/plate_02_beat12_vs_beat13.png

One Ring to Rule Them All: Modeling Mac Baconai’s Prime Ripples
===============================================================

*December 20, 2026* — A GEOMETOR symbolic, visual, and acoustic study of **Mac Baconai’s** circular-pool thought experiment (*“One Ring to Rule Them All”* and its companion dialogue, *“A Mathematician and an Architect”*): touch the center of a circular disk of radius :math:`\frac{1}{2}` at every beat :math:`k \ge 2`, let pulse :math:`k` travel at speed :math:`1/k` and reflect off the rim, and read the **silent beats** as prime numbers.

:download:`Download the 12-Page Development Log PDF (6.2 MB) <one_ring_development_log.pdf>`

PRIMER 00 · THE ONE RING (Film)
-------------------------------

.. youtube:: nBIxBum77qI
   :aspect: 16:9
   :width: 100%
   :align: center

Watch the slow, watchmaker-paced introduction to Mac Baconai’s One Ring — from ``0 → 1``, returning ``1760/k`` composite chords, and prime silence through the ``5.3×`` horizontal-radius zoom and constant-arc-length unroll into exact ``1/q²`` Euclidean Ford circles. Part of the public `GEOMETOR Primes Playlist <https://www.youtube.com/playlist?list=PLdd0AmPJMULk>`_ on YouTube.

1. Interactive Ripple & Phase-Ring Instrument
---------------------------------------------

This instrument has **no hard ceiling on** :math:`t`. Drag the scrubber across the active window (``32``, ``250``, or ``1,000``), type any integer :math:`t \ge 2` (try **250**, **251**, **1,009**, or Mac’s 100,000th prime **1,299,709**), step between primes, switch between **All k**, **Primes < t**, and **Minimal Sieve (p ≤ √t)**, and turn on **Audio** for octave-folded subharmonic bell chords (``1760 / k`` Hz folded into ``[110, 880]`` Hz) where every prime beat is **pure silence**.

.. raw:: html

   <div id="one-ring-app" class="or-app">
     <style>
       #one-ring-app {
         --or-bg: #0e1217;
         --or-panel: #141a22;
         --or-ink: #ece7dc;
         --or-muted: #a8b4c6;
         --or-border: #2c3646;
         --or-teal: #38bdf8;
         --or-blue: #60a5fa;
         --or-gold: #f0be59;
         --or-gold-soft: rgba(240,190,89,0.20);
         --or-emerald: #4ade80;
         --or-emerald-soft: rgba(74,222,128,0.18);
         --or-rose: #fb7185;
         --or-rose-soft: rgba(251,113,133,0.18);
         background: var(--or-panel);
         border: 1px solid var(--or-border);
         border-radius: 10px;
         padding: 12px;
         width: 100%;
         max-width: min(68rem, 100%);
         margin: 1.4rem auto 2rem auto;
         box-sizing: border-box;
         color: var(--or-ink);
         font-family: system-ui, -apple-system, sans-serif;
         font-size: 13px;
         line-height: 1.35;
       }
       #one-ring-app:fullscreen,
       #one-ring-app:-webkit-full-screen {
         width: 100vw;
         height: 100vh;
         max-width: none !important;
         margin: 0 !important;
         border-radius: 0;
         overflow: auto;
         padding: 16px 24px;
       }
       #one-ring-app:fullscreen canvas,
       #one-ring-app:-webkit-full-screen canvas {
         height: calc(100vh - 180px);
         min-height: 420px;
       }
       #one-ring-app.or-light {
         --or-bg: #f8f5ee;
         --or-panel: #fdfbf6;
         --or-ink: #231f1a;
         --or-muted: #6b6358;
         --or-border: #d6cbb8;
         --or-teal: #0e7490;
         --or-blue: #1d4ed8;
         --or-gold: #b07f10;
         --or-gold-soft: rgba(176,127,16,0.16);
         --or-emerald: #15803d;
         --or-emerald-soft: rgba(21,128,61,0.15);
         --or-rose: #9f1239;
         --or-rose-soft: rgba(159,18,57,0.14);
       }
       #one-ring-app .or-row {
         display: flex;
         flex-wrap: wrap;
         align-items: center;
         gap: 6px 8px;
         padding-bottom: 8px;
         margin-bottom: 8px;
         border-bottom: 1px solid var(--or-border);
       }
       #one-ring-app .or-row-slim {
         padding-bottom: 6px;
         margin-bottom: 8px;
         border-bottom: 1px solid var(--or-border);
         justify-content: space-between;
       }
       #one-ring-app button,
       #one-ring-app select,
       #one-ring-app input[type="number"] {
         background: var(--or-bg) !important;
         color: var(--or-ink) !important;
         border: 1px solid var(--or-border) !important;
         border-radius: 6px;
         padding: 4px 8px;
         font-size: 12px;
         cursor: pointer;
         font-family: inherit;
       }
       #one-ring-app button:hover,
       #one-ring-app select:hover {
         border-color: var(--or-gold);
       }
       #one-ring-app button.active {
         border-color: var(--or-gold);
         background: var(--or-gold-soft);
         color: var(--or-ink);
         font-weight: 600;
       }
       #one-ring-app input[type="number"] {
         width: 96px;
         cursor: text;
         font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
       }
       #one-ring-app .or-mono {
         font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
         font-variant-numeric: tabular-nums;
       }
       #one-ring-app .or-slider-wrap {
         display: flex;
         align-items: center;
         gap: 8px;
         flex: 1 1 220px;
         min-width: 200px;
       }
       #one-ring-app input[type="range"] {
         flex: 1 1 auto;
         accent-color: var(--or-gold);
         cursor: pointer;
       }
       #one-ring-app .or-status {
         font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
         font-size: 12px;
         font-variant-numeric: tabular-nums;
         min-width: 190px;
         text-align: right;
         white-space: nowrap;
       }
       #one-ring-app canvas {
         width: 100%;
         height: 410px;
         display: block;
         border-radius: 6px;
         background: var(--or-panel);
       }
       #one-ring-app .or-foot {
         display: flex;
         flex-wrap: wrap;
         justify-content: space-between;
         gap: 6px 12px;
         margin-top: 8px;
         font-size: 11.5px;
         color: var(--or-muted);
       }
       #one-ring-app .or-sep {
         color: var(--or-border);
         margin: 0 2px;
       }
       @media (max-width: 640px) {
         #one-ring-app canvas { height: 340px; }
         #one-ring-app .or-status { text-align: left; min-width: 0; }
       }
     </style>

     <div class="or-row">
       <button id="or-play" type="button">⏸ Pause</button>
       <select id="or-mode" title="Choose emission mode">
         <option value="all">All k (Blind)</option>
         <option value="primes">Primes &lt; t (Eratosthenes)</option>
         <option value="sqrt">Minimal Sieve (p ≤ √t)</option>
       </select>
       <select id="or-speed" title="Playback speed in beats per second">
         <option value="0.25">0.25×/s</option>
         <option value="0.5">0.5×/s</option>
         <option value="1" selected>1×/s</option>
         <option value="2">2×/s</option>
         <option value="4">4×/s</option>
       </select>
       <button id="or-audio" type="button" title="Toggle octave-folded subharmonic bell audio (primes = silence)">🔇 Audio</button>
       <span class="or-sep">|</span>
       <button id="or-prev-p" type="button" title="Jump to previous prime">← Prev Prime</button>
       <button id="or-next-p" type="button" title="Jump to next prime">Next Prime →</button>
       <span class="or-sep">|</span>
       <label style="display:flex;align-items:center;gap:4px;font-size:12px;color:var(--or-muted);">
         Jump to t:
         <input id="or-jump-input" type="number" min="2" step="1" placeholder="e.g. 250" />
       </label>
       <button id="or-jump-go" type="button">Go</button>
       <button id="or-fs" type="button" style="margin-left:auto;" title="Toggle fullscreen instrument">⛶ Fullscreen</button>
     </div>

     <div class="or-row or-row-slim">
       <div style="display:flex;flex-wrap:wrap;align-items:center;gap:4px;">
         <span style="font-size:11.5px;color:var(--or-muted);margin-right:2px;">Presets:</span>
         <button class="or-mono" data-or-jump="12" type="button">12</button>
         <button class="or-mono" data-or-jump="13" type="button">13</button>
         <button class="or-mono" data-or-jump="67" type="button">67</button>
         <button class="or-mono" data-or-jump="167" type="button">167</button>
         <button class="or-mono" data-or-jump="250" type="button">250</button>
         <button class="or-mono" data-or-jump="251" type="button">251</button>
         <button class="or-mono" data-or-jump="1299709" type="button">1,299,709</button>
         <span class="or-sep">|</span>
         <span style="font-size:11.5px;color:var(--or-muted);margin-right:2px;">Range:</span>
         <button class="or-mono" data-or-range="32" type="button">32</button>
         <button class="or-mono active" data-or-range="250" type="button">250</button>
         <button class="or-mono" data-or-range="1000" type="button">1,000</button>
       </div>
       <span id="or-status" class="or-status">t = 12.00</span>
     </div>

     <div class="or-row" style="border-bottom:none;padding-bottom:2px;margin-bottom:4px;">
       <div class="or-slider-wrap">
         <span id="or-min-lbl" class="or-mono" style="font-size:11.5px;color:var(--or-muted);">2</span>
         <input id="or-scrubber" type="range" min="1.5" max="250" step="0.01" value="1.5" />
         <span id="or-max-lbl" class="or-mono" style="font-size:11.5px;color:var(--or-muted);">250</span>
       </div>
     </div>

     <canvas id="or-stage"></canvas>

     <div class="or-foot">
       <span>Left: circular pool (teal outward, blue dashed inward, gold rim bounce). Right: Euler phase ring &amp; chord quadrance <em>Q</em><sub><em>k</em></sub> = 4 sin²(π<em>t</em>/<em>k</em>).</span>
       <span id="or-lod-note" class="or-mono">Exact divisibility active for all t ≥ 2</span>
     </div>

     <script>
       (() => {
         const rootEl = document.getElementById("one-ring-app");
         const canvas = document.getElementById("or-stage");
         const ctx = canvas.getContext("2d");
         const playBtn = document.getElementById("or-play");
         const modeSel = document.getElementById("or-mode");
         const speedSel = document.getElementById("or-speed");
         const audioBtn = document.getElementById("or-audio");
         const prevPBtn = document.getElementById("or-prev-p");
         const nextPBtn = document.getElementById("or-next-p");
         const jumpInput = document.getElementById("or-jump-input");
         const jumpGo = document.getElementById("or-jump-go");
         const scrubber = document.getElementById("or-scrubber");
         const maxLbl = document.getElementById("or-max-lbl");
         const statusEl = document.getElementById("or-status");
         const lodNote = document.getElementById("or-lod-note");

         let t = 1.5;
         let rangeMax = 250;
         let playing = true;
         let speed = 1.0;
         let mode = "all"; // "all" | "primes" | "sqrt"
         let audioOn = false;
         let audioCtx = null;
         let lastFrame = performance.now();
         let lastTriggeredBeat = 1;

         // Fast cached sieve up to 2,000,000 for exact pi(n) and fast prime lists
         const SIEVE_LIMIT = 2000000;
         let isCompArr = null;
         let primeList = null;

         function ensureSieve(needUpTo) {
           if (isCompArr) return;
           isCompArr = new Uint8Array(SIEVE_LIMIT + 1);
           isCompArr[0] = 1;
           isCompArr[1] = 1;
           for (let i = 2; i * i <= SIEVE_LIMIT; i++) {
             if (!isCompArr[i]) {
               for (let j = i * i; j <= SIEVE_LIMIT; j += i) isCompArr[j] = 1;
             }
           }
           primeList = [];
           for (let i = 2; i <= SIEVE_LIMIT; i++) {
             if (!isCompArr[i]) primeList.push(i);
           }
         }

         function isPrimeExact(n) {
           n = Math.floor(n);
           if (n < 2) return false;
           if (isCompArr && n <= SIEVE_LIMIT) return isCompArr[n] === 0;
           if (n % 2 === 0) return n === 2;
           if (n % 3 === 0) return n === 3;
           for (let i = 5; i * i <= n; i += 6) {
             if (n % i === 0 || n % (i + 2) === 0) return false;
           }
           return true;
         }

         function countPrimesUpTo(n) {
           n = Math.floor(n);
           if (n < 2) return 0;
           ensureSieve(n);
           if (n <= SIEVE_LIMIT) {
             // Binary search in primeList
             let lo = 0, hi = primeList.length - 1, ans = -1;
             while (lo <= hi) {
               const mid = (lo + hi) >> 1;
               if (primeList[mid] <= n) { ans = mid; lo = mid + 1; }
               else hi = mid - 1;
             }
             return ans + 1;
           }
           return null;
         }

         function getActiveDivisors(n, modeVal, maxCount) {
           n = Math.floor(n);
           if (n < 2) return [];
           const out = [];
           if (modeVal === "sqrt") {
             const lim = Math.floor(Math.sqrt(n));
             for (let k = 2; k <= lim; k++) {
               if (isPrimeExact(k) && n % k === 0) {
                 out.push(k);
                 if (maxCount && out.length >= maxCount) return out;
               }
             }
             return out;
           }
           if (modeVal === "primes") {
             const lim = Math.min(n - 1, 20000);
             ensureSieve(lim);
             for (let i = 0; i < primeList.length; i++) {
               const p = primeList[i];
               if (p >= n) break;
               if (n % p === 0) {
                 out.push(p);
                 if (maxCount && out.length >= maxCount) return out;
               }
               if (p * p > n && out.length === 0) break;
             }
             return out;
           }
           // modeVal === "all": find proper divisors cleanly even for large n
           if (n <= 50000) {
             for (let k = 2; k < n; k++) {
               if (n % k === 0) {
                 out.push(k);
                 if (maxCount && out.length >= maxCount) return out;
               }
             }
             return out;
           }
           const small = [], large = [];
           for (let k = 2; k * k <= n; k++) {
             if (n % k === 0) {
               small.push(k);
               if (k !== n / k) large.push(n / k);
               if (maxCount && small.length >= maxCount) return small;
             }
           }
           large.reverse();
           const combined = small.concat(large);
           return maxCount ? combined.slice(0, maxCount) : combined;
         }

         function countTotalDivisorsHint(n) {
           if (isPrimeExact(n)) return 0;
           if (mode === "sqrt") {
             return getActiveDivisors(n, "sqrt", 0).length;
           }
           if (mode === "primes") {
             // Count distinct prime factors
             let x = n, cnt = 0;
             for (let d = 2; d * d <= x; d++) {
               if (x % d === 0) {
                 cnt++;
                 while (x % d === 0) x = Math.floor(x / d);
               }
             }
             if (x > 1 && x !== n) cnt++;
             return cnt;
           }
           // Proper divisors tau(n) - 2
           let x = n, tau = 1;
           for (let d = 2; d * d <= x; d++) {
             if (x % d === 0) {
               let exp = 0;
               while (x % d === 0) { x = Math.floor(x / d); exp++; }
               tau *= (exp + 1);
             }
           }
           if (x > 1) tau *= 2;
           return Math.max(0, tau - 2);
         }

         function prevPrime(n) {
           let x = Math.floor(n) - 1;
           if (x < 2) return 2;
           while (x >= 2 && !isPrimeExact(x)) x--;
           return Math.max(2, x);
         }

         function nextPrime(n) {
           let x = Math.max(2, Math.floor(n) + 1);
           while (!isPrimeExact(x)) x++;
           return x;
         }

         // Default strictly to Dark Observatory mode unless theme explicitly sets data-theme="light"
         function detectLightTheme() {
           const doc = document.documentElement;
           return doc.getAttribute("data-theme") === "light";
         }

         function syncTheme() {
           const isLight = detectLightTheme();
           rootEl.classList.toggle("or-light", isLight);
           return isLight;
         }

         function getPal() {
           const light = syncTheme();
           if (light) {
             return {
               bg: "#f8f5ee", panel: "#fdfbf6", ink: "#231f1a", muted: "#6b6358",
               border: "#d6cbb8", teal: "#0e7490", blue: "#1d4ed8", gold: "#b07f10",
               goldSoft: "rgba(176,127,16,0.18)", emerald: "#15803d", emeraldSoft: "rgba(21,128,61,0.16)",
               rose: "#9f1239", roseSoft: "rgba(159,18,57,0.15)"
             };
           }
           return {
             bg: "#15171c", panel: "#1c1f26", ink: "#e6e1d6", muted: "#9aa0ab",
             border: "#323846", teal: "#38bdf8", blue: "#60a5fa", gold: "#e8b85a",
             goldSoft: "rgba(232,184,90,0.22)", emerald: "#5ec27e", emeraldSoft: "rgba(94,194,126,0.20)",
             rose: "#fb7185", roseSoft: "rgba(251,113,133,0.20)"
           };
         }

         // Octave-folded subharmonic Web Audio
         function ensureAudio() {
           if (!audioCtx) {
             const AC = window.AudioContext || window.webkitAudioContext;
             if (AC) audioCtx = new AC();
           }
           if (audioCtx && audioCtx.state === "suspended") audioCtx.resume().catch(() => {});
         }

         function foldFreq(k) {
           let f = 1760 / k;
           while (f < 110) f *= 2;
           while (f > 880) f /= 2;
           return f;
         }

         function triggerBellChord(divs) {
           if (!audioOn || !divs.length) return;
           ensureAudio();
           if (!audioCtx) return;
           const list = divs.slice(0, 8);
           const now = audioCtx.currentTime;
           const gainScale = 0.20 / Math.sqrt(list.length);
           list.forEach((k, idx) => {
             const f0 = foldFreq(k);
             const osc1 = audioCtx.createOscillator();
             const osc2 = audioCtx.createOscillator();
             const g2 = audioCtx.createGain();
             const env = audioCtx.createGain();
             osc1.type = "sine";
             osc2.type = "triangle";
             osc1.frequency.value = f0;
             osc2.frequency.value = f0 * 2;
             g2.gain.value = 0.14;

             env.gain.setValueAtTime(0.0001, now);
             env.gain.linearRampToValueAtTime(gainScale, now + 0.007);
             env.gain.exponentialRampToValueAtTime(0.0001, now + 0.62);

             osc1.connect(env);
             osc2.connect(g2);
             g2.connect(env);

             if (audioCtx.createStereoPanner) {
               const pan = audioCtx.createStereoPanner();
               pan.pan.value = list.length === 1 ? 0 : (idx / (list.length - 1)) * 1.1 - 0.55;
               env.connect(pan);
               pan.connect(audioCtx.destination);
             } else {
               env.connect(audioCtx.destination);
             }
             osc1.start(now);
             osc2.start(now);
             osc1.stop(now + 0.68);
             osc2.stop(now + 0.68);
           });
         }

         // Build list of waves to DRAW (with graceful LOD above 1,500)
         function buildDrawWaves(time) {
           const n = Math.floor(time);
           if (n < 2) return { ks: [], lod: false, totalActive: 0 };

           if (mode === "sqrt") {
             const lim = Math.floor(Math.sqrt(n));
             ensureSieve(lim);
             const ks = [];
             for (let i = 0; i < primeList.length && primeList[i] <= lim; i++) ks.push(primeList[i]);
             return { ks, lod: false, totalActive: ks.length };
           }

           if (mode === "primes") {
             if (n <= 2500) {
               ensureSieve(n);
               const ks = [];
               for (let i = 0; i < primeList.length && primeList[i] < n; i++) ks.push(primeList[i]);
               return { ks, lod: false, totalActive: ks.length };
             }
             // High-t LOD: all primes <= sqrt(n) plus returning prime divisors
             const lim = Math.floor(Math.sqrt(n));
             ensureSieve(lim);
             const ks = [];
             for (let i = 0; i < primeList.length && primeList[i] <= lim; i++) ks.push(primeList[i]);
             const totalP = countPrimesUpTo(n - 1);
             return { ks, lod: true, totalActive: totalP !== null ? totalP : ks.length };
           }

           // mode === "all"
           if (n <= 1500) {
             const ks = new Array(n - 1);
             for (let k = 2; k <= n; k++) ks[k - 2] = k;
             return { ks, lod: false, totalActive: n - 1 };
           }
           // High-t LOD: lowest 180 fundamentals + up to 60 exact returning divisors
           const set = new Set();
           for (let k = 2; k <= 180; k++) set.add(k);
           const divs = getActiveDivisors(n, "all", 60);
           divs.forEach(d => set.add(d));
           const ks = Array.from(set).sort((a, b) => a - b);
           return { ks, lod: true, totalActive: n - 1 };
         }

         function rippleState(k, time) {
           const tau = (time - k) / k;
           const frac = tau - Math.floor(tau);
           return { r: Math.min(frac, 1 - frac), outward: frac < 0.5, frac };
         }

         function resizeCanvas() {
           const dpr = Math.min(window.devicePixelRatio || 1, 2);
           const rect = canvas.getBoundingClientRect();
           const w = Math.max(300, Math.round(rect.width));
           const h = Math.max(280, Math.round(rect.height));
           if (canvas.width !== w * dpr || canvas.height !== h * dpr) {
             canvas.width = w * dpr;
             canvas.height = h * dpr;
           }
           ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
           return { w, h };
         }

         function draw() {
           const { w, h } = resizeCanvas();
           const pal = getPal();

           ctx.clearRect(0, 0, w, h);
           ctx.fillStyle = pal.panel;
           ctx.fillRect(0, 0, w, h);

           const ribbonH = 60;
           const headerH = 28;
           const availH = h - ribbonH - headerH - 16;
           const R = Math.min(availH * 0.44, w * 0.195);
           const poolCx = w * 0.27;
           const phaseCx = w * 0.73;
           const cy = headerH + availH * 0.52;

           // Vertical divider
           ctx.save();
           ctx.setLineDash([4, 4]);
           ctx.strokeStyle = pal.border;
           ctx.beginPath();
           ctx.moveTo(w * 0.5, 16);
           ctx.lineTo(w * 0.5, h - ribbonH - 6);
           ctx.stroke();
           ctx.restore();

           const nearestN = Math.round(t);
           const beatDist = Math.abs(t - nearestN);
           const inBeat = nearestN >= 2 && beatDist < 0.45;
           const beatStrength = inBeat ? Math.pow(1 - beatDist / 0.45, 1.45) : 0;
           const beatPrime = inBeat ? isPrimeExact(nearestN) : false;
           const beatDivsSample = (inBeat && !beatPrime) ? getActiveDivisors(nearestN, mode, 8) : [];
           const beatDivsCount = (inBeat && !beatPrime) ? countTotalDivisorsHint(nearestN) : 0;

           const drawInfo = buildDrawWaves(t);
           const ks = drawInfo.ks;
           const N = Math.max(1, ks.length);

           // Adaptive visual density for 60 fps legibility up to t = 250 / 1,500
           const baseAlpha = Math.max(0.11, Math.min(0.85, 2.4 / Math.sqrt(N)));
           const baseLW = N > 120 ? 0.75 : (N > 45 ? 1.0 : 1.55);

           // Panel titles
           ctx.font = "600 13px Georgia, ui-serif, serif";
           ctx.textAlign = "center";
           ctx.textBaseline = "middle";
           ctx.fillStyle = pal.ink;
           ctx.fillText("I. The Architect’s Pool  (radius ½)", poolCx, 16);
           ctx.fillText("II. Euler Phase Ring  (Q = |1 − zₖ|²)", phaseCx, 16);

           // --- LEFT: ARCHITECT'S POOL ---
           ctx.beginPath();
           ctx.arc(poolCx, cy, R, 0, Math.PI * 2);
           ctx.fillStyle = beatPrime
             ? pal.emeraldSoft
             : (beatStrength > 0.12 ? pal.roseSoft : pal.bg);
           ctx.fill();

           ctx.save();
           ctx.setLineDash([2, 3]);
           ctx.strokeStyle = pal.border;
           ctx.beginPath();
           ctx.moveTo(poolCx - R, cy); ctx.lineTo(poolCx + R, cy);
           ctx.moveTo(poolCx, cy - R); ctx.lineTo(poolCx, cy + R);
           ctx.stroke();
           ctx.restore();

           let anyRimHit = false;
           for (let i = 0; i < ks.length; i++) {
             const k = ks[i];
             const st = rippleState(k, t);
             if (Math.abs(st.frac - 0.5) < 0.018 && k <= 60) anyRimHit = true;
             const radPx = (st.r / 0.5) * R;
             if (radPx < 1.0) continue;

             const nearCenter = st.r < 0.032;
             ctx.save();
             if (nearCenter && inBeat && !beatPrime) {
               ctx.strokeStyle = pal.rose;
               ctx.globalAlpha = Math.min(0.95, baseAlpha + 0.55);
               ctx.lineWidth = Math.max(baseLW, 1.5);
             } else {
               ctx.globalAlpha = baseAlpha * (k <= 8 ? 1.35 : 1.0);
               ctx.lineWidth = k <= 6 ? Math.max(baseLW, 1.45) : baseLW;
               if (st.outward) {
                 ctx.strokeStyle = pal.teal;
               } else {
                 ctx.strokeStyle = pal.blue;
                 if (N <= 160) ctx.setLineDash([5, 3]);
               }
             }
             ctx.beginPath();
             ctx.arc(poolCx, cy, radPx, 0, Math.PI * 2);
             ctx.stroke();
             ctx.restore();
           }

           // Rim circle
           ctx.beginPath();
           ctx.arc(poolCx, cy, R, 0, Math.PI * 2);
           ctx.strokeStyle = anyRimHit ? pal.gold : pal.ink;
           ctx.lineWidth = anyRimHit ? 3.0 : 1.8;
           ctx.stroke();

           // Center O bloom
           if (beatPrime && beatStrength > 0.01) {
             ctx.save();
             const bloomR = 11 + (1 - beatStrength) * 38;
             ctx.beginPath();
             ctx.arc(poolCx, cy, bloomR, 0, Math.PI * 2);
             ctx.fillStyle = pal.emeraldSoft;
             ctx.globalAlpha = beatStrength;
             ctx.fill();
             ctx.strokeStyle = pal.gold;
             ctx.lineWidth = 2;
             ctx.stroke();
             ctx.restore();

             ctx.beginPath();
             ctx.arc(poolCx, cy, 4.8, 0, Math.PI * 2);
             ctx.fillStyle = pal.emerald;
             ctx.fill();
           } else if (!beatPrime && beatStrength > 0.01) {
             const rings = Math.min(Math.max(1, beatDivsCount), 6);
             for (let j = 0; j < rings; j++) {
               const sr = 6 + j * 7 + (1 - beatStrength) * 28;
               ctx.save();
               ctx.globalAlpha = beatStrength * (1 - j * 0.13);
               ctx.strokeStyle = pal.rose;
               ctx.lineWidth = 2;
               ctx.beginPath();
               ctx.arc(poolCx, cy, sr, 0, Math.PI * 2);
               ctx.stroke();
               ctx.restore();
             }
             ctx.beginPath();
             ctx.arc(poolCx, cy, 5.5, 0, Math.PI * 2);
             ctx.fillStyle = pal.rose;
             ctx.fill();
           } else {
             ctx.beginPath();
             ctx.arc(poolCx, cy, 3.2, 0, Math.PI * 2);
             ctx.fillStyle = pal.muted;
             ctx.fill();
           }

           // Pool footer
           ctx.font = "12px ui-monospace, SFMono-Regular, Menlo, monospace";
           ctx.textAlign = "center";
           ctx.fillStyle = pal.muted;
           const modeTag = mode === "sqrt" ? "p ≤ √t" : (mode === "primes" ? "primes < t" : "all k < t");
           const waveTxt = drawInfo.lod
             ? `${ks.length} drawn / ${drawInfo.totalActive.toLocaleString()} (${modeTag})`
             : `${drawInfo.totalActive.toLocaleString()} wave${drawInfo.totalActive === 1 ? "" : "s"} (${modeTag})`;
           ctx.fillText(waveTxt, poolCx, cy + R + 20);

           // --- RIGHT: EULER PHASE RING ---
           ctx.beginPath();
           ctx.arc(phaseCx, cy, R, 0, Math.PI * 2);
           ctx.fillStyle = pal.bg;
           ctx.fill();
           ctx.strokeStyle = pal.ink;
           ctx.lineWidth = 1.6;
           ctx.stroke();

           ctx.save();
           ctx.setLineDash([2, 3]);
           ctx.strokeStyle = pal.border;
           ctx.beginPath();
           ctx.moveTo(phaseCx - R, cy); ctx.lineTo(phaseCx + R, cy);
           ctx.moveTo(phaseCx, cy - R); ctx.lineTo(phaseCx, cy + R);
           ctx.stroke();
           ctx.restore();

           const apexX = phaseCx + R;
           const apexY = cy;
           const chordAlpha = Math.max(0.08, Math.min(0.75, 2.2 / Math.sqrt(N)));
           const dotR = N > 120 ? 2.1 : (N > 45 ? 2.8 : 3.9);

           for (let i = 0; i < ks.length; i++) {
             const k = ks[i];
             const theta = 2 * Math.PI * ((t - k) / k);
             const zx = phaseCx + R * Math.cos(theta);
             const zy = cy - R * Math.sin(theta);
             const q = 4 * Math.pow(Math.sin(Math.PI * t / k), 2);
             const nearZero = q < 0.12;
             const col = q >= 1.5 ? pal.teal : (q >= 0.45 ? pal.gold : pal.rose);

             ctx.save();
             ctx.globalAlpha = nearZero ? Math.min(0.95, chordAlpha + 0.55) : chordAlpha;
             ctx.strokeStyle = col;
             ctx.lineWidth = nearZero ? 1.5 : (N > 120 ? 0.65 : 1.0);
             ctx.beginPath();
             ctx.moveTo(apexX, apexY);
             ctx.lineTo(zx, zy);
             ctx.stroke();
             ctx.restore();

             ctx.beginPath();
             ctx.arc(zx, zy, nearZero ? dotR + 1.0 : dotR, 0, Math.PI * 2);
             ctx.fillStyle = col;
             ctx.fill();
           }

           // Apex (1, 0)
           if (beatPrime && beatStrength > 0.01) {
             ctx.beginPath();
             ctx.arc(apexX, apexY, 9 + beatStrength * 7, 0, Math.PI * 2);
             ctx.fillStyle = pal.emeraldSoft;
             ctx.fill();
             ctx.strokeStyle = pal.gold;
             ctx.lineWidth = 1.6;
             ctx.stroke();
           } else if (!beatPrime && beatStrength > 0.01) {
             ctx.beginPath();
             ctx.arc(apexX, apexY, 9 + beatStrength * 8, 0, Math.PI * 2);
             ctx.fillStyle = pal.roseSoft;
             ctx.fill();
             ctx.strokeStyle = pal.rose;
             ctx.lineWidth = 1.8;
             ctx.stroke();
           }
           ctx.beginPath();
           ctx.arc(apexX, apexY, 5, 0, Math.PI * 2);
           ctx.fillStyle = beatPrime ? pal.emerald : (!beatPrime && beatStrength > 0.05 ? pal.rose : pal.gold);
           ctx.fill();

           // Exact ln R(t) readout (no float64 underflow!)
           let rText = "";
           let rCol = pal.muted;
           if (inBeat && !beatPrime) {
             rText = `R(${nearestN.toLocaleString()}) = 0  (${beatDivsCount.toLocaleString()} return${beatDivsCount === 1 ? "" : "s"})`;
             rCol = pal.rose;
           } else if (nearestN <= 2000 && nearestN >= 2) {
             let logR = 0, zero = false;
             const nEval = inBeat ? nearestN : t;
             const lim = Math.floor(nEval) - (inBeat ? 1 : 0);
             for (let k = 2; k <= Math.max(1, lim); k++) {
               const s = Math.sin(Math.PI * nEval / k);
               const q = 4 * s * s;
               if (q <= 1e-12) { zero = true; break; }
               logR += Math.log(q);
             }
             if (zero) {
               rText = `R(t) = 0`;
               rCol = pal.rose;
             } else if (inBeat && beatPrime) {
               const rExp10 = logR / Math.LN10;
               if (nearestN <= 67) {
                 rText = `R(${nearestN}) ≈ ${Math.exp(logR).toLocaleString(undefined, { maximumFractionDigits: 1 })} (ln ${logR.toFixed(2)})`;
               } else {
                 rText = `ln R(${nearestN}) = ${logR.toFixed(2)}  (≈ 10^${rExp10.toFixed(1)} > 0)`;
               }
               rCol = pal.emerald;
             } else {
               rText = `ln R(t) = ${logR.toFixed(2)}`;
             }
           } else {
             rText = beatPrime && inBeat
               ? `PRIME (${nearestN.toLocaleString()}) · exact divisibility verified`
               : `Exact trial check · t = ${nearestN.toLocaleString()}`;
             rCol = beatPrime && inBeat ? pal.emerald : pal.muted;
           }
           ctx.font = "12px ui-monospace, SFMono-Regular, Menlo, monospace";
           ctx.textAlign = "center";
           ctx.fillStyle = rCol;
           ctx.fillText(rText, phaseCx, cy + R + 20);

           // Beat banner badge
           if (inBeat && beatStrength > 0.25) {
             ctx.save();
             ctx.globalAlpha = Math.min(1, beatStrength * 1.25);
             ctx.font = "700 13px Georgia, ui-serif, serif";
             ctx.textAlign = "center";
             const divLabel = beatDivsSample.slice(0, 5).join(", ") + (beatDivsCount > 5 ? "…" : "");
             const label = beatPrime
               ? `${nearestN.toLocaleString()} · PRIME SILENCE`
               : `${nearestN.toLocaleString()} · {${divLabel}}`;
             const tw = ctx.measureText(label).width + 20;
             const bx = w * 0.5 - tw / 2;
             const by = 42;
             ctx.fillStyle = beatPrime ? pal.emeraldSoft : pal.roseSoft;
             ctx.strokeStyle = beatPrime ? pal.emerald : pal.rose;
             ctx.lineWidth = 1.2;
             ctx.beginPath();
             if (ctx.roundRect) ctx.roundRect(bx, by, tw, 24, 12);
             else ctx.rect(bx, by, tw, 24);
             ctx.fill();
             ctx.stroke();
             ctx.fillStyle = beatPrime ? pal.emerald : pal.rose;
             ctx.fillText(label, w * 0.5, by + 12);
             ctx.restore();
           }

           // --- BOTTOM: SLIDING 30-BEAT PRIME-SILENCE RIBBON ---
           const ry = h - ribbonH;
           ctx.fillStyle = pal.bg;
           ctx.fillRect(0, ry, w, ribbonH);
           ctx.strokeStyle = pal.border;
           ctx.beginPath();
           ctx.moveTo(0, ry + 0.5); ctx.lineTo(w, ry + 0.5);
           ctx.stroke();

           const winStart = Math.max(2, Math.floor(t) - 14);
           const winEnd = winStart + 29;
           const padL = 26;
           const padR = 112;
           const lineY = ry + 22;
           const xFor = val => padL + ((val - winStart) / (winEnd - winStart)) * (w - padL - padR);

           ctx.strokeStyle = pal.border;
           ctx.lineWidth = 1.5;
           ctx.beginPath();
           ctx.moveTo(xFor(winStart), lineY); ctx.lineTo(xFor(winEnd), lineY);
           ctx.stroke();

           const clampedT = Math.max(winStart, Math.min(winEnd, t));
           ctx.strokeStyle = pal.gold;
           ctx.lineWidth = 2.2;
           ctx.beginPath();
           ctx.moveTo(xFor(winStart), lineY); ctx.lineTo(xFor(clampedT), lineY);
           ctx.stroke();

           for (let n = winStart; n <= winEnd; n++) {
             const x = xFor(n);
             const passed = t >= n - 0.01;
             if (isPrimeExact(n)) {
               ctx.save();
               ctx.translate(x, lineY);
               ctx.rotate(Math.PI / 4);
               ctx.fillStyle = passed ? pal.emerald : pal.panel;
               ctx.strokeStyle = passed ? pal.gold : pal.muted;
               ctx.lineWidth = 1.4;
               ctx.fillRect(-4.5, -4.5, 9, 9);
               ctx.strokeRect(-4.5, -4.5, 9, 9);
               ctx.restore();

               ctx.font = passed ? "700 11px ui-monospace, monospace" : "11px ui-monospace, monospace";
               ctx.textAlign = "center";
               ctx.fillStyle = passed ? pal.emerald : pal.muted;
               ctx.fillText(n >= 10000 ? `${n % 1000}` : String(n), x, lineY + 21);
             } else {
               ctx.beginPath();
               ctx.arc(x, lineY, 2.3, 0, Math.PI * 2);
               ctx.fillStyle = passed ? pal.rose : pal.border;
               ctx.fill();
             }
           }

           // Playhead
           const px = xFor(clampedT);
           ctx.beginPath();
           ctx.moveTo(px, lineY - 12); ctx.lineTo(px, lineY + 11);
           ctx.strokeStyle = pal.gold;
           ctx.lineWidth = 2;
           ctx.stroke();

           // Observer 4 exact pi(floor(t)) readout
           const piN = countPrimesUpTo(Math.floor(t));
           ctx.font = "700 12px ui-monospace, SFMono-Regular, monospace";
           ctx.textAlign = "right";
           ctx.fillStyle = pal.emerald;
           ctx.fillText(piN !== null ? `π = ${piN.toLocaleString()}` : `t=${Math.floor(t).toLocaleString()}`, w - 14, ry + ribbonH * 0.50);

           // Status readout + LOD note
           if (inBeat) {
             if (beatPrime) {
               statusEl.textContent = `t = ${nearestN.toLocaleString()} · SILENT (PRIME)`;
               statusEl.style.color = pal.emerald;
             } else {
               const s = beatDivsSample.slice(0, 4).join(",");
               statusEl.textContent = `t = ${nearestN.toLocaleString()} · {${s}${beatDivsCount > 4 ? "…" : ""}}`;
               statusEl.style.color = pal.rose;
             }
           } else {
             statusEl.textContent = `t = ${t >= 1000 ? Math.floor(t).toLocaleString() : t.toFixed(2)}`;
             statusEl.style.color = "";
           }
           lodNote.textContent = drawInfo.lod
             ? `LOD active (drawing ${ks.length} waves; exact divisibility for all ${drawInfo.totalActive.toLocaleString()})`
             : `Exact divisibility active for all t ≥ 2`;
         }

         function jumpTo(val) {
           const n = Math.max(2, Number(val) || 2);
           t = n;
           lastTriggeredBeat = Math.floor(t);
           if (n > rangeMax && n <= 2000) {
             rangeMax = Math.ceil(n / 50) * 50;
             scrubber.max = String(rangeMax);
             maxLbl.textContent = rangeMax.toLocaleString();
           }
           scrubber.value = String(Math.min(n, rangeMax));
           if (Number.isInteger(n) && !isPrimeExact(n)) {
             triggerBellChord(getActiveDivisors(n, mode, 8));
           }
           draw();
         }

         function tick(now) {
           const dt = Math.min(0.05, (now - lastFrame) / 1000);
           lastFrame = now;
           if (playing) {
             const prev = t;
             t += dt * speed;
             if (t > rangeMax && Math.floor(prev) <= rangeMax) {
               t = 1.5;
               lastTriggeredBeat = 1;
             }
             const floorPrev = Math.floor(prev);
             const floorNow = Math.floor(t);
             if (floorNow > floorPrev && floorNow >= 2 && floorNow !== lastTriggeredBeat) {
               lastTriggeredBeat = floorNow;
               if (!isPrimeExact(floorNow)) {
                 triggerBellChord(getActiveDivisors(floorNow, mode, 8));
               }
             }
             scrubber.value = String(Math.min(t, rangeMax));
           }
           draw();
           requestAnimationFrame(tick);
         }

         playBtn.addEventListener("click", () => {
           playing = !playing;
           playBtn.textContent = playing ? "⏸ Pause" : "▶ Play";
           lastFrame = performance.now();
         });

         modeSel.addEventListener("change", () => {
           mode = modeSel.value;
           draw();
         });

         speedSel.addEventListener("change", () => {
           speed = parseFloat(speedSel.value) || 1.0;
         });

         audioBtn.addEventListener("click", () => {
           audioOn = !audioOn;
           if (audioOn) { ensureAudio(); audioBtn.textContent = "🔊 Audio"; }
           else audioBtn.textContent = "🔇 Audio";
         });

         prevPBtn.addEventListener("click", () => {
           playing = false;
           playBtn.textContent = "▶ Play";
           jumpTo(prevPrime(Math.ceil(t)));
         });

         nextPBtn.addEventListener("click", () => {
           playing = false;
           playBtn.textContent = "▶ Play";
           jumpTo(nextPrime(Math.floor(t)));
         });

         jumpGo.addEventListener("click", () => {
           const v = parseInt(jumpInput.value, 10);
           if (!isNaN(v) && v >= 2) {
             playing = false;
             playBtn.textContent = "▶ Play";
             jumpTo(v);
           }
         });

         jumpInput.addEventListener("keydown", e => {
           if (e.key === "Enter") jumpGo.click();
         });

         scrubber.addEventListener("input", () => {
           t = parseFloat(scrubber.value);
           lastTriggeredBeat = Math.floor(t);
           draw();
         });

         rootEl.querySelectorAll("[data-or-jump]").forEach(btn => {
           btn.addEventListener("click", () => {
             playing = false;
             playBtn.textContent = "▶ Play";
             jumpTo(parseInt(btn.getAttribute("data-or-jump"), 10));
           });
         });

         rootEl.querySelectorAll("[data-or-range]").forEach(btn => {
           btn.addEventListener("click", () => {
             rangeMax = parseInt(btn.getAttribute("data-or-range"), 10);
             scrubber.max = String(rangeMax);
             maxLbl.textContent = rangeMax.toLocaleString();
             if (t > rangeMax) t = rangeMax;
             scrubber.value = String(t);
             rootEl.querySelectorAll("[data-or-range]").forEach(b => b.classList.remove("active"));
             btn.classList.add("active");
             draw();
           });
         });

         const orFsBtn = document.getElementById("or-fs");
         if (orFsBtn) {
           orFsBtn.addEventListener("click", () => {
             if (!document.fullscreenElement) {
               rootEl.requestFullscreen && rootEl.requestFullscreen();
             } else {
               document.exitFullscreen && document.exitFullscreen();
             }
           });
           document.addEventListener("fullscreenchange", () => {
             const active = document.fullscreenElement === rootEl;
             orFsBtn.textContent = active ? "⤫ Exit Fullscreen" : "⛶ Fullscreen";
             setTimeout(draw, 40);
           });
         }
         window.addEventListener("resize", draw);
         const mo = new MutationObserver(() => draw());
         mo.observe(document.documentElement, { attributes: true, attributeFilter: ["class", "data-theme"] });
         if (document.body) mo.observe(document.body, { attributes: true, attributeFilter: ["class"] });

         requestAnimationFrame(tick);
       })();
     </script>
   </div>

2. Mathematical Audit & Exact Symbolic Findings
-----------------------------------------------

Mac Baconai’s two-page study is mathematically sound and honestly framed—especially Page 2 (*A Mathematician and an Architect*), which anticipates the exact critique (*“You’ve built a sieve”*, *“Euler’s formula doesn’t change the arithmetic”*, *“doesn’t tell me why the gap is twenty”*).

* **Trial Division on a Disk (Exact Rational Geometry):** On a circular pool of radius :math:`\frac{1}{2}`, pulse :math:`k` launched at beat :math:`k` with speed :math:`1/k` follows an exact rational triangle wave:

  .. math::

     r_k(t) = \min\!\left(\frac{t \bmod k}{k},\; 1 - \frac{t \bmod k}{k}\right) \in \mathbb{Q} \cap \left[0, \tfrac{1}{2}\right]

  Returning ripples at beat :math:`t` count **all proper divisors** :math:`\tau(t) - 2`. Switching to *Silence-Triggered Emission* (emitting only on silent beats) turns the pool into a self-generating Sieve of Eratosthenes counting distinct prime factors :math:`\omega(t)`.

* **Rational Trigonometry Quadrance:** Each factor of Theorem 2’s silence product is the exact squared chord length (*quadrance*) from :math:`(1, 0)` to :math:`z_k(t) = e^{2\pi i (t - k)/k}` on the unit circle:

  .. math::

     \mathcal{R}(t) = \prod_{k=2}^{t-1} 4\sin^2\!\left(\frac{\pi t}{k}\right) = \prod_{k=2}^{t-1} |1 - z_k(t)|^2 > 0 \iff t \text{ is prime.}

* **Why :math:`\mathcal{R}(p)` Decays Exponentially After :math:`p = 67`:** Small primes mislead (:math:`\mathcal{R}(2)=1, \mathcal{R}(13)\approx 710.3, \mathcal{R}(67)\approx 53{,}559`). For every :math:`k \in (\frac{5}{6}p, p-1)`, every factor lies strictly below :math:`1` and shrinks as :math:`4\pi^2(p-k)^2/p^2`. Thus :math:`\mathcal{R}(p)` first drops below :math:`1` at :math:`p = 167` (:math:`\ln \mathcal{R} \approx -2.62`), hits :math:`1.24 \times 10^{-17}` at :math:`p = 503`, and underflows IEEE-754 ``float64`` to exact ``0.0`` well before :math:`p = 10{,}000`. That is why the interactive viewer above evaluates primality via exact divisibility and reports :math:`\ln \mathcal{R}(t)`.

* **Verified Numerical Checks:** The mod-41 interpolation polynomial :math:`P(n)` accurately yields the first 8 primes ``(2, 3, 5, 7, 11, 13, 17, 19)`` before breaking at :math:`n = 9 \mapsto 31`. The large check is exact: :math:`p_{99{,}999} = 1{,}299{,}689`, :math:`p_{100{,}000} = 1{,}299{,}709`, gap :math:`= 20`.

* **The Spectral Horizon:** Mac’s pool oscillates in direct time space at integer frequencies :math:`1/k`. Explaining *why* a prime gap equals 20 lives in the spectral dual—Riemann’s Explicit Formula—where waves oscillate at the imaginary parts :math:`\gamma_n` of the nontrivial zeros of :math:`\zeta(s)`.

3. Six Archival Study Plates
----------------------------

.. figure:: plate_01_pool_evolution.png
   :alt: Plate I showing twelve snapshots of the circular pool for beats 2 through 13
   :align: center

   **Plate I · The Architect’s Pool (Beats 2–13).** Solid teal rings expand outward, dashed blue rings reflect inward, and gold rims mark exact reflection moments (:math:`r = \frac{1}{2}`). Prime beats emerge as silence at center *O*.

.. figure:: plate_02_beat12_vs_beat13.png
   :alt: Plate II comparing Beat 12 composite collision and Beat 13 prime silence across pool and phase ring
   :align: center

   **Plate II · Beat 12 vs. Beat 13 — A Mathematician and an Architect.** Direct dual-view illustration comparing the four-way collision at :math:`t = 12` (:math:`k \in \{2, 3, 4, 6\}`) against complete transit silence at :math:`t = 13` (:math:`\mathcal{R}(13) \approx 710.31`).

.. figure:: plate_03_quadrance_polygons.png
   :alt: Plate III showing regular k-gons for k = 2, 3, 4, 5, 6, 8 and exact chord quadrances
   :align: center

   **Plate III · Regular *k*-gons & Quadrance Chords on the One Ring.** Each factor :math:`4\sin^2(\pi t/k)` is the exact Rational Trigonometry quadrance :math:`Q = |1 - z_k|^2` from :math:`(1, 0)` to vertex :math:`z_k`, satisfying :math:`\prod Q = k^2`.

.. figure:: plate_04_spacetime_observers.png
   :alt: Plate IV showing spacetime triangle-wave worldlines for t = 1 to 31 aligned with N(T) = pi(T)
   :align: center

   **Plate IV · Spacetime Wave Lattice & The Four Observers (:math:`t = 1 \dots 31`).** Unrolls the radial worldlines :math:`r_k(t)` into continuous spacetime, aligning prime-silence corridors with Observer 4’s staircase :math:`N(T) = \pi(T)`.

.. figure:: plate_05_blind_vs_silence.png
   :alt: Plate V comparing blind emission divisor counts with silence-triggered prime factor counts
   :align: center

   **Plate V · Blind Emission vs. Silence-Triggered Eratosthenes.** Both produce identical prime silences; Mac’s blind pool counts all proper divisors :math:`\tau(t) - 2` (29 waves), while the prime-only pool counts distinct prime factors :math:`\omega(t)` (10 waves).

.. figure:: plate_06_R_anatomy.png
   :alt: Plate VI plotting ln R(p) for primes up to 503 and individual factors for p = 97
   :align: center

   **Plate VI · Anatomy of the Silence Product :math:`\mathcal{R}(t)`.** Peak at :math:`p = 67`, first dip below :math:`1` at :math:`p = 167`, and the upper-sixth compression tail (:math:`k > 5p/6`) driving exponential decay.

4. Canonical Exact-Symbolic Explorer SVGs
-----------------------------------------

All four reference diagrams below were constructed in ``geometor.model`` (``auto_intersect=False``, zero floating-point contamination) and serialized through ``geometor.explorer.render.write_model_svg`` using the canonical 5-layer parchment theme with embedded model JSON:

* :download:`model_pool_beat12.svg <model_pool_beat12.svg>` — Circular pool at :math:`t = 12` (exact rational radii)
* :download:`model_pool_beat13.svg <model_pool_beat13.svg>` — Circular pool at :math:`t = 13` (11 active ripples, silent center)
* :download:`model_phase_beat12.svg <model_phase_beat12.svg>` — Euler phase ring at :math:`t = 12` (four chords collapse to :math:`Q = 0`)
* :download:`model_phase_beat13.svg <model_phase_beat13.svg>` — Euler phase ring at :math:`t = 13` (all chords strictly positive)

*Note on Video Edition:* A dark-background (``#0b0e15`` Broadcast theme) HD animation with synthesized subharmonic bell audio (``1760 / k`` Hz, silent primes) has been rendered separately for a future YouTube study via ``photon-platform/studio`` rather than committing binary video to the portal repository.
