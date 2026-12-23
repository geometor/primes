:navigation: header
:order: 10
:nav_title: References
:breadcrumb_title: References
:kicker: Primary Sources & Conjectures · Six Lineages
:description: Curated bibliography spanning Euclid, Eratosthenes, Euler, Andrica, Ulam, Sacks, Klauber, Matiyasevich–Stechkin, Gauss, Eisenstein, Ford, Wildberger, and Riemann.

Scholarly References & Source Catalog
=====================================

A curated bibliography of primary sources, geometric constructions, conjectures, and visual sieves informing ``geometor.primes``—organized into six interconnected lineages.

I. Classical Foundations & Sieves
---------------------------------

* **Euclid** (*c.* 300 BCE) — *Elements*, Book VII (Def. 11: definition of prime) and Book IX (Prop. 20: infinitude of primes). Sister archive: `geometor/euclid <https://geometor.github.io/euclid/>`_.
* **Eratosthenes of Cyrene** (*c.* 240 BCE) & **Nicomachus of Gerasa** (*c.* 100 CE) — *Introductio Arithmetica*, I.13 (earliest surviving account of the Sieve of Eratosthenes). Sister archive: `geometor/nicomachus <https://geometor.github.io/nicomachus/>`_.
* **Leonhard Euler** (1737) — *Variae observationes circa series infinitas* (Euler product linking :math:`\zeta(s)` to primes); and Euler’s prime-generating quadratic :math:`n^2 + n + 41` (1772). Sister archive: `geometor/euler <https://geometor.github.io/euler/>`_.

II. Prime Gaps & Square-Root Bounds (Andrica Family)
----------------------------------------------------

Implemented in ``geometor.primes.gaps`` (``andrica_diff_exact``, ``andrica_gap_bound``, ``verify_andrica``, ``verify_legendre``, ``verify_oppermann``, ``verify_firoozbakht``):

* **Dorin Andrica** (1986) — *"Note on a conjecture in prime number theory"*, *Studia Universitatis Babeș-Bolyai Mathematica*, **31**\ (4), pp. 44–48.
  Conjecture: :math:`\sqrt{p_{n+1}} - \sqrt{p_n} < 1` for all :math:`n \ge 1` (equivalently :math:`g_n < 2\sqrt{p_n} + 1`). Attains its known global maximum at :math:`n = 4` (:math:`p_4 = 7, p_5 = 11`: :math:`\sqrt{11} - \sqrt{7} \approx 0.67087`).
  **Geometric bridge:** on the **Sacks spiral** (:math:`r = \sqrt{n},\; \theta = 2\pi\sqrt{n}`), each full revolution increases :math:`\sqrt{n}` by exactly :math:`1`—so Andrica’s conjecture states that *consecutive primes never skip an entire turn of the Sacks spiral*.
* **Adrien-Marie Legendre** (1798 / 1808) — *Essai sur la théorie des nombres*. At least one prime between :math:`n^2` and :math:`(n+1)^2` for every :math:`n \ge 1`.
* **Ludvig Oppermann** (1882) — *Om nogle til Primtallenes Theori henhørende Sætninger*. At least one prime in :math:`(n^2, n(n+1))` and one in :math:`(n(n+1), (n+1)^2)` for every :math:`n > 1` (strictly stronger than Legendre’s conjecture).
* **Henri Brocard** (1904) — At least four primes between :math:`p_n^2` and :math:`p_{n+1}^2` for every :math:`n \ge 2`.
* **Farideh Firoozbakht** (1982) — Conjecture that :math:`p_n^{1/n}` is strictly decreasing for all :math:`n \ge 1` (equivalent in log space to :math:`\ln(p_{n+1})/(n+1) < \ln(p_n)/n`).
* **Harald Cramér** (1936) — *"On the order of magnitude of the difference between consecutive prime numbers"*, *Acta Arithmetica* **2**, pp. 23–46. Probabilistic random model predicting :math:`g_n = O((\ln p_n)^2)`.
* **Mac Baconai** (2026) — *"ATG Andrica / The jagged surface"* (29-page geometric research notebook & standalone 3D HTML simulator). Reformulates Andrica’s bound via the convex hull :math:`K_n = \operatorname{conv}\{(k,m,km)\}`, the proved one-sixth deficit bound :math:`T(n) - V(n) < B(n)/6`, the exact integer ruler :math:`H = \lfloor p/\lfloor\sqrt{p}\rfloor\rfloor`, and the odd-time jagged surface & tilted ruler. See :doc:`../studies/jagged_surface/index`.

III. Spirals & Quadratic Lattices (Ulam Family)
-----------------------------------------------

Implemented in ``geometor.primes.spirals`` (``ulam_coords``, ``klauber_coords``, ``sacks_polar_exact``):

* **Laurence M. Klauber** (1932) — Triangular arrangement placing row :math:`r` from :math:`(r-1)^2 + 1` to :math:`r^2` centered on :math:`r^2 - r + 1`. Predates the Ulam spiral by 31 years; turns Euler-type quadratics into vertical and diagonal columns.
* **M. L. Stein, Stanisław M. Ulam & Mark B. Wells** (1964) — *"A Visual Display of Some Properties of the Distribution of Primes"*, *American Mathematical Monthly* **71**\ (5), pp. 516–520. Los Alamos MANIAC oscilloscope plots of up to 65,000 integers on a square spiral; popularized by **Martin Gardner**, *"Mathematical Games"*, *Scientific American*, March 1964.
* **Robert Sacks** (1994) — *Number Spiral* (:math:`r = \sqrt{n},\; \theta = 2\pi\sqrt{n}`). Maps perfect squares onto the positive real ray and quadratic polynomials onto smooth sweeping Archimedean arcs; directly encodes Andrica’s conjecture geometrically.
* **G. H. Hardy & J. E. Littlewood** (1923) — *"Some problems of 'Partitio numerorum'; III"*, *Acta Mathematica* **44**, pp. 1–70 (Conjecture F on asymptotic prime densities of quadratic polynomials, explaining why certain Ulam/Sacks diagonals are dramatically prime-rich).

IV. Projective, Parabolic & Wave Sieves
---------------------------------------

Implemented in ``geometor.primes.sieves`` and ``geometor.primes.one_ring``:

* **Yuri Matiyasevich & Boris Stechkin** (1999) — *"A Visual Sieve for Prime Numbers"* (published online Feb. 14, 1999; rooted in Matiyasevich’s 1971 *Kvant* parabolic nomogram). Chords joining :math:`(i^2, -i)` and :math:`(j^2, j)` on the parabola :math:`x = y^2` cross the :math:`x`-axis at exact composite abscissae :math:`i \cdot j`, leaving prime points untouched.
* **Mac Baconai** (2026) — *"One Ring to Rule Them All: A Geometric Proof of the Emergence of Prime Numbers"* and *"A Mathematician and an Architect"*. Circular-pool wave model yielding primes as silent beats via :math:`\mathcal{R}(t) = \prod_{k=2}^{t-1} 4\sin^2(\pi t / k) > 0`. See :doc:`../studies/one_ring/index`.
* **Norman J. Wildberger** (2005) — *Divine Proportions: Rational Trigonometry to Universal Geometry*. Supplies exact *quadrance* :math:`Q(1, z_k) = |1 - z_k|^2 = 4\sin^2(\pi t / k)` and *spread* invariants used throughout GEOMETOR. Sister archive: `geometor/wildberger <https://geometor.github.io/wildberger/>`_.

V. Complex Prime Lattices & Circle Packings
-------------------------------------------

Implemented in ``geometor.primes.spirals`` (``is_gaussian_prime``, ``is_eisenstein_prime``):

* **Carl Friedrich Gauss** (1832) — *Theoria residuorum biquadraticorum, Commentatio secunda* (Gaussian integers :math:`\mathbb{Z}[i]`, plus Gauss–Wantzel compass-and-straightedge constructibility of regular :math:`k`-gons via Fermat primes). Sister archive: `geometor/gauss <https://geometor.github.io/gauss/>`_.
* **Basil Gordon** (1962) & **Ellen Gethner, Stan Wagon & Brian D. Wick** (1998) — *"A Stroll Through the Gaussian Primes"*, *American Mathematical Monthly* **105**\ (4), pp. 327–337 (MAA Chauvenet Prize, 2001). Formalizes the *Gaussian Moat* problem: whether one can walk to infinity in :math:`\mathbb{Z}[i]` stepping exclusively between Gaussian primes with bounded step length.
* **Gotthold Eisenstein** (1844) — Hexagonal Eisenstein integers :math:`\mathbb{Z}[\omega]` (:math:`\omega = e^{2\pi i/3}`, norm :math:`a^2 - ab + b^2`).
* **Lester R. Ford** (1938) — *"Fractions"*, *American Mathematical Monthly* **45**\ (9), pp. 586–601. Introduces Ford circles (radius :math:`1/(2q^2)` tangent at :math:`p/q`), uniting Farey sequences, reduced fractions, and Apollonian tangency.

VI. Spectral & Analytic Duals
-----------------------------

* **Bernhard Riemann** (1859) — *"Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse"*, *Monatsberichte der Berliner Akademie*. Introduces the Riemann zeta function :math:`\zeta(s)` and the explicit formula expressing :math:`\pi(x)` via waves oscillating at the imaginary parts :math:`\gamma_n` of nontrivial zeros :math:`\rho_n = \frac{1}{2} + i\gamma_n`—the spectral dual to time-space sieves.
* **Jacques Hadamard** & **Charles Jean de la Vallée Poussin** (1896) — Independent proofs of the Prime Number Theorem (:math:`\pi(x) \sim x / \ln x`).
* **Yitang Zhang** (2013), **James Maynard** (2015) & **Polymath8 / Terence Tao** — Breakthroughs establishing finite bounded gaps between infinitely many primes (:math:`\liminf_{n\to\infty} (p_{n+1} - p_n) \le 246`).

Open-Access Study Library & Canonical Registries
--------------------------------------------------

Structured machine-readable registries live in ``resources/`` (version-controlled JSON) alongside git-ignored primary PDFs and manuscript scans:

* **Canonical Registries (git-tracked):** ``resources/persons.json`` (25 mathematicians & contributors), ``resources/citations.json`` (25 primary & journal citations), ``resources/concordance.json`` (``geometor.concordance.v2`` cross-corpus links to ``euclid``, ``nicomachus``, ``euler``, ``gauss``, ``wildberger``, ``phyllotaxis``, and ``divine``), ``resources/glossary.json`` (21 terms), ``resources/catalog_manifest.json`` (13 models), and ``resources/sources.json`` (local study manifest).
* **Collected Open-Access PDFs (git-ignored under ``resources/pdfs/``):**

  * **Riemann (1859, trans. David R. Wilkins)** — `Wilkins Translation (Clay Math Institute, 10 pp.) <https://www.claymath.org/wp-content/uploads/2023/04/Wilkins-translation.pdf>`_
  * **Marek Wolf (2010)** — `A Note on the Andrica Conjecture (arXiv:1010.3945, 8 pp.) <https://arxiv.org/abs/1010.3945>`_
  * **Matt Visser (2018)** — `Strong version of Andrica's conjecture (arXiv:1812.02762, 11 pp.) <https://arxiv.org/abs/1812.02762>`_
  * **Harry K. Hahn (2008)** — `The distribution of prime numbers on the square root spiral (arXiv:0801.1441, 44 pp.) <https://arxiv.org/abs/0801.1441>`_
  * **Terence Tao (2005)** — `The Gaussian primes contain arbitrarily shaped constellations (arXiv:math/0501314, 58 pp.) <https://arxiv.org/abs/math/0501314>`_
  * **Siddharth Prasad (2014)** — `Walks on Primes in Imaginary Quadratic Fields (arXiv:1412.2310, 14 pp.) <https://arxiv.org/abs/1412.2310>`_

* **Manuscript Scans & Notebooks (git-ignored under ``resources/mac_baconai/``):** Mac Baconai’s two original *One Ring* pages (*One Ring to Rule Them All* & *A Mathematician and an Architect*, 2026) and his 29-page *ATG Andrica / The jagged surface* PDF (also published as a downloadable edition at :doc:`../studies/jagged_surface/index`).

Candidate Next Additions
------------------------

* **Calkin–Wilf & Stern–Brocot Trees** — Exact rational navigation and prime-denominator symmetry.
* **Hardy–Wright** (*An Introduction to the Theory of Numbers*) — Standard cross-reference for multiplicative functions :math:`\tau(n)` and :math:`\omega(n)`.
* **Jeffrey C. Lagarias** (ed.) — *The Ultimate Challenge: The 3x+1 Problem* & works on Farey fractions / Riemann equivalence.
* **J. H. Conway & R. K. Guy** (*The Book of Numbers*, 1996) — Geometric illustrations of figurate numbers and primes.
