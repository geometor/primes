# GEOMETOR Primes — Studio Production Overlay (`videos/STUDIO.md`)

Project overlay defining how **PHOTON Studio** (`photon_platform.studio`) renders, verifies, archives, and broadcasts pure-graphical prime-mechanism films for [`geometor/primes`](https://github.com/geometor/primes).

---

## 1. Channel & Authentication Routing

- **YouTube Channel**: `@geometor`
- **OAuth Token**: `~/.config/photon/youtube_token.json`
- **Default Privacy**: `unlisted` (promoted to `public` explicitly when ready)
- **Channel Verification Guardrail**: `studio broadcast publish` verifies `channels.list(mine=True)` matches `@geometor` before uploading.

---

## 2. Visual & Sonic Doctrine (*The Prime Mechanism*)

- **Pure Architectural Drafting Plane**: Obsidian `#070a0f` ground, hairline calibration grid, zero implied 3D space, zero narration clutter.
- **Universal Color-Lock Grammar**:
  - **Emerald `#4ade80`**: Prime silence, unbroken Ford comb, HPIM plateau ($J=0$), active coprime arm
  - **Rose `#fb7185`**: Composite collision, eclipsed Ford slot, parabola chord hit, ghost corridor
  - **Teal `#38bdf8`**: Flowing water, One Ring phase / shortfall $\delta_k(t) = \operatorname{frac}(t/k)$
  - **Gold `#f0be59`**: Universal invariants (Andrica clock, Farey mediants, Mertens center of mass, Euler $n^2+n+41$, golden angle $\varphi$)
- **Every System Plays Its Own Machine**: Procedural 48 kHz stereo soundscape synthesized deterministically with `numpy` (water-tank pulses, brass escapements, harp chords, gyroscopic hum, pulsar arpeggios, gear ratchets, caustic organ drone).

---

## 3. Rendering Architecture — Mode 2 (`studio motion`)

- **Master 16:9 QHD (VP9 Trigger)**: `2560x1440` at `30.00 fps` (`primes_<slug>_qhd.mp4`)
- **Vertical 9:16 Short**: `1080x1920` at `30.00 fps` (`primes_<slug>_short.mp4`)
- **Capture Hook**: Offscreen `2560x1440` 2D drafting canvas blitted onto a fullscreen WebGL quad via `window.__studioStep(idx, tSec, duration, W, H)`.
- **Clean FFmpeg Encoding**: H.264 (`libx264`, `-crf 16`, `-pix_fmt yuv420p`, `-movflags +faststart`) + 48 kHz AAC stereo (`-c:a aac -b:a 192k`), zero synthetic grain/matrix overrides.

---

## 4. Three-Tier Storage Policy (No Symlinks)

1. **Tier 1 — Git-Tracked Source**: `videos/STUDIO.md`, `videos/<slug>/mechanism.html`, `motion.json`, `build_soundscape.py`, `youtube.json`
2. **Tier 2 — Master Deliverables (git-ignored)**: `*.mp4`, `*.wav`, `*_thumb.png`, `.tts_cache/`
3. **Tier 3 — Ephemeral Scratch (git-ignored)**: `frames/`, `test_frames/`, `style_frames/`, `segments/`

```bash
studio motion videos/prime_mechanism --test-frames
studio motion videos/prime_mechanism
studio verify videos/prime_mechanism
studio archive scan videos/
```
