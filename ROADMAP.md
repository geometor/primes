# Roadmap — `geometor/primes`

## Phase 1 — Foundation, *One Ring* Study & Reference Library (`v0.1.0`)

- [x] Initialize `code` repository via `clerk init` on Python 3.13 linked to Tier-1 `geometor/.venv`.
- [x] Implement exact symbolic modules: `one_ring`, `sieves`, `spirals`, and `gaps`.
- [x] Migrate *One Ring to Rule Them All* interactive study (unbounded `t`, octave-folded Web Audio, 6 archival plates, 4 Explorer SVGs, 12-page Development Log PDF).
- [x] Curate scholarly references across Classical, Andrica, Ulam/Klauber/Sacks, Matiyasevich–Stechkin, Gauss/Eisenstein/Ford, and Riemann lineages.
- [x] Pass `pytest`, `ruff`, and `publish build` verification gates.

## Phase 2 — Matiyasevich–Stechkin Parabola Sieve (`v0.2.0`)

- [x] Export canonical `geometor.explorer` 5-layer SVG for the parabola sieve (`x = y^2`, `parabola_sieve_12.svg`).
- [x] Generate archival parchment plate highlighting composite intercepts vs. untouched primes (`P.5`).

## Phase 3 — Andrica ↔ Sacks Spiral & Ulam/Klauber Studies (`v0.2.0`)

- [x] Render Sacks spiral & Andrica one-revolution equivalence plates (`P.8`, `P.9`).
- [x] Generate comparative Ulam square spiral and Klauber triangle plates highlighting Euler’s $n^2 + n + 41$ trajectories (`P.6`, `P.7`).
- [x] Publish prime-gap conjecture hierarchy plate comparing Legendre, Oppermann, Brocard, and Firoozbakht (`P.10`).

## Phase 4 — Complex Prime Lattices & Ford Circles (`v0.2.0`)

- [x] Model Gaussian prime moat BFS islands in $\mathbb{Z}[i]$ and hexagonal Eisenstein primes in $\mathbb{Z}[\omega]$ (`P.11`).
- [x] Construct exact rational Ford circle packings and Farey-sequence tangencies via `geometor.model` (`P.3`).

## Phase 5 — Spectral Dual, Catalog Book & *The Jagged Surface* (`v0.2.0`)

- [x] Build visual comparison between direct-space models and Riemann’s Explicit Formula zeta-zero harmonics ($\gamma_1 \dots \gamma_{30}$, `P.12`).
- [x] Publish 13-entry **Catalog of Geometric Prime Models** (`P.1–P.13`) across 5 geometric families with Master Comparative Table and canonical `resources/` registries.
- [x] Integrate Mac Baconai’s 29-page *ATG Andrica / The jagged surface* notebook, live 3D simulator, river-stone poetry, `geometor.primes.jagged_surface`, and Catalog `P.13`.
- [ ] Route QHD `2560x1440` narrated animations through `photon-platform/studio` for YouTube broadcast.

## Phase 6 — Unified Bridges & Dwelling (`v0.3.0`)

- [x] **Crossroads ("One Integer Across All 13 Worlds")**: Built `bridges.py` and an interactive single-integer explorer (`docsrc/catalog/crossroads.rst`) linking `P.1–P.13` side by side (`12`, `13`, `113`, `121`, `127`, `523`, `529`, `6,251`).
- [x] **Divisor Hyperbola Triad (`P.1 ↔ P.5 ↔ P.13`)**: Published `bridge_01_hyperbola_triad.png` & exact symbolic `hyperbola_triad_12.svg` showing One Ring (`n/k mod 1`), Parabola Sieve (`x = y^2`), and Mac’s 3D ATG solid (`K_n`) as three projections of `km = n`.
- [x] **Square-Root Clock (`P.6–P.8 ↔ P.9–P.10 ↔ P.13`)**: Published `bridge_02_sqrt_clock.png` connecting each full Sacks revolution ($\Delta\sqrt{n} = 1$) to Legendre’s square interval, Andrica’s bound, and ATG zero-area roof collapses (`121 = 11²`, `169 = 13²`).
- [x] **Farey–Franel–Riemann Bridge (`P.2 ↔ P.3 ↔ P.12`)**: Implemented exact-rational `franel_discrepancy` and published `bridge_03_farey_riemann_spectral.png` linking Ford circles, Franel–Landau discrepancy (RH equivalence), and Riemann’s 30-zero spectral spikes.
- [x] **Jagged-Surface River Sonification**: Added live Web Audio river-teeth sonification inside Crossroads.
- [ ] **Ecosystem Registration**: Register `primes` in `geometor/pyproject.toml`, `geometor/press/scripts/deploy_repo_medallions.py`, and cross-link from `geometor.com`.

## Phase 7 — Ford Circle Rosetta Stone, HPIM & Hofstadter's Butterfly (`v0.4.0`)

- [x] **Ford Circle Correspondence (`geometor.primes.ford`)**: Added `ford_prime_comb` (fresh vs. eclipsed ancestor slots) and `ford_water_drops` (shortfall / One Ring phase `δ_k(n)` on Ford circles); published `bridge_04_ford_rosetta.png`.
- [x] **HPIM-ATG-3D Stone & Water (`geometor.primes.hpim`)**: Implemented `A(t)`, `L(t)`, `R(t)`, `J(n)`, log flattening `(ln k, ln m)`, Page 8 exact identity (`< 1e-12`), and zero-float `build_hpim_stone_water_model`; published `bridge_05_stone_water_hpim.png` & `hpim_stone_water_113.svg`.
- [x] **Hofstadter's Butterfly (`geometor.primes.hofstadter`, `P.14`)**: Proved exact Harper–One Ring quadrance identity, solved band edges over `F_48`, and locked `hofstadter_ford_plate.png` over Ford circles `F_12`.
- [x] **Crossroads 14-World Upgrade**: Added interactive **Ford Circle Rosetta Canvas** (`Prime Comb`, `Water Drops`, `Butterfly & 4sin²`) and live HPIM `L / R / J` readouts in `docsrc/catalog/crossroads.rst`.

## Phase 8 — Dark Observatory Style, Fullscreen Applets & Stone–Water Simulator (`v0.5.0`)

- [x] **Unified Dark Observatory Graphics**: Migrated all 23 archival plates and 9 Explorer SVGs (`theme="dark"`) to a single dark palette with verified contrast across all 3 plate builders.
- [x] **Centered Layout & Fullscreen Applets**: Fixed centering and dark input/canvas contrast in `custom.css`, `crossroads.rst`, and `one_ring/index.rst`; enabled native fullscreen on all 4 interactive applets.
- [x] **Continuous Water Surface Integration**: Bundled Mac Baconai's `ATG_Continuous_Water_Surface.html` offline inside `docsrc/studies/jagged_surface/index.rst` alongside prominent PDF links.
- [ ] **Presentation Graphic Style, Exploratory UI & Time Controls**: Design a unified visual grammar for live presentations, exploratory parameter instruments, and continuous/discrete time-control scrubbing across all 14 models.

## Phase 9 — Master Time Engine, Mertens–Ford & Poincaré Disk (`v0.6.0`)

- [x] **Master Time Engine & Presentation Stage**: Built `geometor-time.js` (`Beat`, `Flow`, `Prime`, `√t`, reverse, hotkeys, deterministic `window.__geometorSetTime`, `2560×1440` QHD PNG & WebM export hooks) and `observatory-ui.css`.
- [x] **Catalog `P.15` — Stern–Brocot Tree & Poincaré Disk**: Implemented `stern_brocot_tree`, `poincare_disk_map`, zero-float `build_stern_brocot_model`, and `stern_brocot_poincare_plate.png`.
- [x] **Catalog `P.16` — Redheffer Matrix & Mertens Center of Mass**: Verified `det(R_n) = M(n)` and `Σ_{F_Q*} e^{2πir} = M(Q)` (`< 1e-11`); published `mertens_ford_ring_plate.png`.
- [x] **Crossroads 5-Lens Observatory**: Added live continuous-flow `Water Drops`, interactive `Winged Shtuka` flux cursor, live `Balance M(Q)`, and `Poincaré 𝔻` lenses.

## Phase 10 — Polar Prime Galaxies, Vogel Sunflower & Spiral Observatory (`v0.7.0`)

- [x] **Spiral Library Extension (`geometor.primes.spirals`)**: Added `polar_prime_coords`, `pi_convergent_arm_families`, `vogel_polar_exact`, `vogel_coords`, `fibonacci_parastichy_survival`, `spiral_residue_arms`, and zero-float `build_ulam_spiral_model`.
- [x] **Catalog `P.17` — Polar Prime Galaxy (`(p, p)`)**: Published 3-scale `polar_prime_galaxy_plate.png` revealing `44/7` (20 prime arms) and `710/113` (280 crystalline rays).
- [x] **Catalog `P.18` — Vogel Golden-Angle Sunflower**: Published `vogel_golden_spiral_plate.png` with Fibonacci parastichy survival chart (`F_3–F_13`).
- [x] **Exact Ulam Explorer SVG (`P.7`)**: Added zero-float `ulam_spiral_49.svg` highlighting diagonals `43-7-3-13-31` and `19-7-23-47`.
- [x] **Interactive Spiral Galaxy Observatory**: Built 5-world dark observatory (`observatory.rst`) with live turn-angle sweep (`φ`, `1/(2π)`, `√2`, `7/44`, `113/710`, `1/6`), residue colorizers, Euler overlay, Master Time Engine, Stage Mode, and `2560×1440` QHD PNG export.
- [x] **Crossroads 18-World Upgrade**: Added `Spiral Galaxy` 6th Rosetta lens, `Polar mod 44` / `Vogel φ-turn` readouts, and Bridge 9 (`P.3 ↔ P.15 ↔ P.17 ↔ P.18`).

## Phase 11 — Modular Cardioids, Primorial Wheels & *The Prime Mechanism* (`v0.8.0`)

- [x] **Modular Library (`geometor.primes.modular`)**: Added `primorial`, `primorial_wheel_spokes`, `modular_multiplication_chords`, `multiplicative_order`, `is_primitive_root`, `primitive_roots`, and zero-float `build_primorial_wheel_model(2)` in `Q(sqrt(3))`.
- [x] **Catalog `P.19` — Modular Cardioids & Primitive-Root Webs**: Published `modular_cardioids_plate.png` (`N=113, m=2` cardioid, `N=113, m=3` nephroid, `N=114, m=3` composite fracture).
- [x] **Catalog `P.20` — Concentric Primorial Wheel Sieves**: Published `primorial_wheel_plate.png` + exact zero-float `primorial_wheel_6.svg` (`6 · 30 · 210` & Mertens third theorem curve).
- [x] **Crossroads 20-World Upgrade**: Added Bridge 10 (`P.1–P.2 ↔ P.17–P.20`).
- [x] **PHOTON Studio Video Overture (`videos/prime_mechanism/`)**: Pure-graphical 96-second `2560×1440 @ 30 fps` film (*THE PRIME MECHANISM*, Movements I–VII) with 48 kHz procedural machine soundscape (`build_soundscape.py`).

## Phase 12 — Apollonian–Ford, Goldbach Mirror, GUE & Ford/Butterfly Films (`v0.9.0`)

- [x] **Apollonian & 3D Ford Spheres (`geometor.primes.apollonian`, `P.21`)**: Exact integer Descartes strip gasket, zero-float `apollonian_ford_gasket.svg`, and 3D Gaussian Ford spheres over `Z[i]`.
- [x] **Goldbach Comet & Twin One-Ring Mirror (`geometor.primes.goldbach`, `P.22`)**: Counter-propagating One Ring double-silence chords and Hardy–Littlewood stratification mod 6.
- [x] **Montgomery–Odlyzko GUE & Butterfly Spacings (`geometor.primes.spectral`, `P.23`)**: `RIEMANN_ZEROS_100`, GUE Wigner surmise, Montgomery `R_2(u)`, and Hofstadter `q=37` band-center spacing comparison.
- [x] **Crossroads 23-World Upgrade**: 8 live Rosetta lenses (`Goldbach Mirror`, `Apollonian / GUE`, enhanced `Butterfly & 4sin²`) and 13 structural bridges.
- [x] **THE PRIME MECHANISM v2 Cut & Primer 01 (`videos/ford_butterfly/`)**: Dedicated `FORD ↔ BUTTERFLY` movement (`F_36` Chambers band data) added to the overture (`110.0s`) plus standalone 72-second `PRIMER 01 · FORD & BUTTERFLY` QHD film.
