=========
changelog
=========

0.13.0 (2027-01-02)
-------------------

- Add **Study #5 (`studies/optical_interference/index`) — Light, Caustics & Prime Interference**: contrasts geometric ray refraction (uniform cylinder, tapered cone, logarithmic horn) against coherent Riemann wave interference, prime-slit diffraction, the Dual Silence Observatory (``1/k ↔ ln n``), and conformal ``ζ(s)`` webs with critical-point saddles ``ζ'(s) = 0``.
- Add unified 3-tab fullscreen simulator ``optical_interference_lab.html`` (verified across all 3 tabs in headless Chromium, 0 JS errors) and two 220 DPI archival plates (``optical_caustics_vs_interference.png``, ``zeta_conformal_saddles_plate.png``).
- Add verified Python module ``geometor.primes.interference`` exporting ``zeta_euler_maclaurin``, ``riemann_siegel_theta``, ``hardy_Z_approx``, ``dirichlet_phasor_chain``, ``prime_slit_diffraction``, ``zero_slit_prime_spectrum``, ``trace_acrylic_caustic_rays``, ``find_zeta_saddles``, and ``dual_silence_comparison``.

0.12.0 (2026-12-30)
-------------------

- Extend Study #4 (``studies/gap_triangles/index``) with **Painted Triad Chains**, **4-gap Brahmagupta cyclic quads** (``62.55%`` vs ``50.0%`` Cramér · ``1,944`` integer-area), and **6-gap 3D Cayley–Menger prime-gap tetrahedra** (``2.87%`` vs ``1.29%`` Cramér · **``2.22×``** surplus · ``4`` exact integer-volume hits ``V = 48, 192, 48, 384``).
- Discover the **Quadruple Equable 3-4-5 Crystal** at ``p = 316,753`` (``(6, 10, 8, 6, 10, 8)`` inside a 5-triangle ribbon) and the **16-triangle marathon ribbon** at ``p = 1,024,721``, plus the primorial obstruction ladder (``6 | g → 30 | g → 210 | g``).
- Add interactive **Prime Triad Painter & 3D Gap Tetrahedron Studio** (``prime_triad_painter.html``) and 220 DPI archival plate ``gap_simplices_plate.png``.
- Export ``cyclic_quad_invariants``, ``gap_tetrahedron_invariants``, and ``scan_prime_simplices`` from ``geometor.primes.gap_triangles`` (cross-checked against SymPy's exact 5×5 Cayley–Menger determinant).

0.11.0 (2026-12-30)
-------------------

- Add Study #4 (``studies/gap_triangles/index``) with interactive Triangle-Aura Explorer (HTML5 canvas + Web Audio), 100k-prime census plates, and verified theorems: unique equable ``(6, 8, 10)`` (``1,206`` hits, first at ``677..701``), ``31.97%`` vs ``25%`` Cramér closure surplus, mod-6 equilateral theorem, and ``r = 0.962 / 0.860`` composite aura correlations.
- Add exact zero-float symbolic module ``geometor.primes.gap_triangles`` exporting ``gap_triangle_invariants``, ``combined_gap_aura``, ``scan_gap_triangles``, and ``build_gap_triangle_model``.

0.10.0 (2026-12-30)
-------------------

- Embed ``PRIMER 01 · FORD CIRCLES & HOFSTADTER'S BUTTERFLY`` (``HJDht7farJg``) and ``PRIMER 02 · THE ELLIPTIC POOL`` (``23jrY7PsOBk``) alongside ``PRIMER 00`` on the homepage, catalog pages (``P.3``, ``P.14``), and dedicated release logs.
- Add Study #3 (``studies/elliptic_pool/index``) archiving all five of Mac Baconai's December 29 interactive HTML prototypes offline, diagnostic plates (including a fresh 2×2 ``Birth-Axis Stone`` stage sheet), and verified physics/even-zeta findings.
- Add exact zero-float symbolic module ``geometor.primes.elliptic_pool`` with nested prime-safe return laws, pronic first returns, exact even-zeta energy bank ``E_0``, relative prime-gap contact reach, bivariate twin-focus silence, and 3-4-5 optical ellipse ``geometor.model`` constructor.

0.1.0 (2026-12-22)
------------------

- Initialize ``geometor.primes`` (code archetype): Geometric and symbolic explorations of prime numbers in GEOMETOR.
