# Prime Observatory — Blender 5.2 3D Stage (`stage_3d/`)

Parametric Cycles 3D film set ("The Technical Wizard's Lair") built directly from the Dark Observatory visual language, plates, and exact prime-number mathematics of `geometor/primes`.

## Layout (Regular Octagon · `R_in = 5.40 m`)

| Facet | Direction | Station & Models | Wall Screen Plate | Exact 3D Apparatus |
| :---: | :---: | :--- | :--- | :--- |
| `0` | N (`0°`) | One Ring & Euler Phase (`P.1–P.2`) | `plate_02_beat12_vs_beat13.png` | Brass Euler phase ring + chord rods + 4 observer dials |
| `1` | NE (`45°`) | Ford Circles & Farey (`P.3`) | `bridge_04_ford_rosetta.png` | `2.15 m` straightedge + tangent glass Ford spheres (`F_8`) + gold tangency sparks + Prime Comb pins |
| `2` | E (`90°`) | Parabola & Classical Sieves (`P.4–P.5`) | `parabola_sieve_plate.png` | Upright brass parabola chord harp (`x = y²`) + prime axis pins |
| `3` | SE (`135°`) | Spirals & Quadratics (`P.6–P.8`) | `sacks_spiral.png` | Tilted 3D Sacks spiral orrery (`N = 144`) |
| `4` | S (`180°`) | Gaps & ATG Jagged Surface (`P.9–P.10`, `P.13`) | `bridge_05_stone_water_hpim.png` | Odd jagged caliper array (`t = 113`) + tilted ruler + amber/teal columns |
| `5` | SW (`225°`) | Complex Lattices (`P.11`) | `complex_primes_moat.png` | Gaussian `Z[i]` prime crystal plinth |
| `6` | W (`270°`) | Hofstadter’s Butterfly (`P.14`) | `hofstadter_ford_plate.png` | Magnetic flux vernier ring & spectral bands |
| `7` | NW (`315°`) | Riemann Spectral Choir (`P.12`) | `bridge_03_farey_riemann_spectral.png` | Optical glass prism + 30-zero harmonic wave rail |
| Center | `(0,0,0)` | One Ring Basin + ATG Stone (`K_n`) | — | Mirror obsidian water (`r_k(t)`) + convex hull `K_n` with teal flanks, rose cap & gold wireframe |

## Modules

- `geometry_math.py` — Pure stdlib (`math`, `fractions`) exact geometry generators (no `sympy` needed inside Blender).
- `materials.py` — Blender 5.2 Principled BSDF PBR materials + emissive Dark Observatory plate screens.
- `build_observatory.py` — Parametric builder, named cameras (`CAM_01_WIDE`, `CAM_02_STONE_BASIN`, `CAM_03_FORD_GALLERY`, `CAM_04_TOP_OCTAGON`), and 360-frame orbital fly-through (`CAM_ORBIT`).

## Running Locally (Blender 5.2)

```bash
blender-5.2 --background --python stage_3d/build_observatory.py -- \
    --beat 13 --stone-n 113 --samples 32 --res 1280x720 --render-previews
```

Outputs:
- `stage_3d/prime_observatory.blend` (open directly in Blender to fly around interactively)
- `stage_3d/renders/cam_01_wide.png`
- `stage_3d/renders/cam_02_stone_basin.png`
- `stage_3d/renders/cam_03_ford_gallery.png`
- `stage_3d/renders/cam_04_top_octagon.png`
