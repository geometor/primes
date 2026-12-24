:date: 26.358-060500
:author: phi ARCHITECT & Gnomon
:type: log
:categories: release
:tags: ford-circles, hpim, hofstadter, crossroads, release

Release ``geometor.primes`` v0.4.0: Ford Circle Rosetta Stone
==============================================================

*December 24, 2026* — Unites **Ford Circles** (``P.3``), **One Ring** (``P.1–P.2``), Mac Baconai’s **HPIM-ATG-3D Stone & Water conservation** (``P.13``), and **Hofstadter’s Butterfly** (``P.14``) inside the upgraded 14-world **Crossroads Observatory** (:doc:`../../catalog/crossroads`).

Highlights
----------

* **Ford Circle Correspondence (``geometor.primes.ford``)**: Added ``ford_prime_comb`` (fresh vs. ancestor-eclipsed skyline slots; unbroken iff :math:`n` is prime) and ``ford_water_drops`` (every shortfall / One Ring phase :math:`\delta_k(n)` perched on its own Ford circle; zero returns on :math:`C(0/1)` iff :math:`n` is prime).
* **HPIM Stone & Water Engine (``geometor.primes.hpim``)**: Implemented continuous area :math:`A(t) = t\ln(t/4) - t + 4`, symmetric Dirichlet lattice count :math:`L(t)`, plateau jump :math:`J(n)`, geometric residual :math:`R(t) = A(t) - L(t)`, logarithmic flattening :math:`(u, v) = (\ln k, \ln m)`, Page 8 exact conservation identity (verified ``< 1e-12``), and zero-float ``build_hpim_stone_water_model``.
* **Hofstadter’s Butterfly & Catalog ``P.14`` (``geometor.primes.hofstadter``)**: Modeled Harper’s shifted Bloch potential :math:`2 - 2\cos(2\pi n/k) = 4\sin^2(\pi n/k)` (algebraically identical to One Ring quadrance), Chambers band-edge solver, and Farey/Ford tangent gap triples :math:`|ps - qr| = 1`.
* **Crossroads Observatory & Archival Plates**: Added full-width interactive **Ford Circle Rosetta Canvas** (``Prime Comb``, ``Water Drops``, ``Butterfly & 4sin²``), live HPIM ``L / R / J`` readouts, three new 200 DPI parchment plates (``bridge_04_ford_rosetta.png``, ``bridge_05_stone_water_hpim.png``, ``hofstadter_ford_plate.png``), and exact symbolic ``hpim_stone_water_113.svg``.
* **Verification**: ``pytest`` 15 passed, ``ruff check`` clean across ``src``, ``tests``, and ``demos/build_bridge_plates.py``, ``publish build`` succeeded with **0 warnings**.
