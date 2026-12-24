/**
 * GEOMETOR Master Time Engine & QHD Studio Export Hook (v0.6.0)
 * Zero-dependency temporal controller supporting four clocks:
 *   - 'beat'  : Discrete integer beats t in N
 *   - 'flow'  : Continuous real time t in R_{>0}
 *   - 'prime' : Observer 3/4 prime-to-prime steps
 *   - 'root'  : Uniform sqrt(t) stepping (Sacks / Andrica clock)
 *
 * Also supports forward/reverse playback, presentation stage mode (P),
 * hide HUD (H), fullscreen (F), deterministic window.__geometorSetTime(t),
 * QHD 2560x1440 PNG snapshot export, and WebM clip capture.
 */
(() => {
  "use strict";

  function isPrime(n) {
    const k = Math.floor(n);
    if (k < 2) return false;
    if (k % 2 === 0) return k === 2;
    for (let d = 3; d * d <= k; d += 2) {
      if (k % d === 0) return false;
    }
    return true;
  }

  function prevPrime(x) {
    let v = Math.floor(x) - 1;
    while (v > 2 && !isPrime(v)) v--;
    return Math.max(2, v);
  }

  function nextPrime(x) {
    let v = Math.floor(x) + 1;
    while (!isPrime(v)) v++;
    return v;
  }

  function firstPrimeAtLeast(x) {
    let v = Math.max(2, Math.ceil(x));
    while (!isPrime(v)) v++;
    return v;
  }

  function lastPrimeAtMost(x) {
    let v = Math.floor(x);
    while (v >= 2 && !isPrime(v)) v--;
    return v;
  }

  class GeometorTimeEngine {
    /**
     * @param {object} opts
     * @param {number} [opts.initial=113]
     * @param {number} [opts.min=4]
     * @param {number} [opts.max=200000]
     * @param {'beat'|'flow'|'prime'|'root'} [opts.clock='beat']
     * @param {(t: number, meta: object) => void} opts.onChange
     */
    constructor(opts) {
      this.t = opts.initial ?? 113;
      this.min = opts.min ?? 4;
      this.max = opts.max ?? 200000;
      this.clock = opts.clock ?? "beat";
      this.speed = opts.speed ?? 1;
      this.direction = 1; // +1 forward, -1 reverse
      this.playing = false;
      this.onChange = opts.onChange || (() => {});
      this._raf = null;
      this._lastTs = null;
      this._primeAccum = 0;

      // Deterministic hook for headless Playwright / studio frame capture
      window.__geometorSetTime = (val, clockMode) => {
        if (clockMode) this.clock = clockMode;
        this.setTime(val, { source: "studio" });
      };
      window.__geometorTimeEngine = this;
    }

    clamp(val) {
      return Math.max(this.min, Math.min(this.max, val));
    }

    setClock(clock) {
      this.clock = clock;
      if (clock === "beat" || clock === "prime") {
        this.t = Math.round(this.t);
      }
      this._emit("clock");
    }

    setTime(val, meta = {}) {
      const next = this.clamp(Number(val));
      if (!Number.isFinite(next)) return;
      this.t = this.clock === "beat" || this.clock === "prime" ? Math.round(next) : next;
      this._emit(meta.source || "set");
    }

    step(sign = 1) {
      const dir = sign >= 0 ? 1 : -1;
      if (this.clock === "prime") {
        if (dir > 0) {
          const np = nextPrime(this.t);
          this.t = np <= this.max ? np : lastPrimeAtMost(this.max);
        } else {
          const pp = prevPrime(this.t);
          const minP = firstPrimeAtLeast(this.min);
          this.t = pp >= minP ? pp : minP;
        }
      } else if (this.clock === "flow") {
        this.t = this.clamp(this.t + dir * 0.05);
      } else if (this.clock === "root") {
        const r = Math.max(Math.sqrt(this.min), Math.sqrt(this.t) + dir * 0.12);
        this.t = this.clamp(r * r);
      } else {
        this.t = this.clamp(Math.round(this.t) + dir * 2);
      }
      this._emit("step");
    }

    jumpPrime(dir = 1) {
      if (dir >= 0) {
        const np = nextPrime(this.t);
        this.t = np <= this.max ? np : lastPrimeAtMost(this.max);
      } else {
        const pp = prevPrime(this.t);
        const minP = firstPrimeAtLeast(this.min);
        this.t = pp >= minP ? pp : minP;
      }
      this._emit("prime");
    }

    setSpeed(speed) {
      const s = Number(speed);
      if (Number.isFinite(s) && s > 0) this.speed = s;
      this._emit("speed");
    }

    toggleDirection() {
      this.direction = this.direction === 1 ? -1 : 1;
      this._emit("direction");
    }

    togglePlay() {
      if (this.playing) this.pause();
      else this.play();
    }

    play() {
      if (this.playing) return;
      this.playing = true;
      this._lastTs = null;
      this._primeAccum = 0;
      const tick = (ts) => {
        if (!this.playing) return;
        if (this._lastTs === null) this._lastTs = ts;
        const dt = Math.min(0.08, (ts - this._lastTs) / 1000);
        this._lastTs = ts;

        if (this.clock === "flow") {
          this.t = this.clamp(this.t + this.direction * dt * this.speed * 0.85);
          this._emit("tick");
        } else if (this.clock === "root") {
          const r = Math.max(
            Math.sqrt(this.min),
            Math.sqrt(this.t) + this.direction * dt * this.speed * 0.25
          );
          this.t = this.clamp(r * r);
          this._emit("tick");
        } else if (this.clock === "prime") {
          this._primeAccum += dt * this.speed;
          if (this._primeAccum >= 0.75) {
            this._primeAccum = 0;
            if (this.direction > 0) {
              const np = nextPrime(this.t);
              this.t = np <= this.max ? np : lastPrimeAtMost(this.max);
            } else {
              const pp = prevPrime(this.t);
              const minP = firstPrimeAtLeast(this.min);
              this.t = pp >= minP ? pp : minP;
            }
            this._emit("tick");
          }
        } else {
          this._primeAccum += dt * this.speed;
          if (this._primeAccum >= 0.65) {
            this._primeAccum = 0;
            this.t = this.clamp(Math.round(this.t) + this.direction * 2);
            this._emit("tick");
          }
        }
        this._raf = requestAnimationFrame(tick);
      };
      this._raf = requestAnimationFrame(tick);
      this._emit("play");
    }

    pause() {
      this.playing = false;
      if (this._raf !== null) cancelAnimationFrame(this._raf);
      this._raf = null;
      this._emit("pause");
    }

    _emit(source) {
      this.onChange(this.t, {
        source,
        clock: this.clock,
        speed: this.speed,
        direction: this.direction,
        playing: this.playing,
        integer: Math.round(this.t),
        isPrime: isPrime(Math.round(this.t)),
      });
    }

    /**
     * Upscale and export a canvas snapshot as a crisp PNG (default QHD 2560x1440).
     */
    static exportCanvasPng(canvas, filename = "geometor_frame_qhd.png", targetW = 2560, targetH = 1440) {
      if (!canvas) return;
      const off = document.createElement("canvas");
      off.width = targetW;
      off.height = targetH;
      const octx = off.getContext("2d");
      octx.fillStyle = "#0b0f14";
      octx.fillRect(0, 0, targetW, targetH);

      const scale = Math.min(targetW / canvas.width, targetH / canvas.height);
      const dw = canvas.width * scale;
      const dh = canvas.height * scale;
      octx.imageSmoothingEnabled = true;
      octx.drawImage(canvas, (targetW - dw) / 2, (targetH - dh) / 2, dw, dh);

      const a = document.createElement("a");
      a.download = filename;
      a.href = off.toDataURL("image/png");
      a.click();
    }

    /**
     * Record a WebM clip directly from a canvas via MediaRecorder.
     */
    static recordCanvasWebm(canvas, durationMs = 4000, fps = 30, filename = "geometor_clip.webm") {
      if (!canvas || !canvas.captureStream || !window.MediaRecorder) return null;
      const stream = canvas.captureStream(fps);
      const chunks = [];
      const rec = new MediaRecorder(stream, { mimeType: "video/webm" });
      rec.ondataavailable = (ev) => {
        if (ev.data && ev.data.size > 0) chunks.push(ev.data);
      };
      rec.onstop = () => {
        const blob = new Blob(chunks, { type: "video/webm" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.download = filename;
        a.href = url;
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 5000);
      };
      rec.start();
      setTimeout(() => rec.stop(), durationMs);
      return rec;
    }
  }

  window.GeometorTimeEngine = GeometorTimeEngine;
})();
