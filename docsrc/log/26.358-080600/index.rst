:date: 26.358-080600
:author: phi ARCHITECT & Gnomon
:type: log
:categories: release
:tags: dark-mode, ui, fullscreen, stone-water, release

Release ``geometor.primes`` v0.5.0: Dark Observatory & Fullscreen Applets
=========================================================================

*December 24, 2026* — Unifies every plate, Explorer SVG, and interactive applet in **Dark Observatory Mode**, centers all embedded layouts cleanly, adds fullscreen support across all four applets, and bundles Mac Baconai’s companion **ATG / Stone & Water — Continuous Water Surface** simulator offline.

Highlights
----------

* **Unified Dark Observatory Graphics (23 Plates + 9 Explorer SVGs)**: Migrated ``demos/build_bridge_plates.py``, ``demos/build_catalog_plates.py``, and ``demos/one_ring_plates.py`` to one cohesive dark palette (``#0e1217`` / ``#141a22`` with crisp ivory, gold, cyan, rose, and emerald accents), switched every Explorer SVG to ``theme="dark"``, fixed hidden pastel fills, and boosted ``Contacts c(t)`` bar contrast on ``atg_jagged_surface_plate.png``.
* **Centered Layout & Crossroads Contrast Fixes**: Added shared rules in ``docsrc/_static/css/custom.css`` centering applets, figures, images, and Explorer SVGs; locked ``#crossroads-app`` and ``#one-ring-app`` strictly to Dark Mode by default; brightened Ford/Sacks/jagged canvas strokes; and forced dark input styling on ``input[type="number"]`` and ``select`` controls.
* **Fullscreen Support Across All 4 Applets**: Added native ``requestFullscreen()`` controls (with ``allowfullscreen`` iframe framing and automatic resize redraws) to **Crossroads**, **One Ring**, **ATG Andrica 3D Solid**, and **ATG / Stone & Water — Continuous Water Surface**.
* **Mac’s Continuous Water Surface & PDF Links**: Bundled ``ATG_Continuous_Water_Surface.html`` offline at ``docsrc/_static/simulations/atg_continuous_water_surface.html``, embedded it inside :doc:`../../studies/jagged_surface/index`, and linked the 29-page Research Notebook PDF prominently beside the simulators and Crossroads Bridge 5.
* **Next Creative Horizon**: Developing a signature presentation graphic style, exploratory UI language, and unified instruments for controlling time across all 14 geometric prime worlds.
