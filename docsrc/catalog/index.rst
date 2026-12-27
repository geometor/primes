:type: book
:navigation: header
:order: 1
:nav_title: Catalog
:breadcrumb_title: Catalog
:layout: book
:book_title: Catalog of Geometric Prime Models
:book_subtitle: Five Families in Exact Symbolic Algebra & Visual Number Theory
:author: Euclid, Gauss, Riemann & Contemporary Geometers
:year: 2026
:excerpt: A machine-verified catalog of 23 geometric models of prime numbers, sieves, spirals, polar prime galaxies, Vogel sunflowers, primorial wheels, modular cardioids, Apollonian–Ford gaskets, 3D Gaussian Ford spheres, Goldbach mirrors, gap bounds, 3D convex hulls, hyperbolic Farey trees, complex/spectral lattices, Hofstadter's butterfly, GUE repulsion, and the Mertens–Ford–One Ring center of mass across five families.
:kicker: Primes Index · P.1–P.23 · 5 Geometric Families
:description: Twenty-three geometric models of prime numbers organized across five families—from Mac Baconai's One Ring pool, Ford circles, Stern–Brocot/Poincaré Disk, Apollonian gaskets, 3D Gaussian Ford spheres, Goldbach mirror, and modular cardioids to primorial wheels, parabola sieves, Polar Prime Galaxies, Vogel sunflowers, Andrica bounds, the ATG jagged surface, Gaussian moats, Riemann's spectral dual, Hofstadter's butterfly, GUE level repulsion, and Mertens–Ford center of mass.
:card_image: catalog/02-parabolic-and-classical-sieves/02-parabola-sieve/parabola_sieve_plate.png

Catalog of Geometric Prime Models
=================================

.. rubric:: Five Families in Exact Symbolic Algebra & Visual Number Theory

.. container:: title-page

   | **Euclid, Gauss, Riemann & Contemporary Geometers**
   | *Curated & Modeled in GEOMETOR*
   |
   | *Source*: Classical Treatises, Visual Number Theory Literature & Mac Baconai (2026)
   | *GEOMETOR Digital Edition*: 23 Cataloged Models (P.1–P.23) in Five Geometric Families

A machine-verified symbolic and visual catalog of **23 geometric models of prime numbers** organized across **5 geometric families**, spanning concentric rational wave pools, Ford circle packings, the Stern–Brocot tree & Poincaré disk mandala, Apollonian strip gaskets & 3D Gaussian Ford spheres, the Goldbach comet & twin One-Ring mirror, modular cardioids & primitive-root webs, classical/parabolic/primorial-wheel sieves, quadratic spirals, Polar Prime Galaxies, Vogel golden-angle sunflowers, square-root gap bounds, 3D composite-rectangle convex hulls, complex integer lattices, Riemann’s explicit spectral formula, Hofstadter’s butterfly, Montgomery–Odlyzko GUE level repulsion, and the Mertens–Ford–One Ring center of mass.

Cataloging Ethos & Methodology
------------------------------

Following the GEOMETOR Digital Scriptorium catalog tradition established in ``geometor/divine`` and ``geometor/polyhedra``, each entry pairs an exact formal statement with machine-checked computation:

1. **Exact Symbolic Models**: Where geometry lives in :math:`\mathbb{Q}` or cyclotomic extensions—the One Ring pool (**P.1**), Euler phase ring (**P.2**), Ford circles (**P.3**), Matiyasevich–Stechkin parabola sieve (**P.5**), and ATG :math:`k`–:math:`z` projection (**P.13**)—constructions run in :mod:`geometor.model` with zero floating-point values and export interactive theme-adaptive ``.euclid-graphic`` SVGs.
2. **Archival Parchment Plates**: All five families include publication-grade 200 DPI parchment plates generated reproducibly by ``demos/build_catalog_plates.py``.
3. **Executable Python 3.13 Library**: Every model maps directly to tested functions in :mod:`geometor.primes` (``one_ring``, ``ford``, ``sieves``, ``spirals``, ``gaps``, ``jagged_surface``, ``spectral``, and ``bridges``).
4. **Full Scholarly Provenance**: Every entry cross-links primary treatises, archival papers, biographies, and glossary headwords across ``resources/*.json``.

Table of Contents
-----------------

.. collection::
   :type: family
   :sort: order

Scholarly Apparatus
-------------------

- :doc:`crossroads` — Interactive **"One Integer Across All 23 Worlds"** observatory with the **Master Time Engine** (Beat / Flow / Prime / √t + Reverse + Stage Mode + QHD export), 8 live Rosetta lenses, river-teeth Web Audio, and 13 structural bridges.
- :doc:`03-spirals-and-quadratics/observatory` — Dedicated **Interactive Spiral Galaxy Observatory** across 5 spiral worlds with live turn-angle sweep and residue colorizers.
- :doc:`comparative_table` — Complete side-by-side matrix across all 23 models (domain, algebraic field, complexity, exact symbolic status, and governing module).
- :doc:`../references/index` — Six-lineage bibliography and open-access study library.
- :doc:`../glossary` — Definitions of quadrance, silence product, parabola sieve, spirals, gap bounds, complex primes, and spectral formulas.

.. toctree::
   :hidden:

   crossroads
   comparative_table
