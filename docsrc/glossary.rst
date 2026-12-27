:navigation: header
:order: 15
:nav_title: Glossary

========
Glossary
========

Canonical terms and invariants across ``geometor.primes`` (synchronized with ``resources/glossary.json``):

.. glossary::

   Prime Number
      *ἀριθμὸς πρῶτος (Euclid VII.Def.11).* An integer :math:`p \ge 2` whose only positive divisors are :math:`1` and :math:`p`; equivalently, a beat :math:`t \ge 2` with zero returning ripples in the One Ring circular pool.

   Silence Product
      :math:`\mathcal{R}(t) = \prod_{k=2}^{t-1} 4\sin^2(\pi t / k)`. Mac Baconai’s finite trigonometric primality indicator: strictly positive if and only if :math:`t` is prime. Peaks globally at :math:`p = 67` (:math:`\mathcal{R} \approx 53{,}559`), first drops below :math:`1` at :math:`p = 167`, and decays exponentially thereafter.

   Quadrance
      :math:`Q(A, B) = |A - B|^2`. Wildberger’s Rational Trigonometry invariant measuring squared separation without square roots. On the Euler phase ring, each factor :math:`4\sin^2(\pi t / k)` equals :math:`Q(1, z_k(t))`.

   Sieve of Eratosthenes
      *κόσκινον Ἐρατοσθένους (Nicomachus I.13).* Classical algorithm emitting multiples only from previously uneliminated prime numbers. In the One Ring pool, silence-triggered emission realizes this sieve and counts distinct prime factors :math:`\omega(t)`.

   Parabola Sieve
      *Matiyasevich–Stechkin Visual Sieve (1999).* Geometric sieve on :math:`x = y^2`: every straight chord joining :math:`(i^2, -i)` to :math:`(j^2, j)` for integers :math:`i, j \ge 2` crosses the :math:`x`-axis at the exact composite abscissa :math:`i \cdot j`, leaving primes untouched.

   Ulam Spiral
      *Square Prime Spiral (Stein–Ulam–Wells, 1964).* Counterclockwise mapping of positive integers onto a 2D square lattice starting at :math:`(0, 0)`, revealing diagonal striations governed by prime-rich quadratic polynomials.

   Klauber Triangle
      *Prime Triangle (Klauber, 1932).* Triangular integer layout where row :math:`r` contains :math:`(r - 1)^2 + 1` through :math:`r^2` centered on :math:`r^2 - r + 1`, aligning quadratic prime sequences into straight vertical and diagonal columns.

   Sacks Spiral
      :math:`r = \sqrt{n},\; \theta = 2\pi\sqrt{n}` (*Sacks, 1994*). Continuous Archimedean spiral mapping perfect squares onto the positive horizontal ray. Each full revolution increments :math:`\sqrt{n}` by exactly :math:`1`.

   Andrica's Conjecture
      :math:`\sqrt{p_{n+1}} - \sqrt{p_n} < 1` (*Andrica, 1986*). Open conjecture equivalent to :math:`g_n < 2\sqrt{p_n} + 1`, and geometrically to consecutive primes never skipping a full turn on the Sacks spiral. Known maximum at :math:`n = 4` (:math:`\sqrt{11} - \sqrt{7} \approx 0.67087`).

   Legendre's Conjecture
      Conjecture (1798/1808) stating that at least one prime always lies between consecutive integer squares :math:`n^2` and :math:`(n + 1)^2` for all :math:`n \ge 1`.

   Oppermann's Conjecture
      Strengthening of Legendre’s conjecture (1882) requiring at least one prime in :math:`(n^2, n(n+1))` and at least one in :math:`(n(n+1), (n+1)^2)` for all :math:`n > 1`.

   Brocard's Conjecture
      Conjecture (1904) proposing at least four prime numbers between the squares of any two consecutive odd primes :math:`p_n^2` and :math:`p_{n+1}^2` (:math:`n \ge 2`).

   Firoozbakht's Conjecture
      :math:`p_{n+1}^{1/(n+1)} < p_n^{1/n}` (*1982*). Strong prime-gap conjecture asserting that the sequence of :math:`n`-th roots of the :math:`n`-th primes is strictly decreasing for all :math:`n \ge 1`.

   Gaussian Prime
      Irreducible element of :math:`\mathbb{Z}[i]` (*Gauss, 1832*): either :math:`a, b \ne 0` with :math:`a^2 + b^2` prime, or one coordinate vanishes and the other has prime absolute value congruent to :math:`3 \pmod 4`.

   Gaussian Moat Problem
      Open problem asking whether an infinite sequence of distinct Gaussian primes exists such that every consecutive step has Euclidean length below a fixed constant :math:`k`.

   Eisenstein Prime
      Irreducible element of :math:`\mathbb{Z}[\omega]` (*Eisenstein, 1844*, :math:`\omega = e^{2\pi i/3}`): norm :math:`a^2 - ab + b^2` is prime, or equals :math:`p^2` for a rational prime :math:`p \equiv 2 \pmod 3`.

   Ford Circle
      Circle centered at :math:`(p/q,\; 1/(2q^2))` tangent to the real axis at reduced fraction :math:`p/q` (*Ford, 1938*). Two distinct Ford circles are mutually tangent iff :math:`|ps - qr| = 1`.

   Riemann's Explicit Formula
      Spectral dual of prime counting (*1859*): expresses :math:`\pi(x)` as a smooth main term :math:`\operatorname{li}(x)` corrected by waves oscillating at the imaginary parts :math:`\gamma_n` of the nontrivial zeros :math:`\rho_n = \frac{1}{2} + i\gamma_n` of :math:`\zeta(s)`.

   ATG Solid
      :math:`K_n = \operatorname{conv}\{(k, m, km) : 2 \le k \le m,\; km \le n\}` (*Baconai, 2026*). Three-dimensional convex hull of composite rectangle factorizations decomposed into Roof, B-Fan, and Opposite Shell. For :math:`n \ge 13`, primality equals zero volume gain (:math:`K_n = K_{n-1}`).

   Jagged Surface
      Odd-time waterline profile :math:`z_k(t) = k\bigl(2\lfloor(t/k - 1)/2\rfloor + 1\bigr)` for odd :math:`k = 3, 5, \dots \le \lfloor\sqrt{t}\rfloor + 1` (*Baconai, 2026*), tracking the deepest negative gap :math:`D(t) = \max_k (t - z_k(t))` and non-accumulating roughness :math:`R(t)`.

   Tilted Ruler
      :math:`T(t) = \min_k (z_k(t) + 2k)` (*Baconai, 2026*). Raising the line :math:`z = T - 2k` from below until first contact with the odd jagged profile determines the next occupied odd time (:math:`T(t) > t + 2 \iff t + 2` is prime).

   Hofstadter Butterfly
      *Harper–Bloch Fractal Spectrum (Hofstadter, 1976).* Self-similar energy spectrum of a 2D square-lattice electron in rational magnetic flux :math:`\alpha = p/q`. Its potential :math:`2 - 2\cos(2\pi n/k)` equals the One Ring quadrance factor :math:`4\sin^2(\pi n/k)`, and its major gaps align with Farey/Ford tangency :math:`|ps - qr| = 1`.

   HPIM Residual
      :math:`R(t) = A(t) - L(t)` (*Baconai, 2026*). Geometric difference between continuous hyperbolic area :math:`A(t) = t\ln(t/4) - t + 4` (*Water*) and discrete divisor-lattice count :math:`L(t)` (*Stone*). Every dropped shortfall :math:`\delta_k(n) = n/k - \lfloor n/k\rfloor` is preserved as exact One Ring phase.

   Ford Prime Comb
      *Fresh vs. Eclipsed Slots on the Ford Skyline.* For :math:`1 \le k < n`, slot :math:`k/n` blooms fresh at height :math:`1/(2n^2)` iff :math:`\gcd(k, n) = 1`, and hides beneath an ancestor circle :math:`C(p/d)` otherwise. All :math:`n - 1` slots survive unbroken iff :math:`n` is prime.

   Stern–Brocot Tree
      *Mediant Tree (1858–1861).* Infinite binary tree formed by recursively inserting :math:`(p + r)/(q + s)` between adjacent reduced fractions; maps conformally into Farey geodesics and Ford horocycles inside the Poincaré disk :math:`\mathbb{D}`.

   Mertens Center of Mass
      :math:`M(Q) = \sum_{k=1}^{Q} \mu(k) = \sum_{r \in \mathcal{F}_Q^*} e^{2\pi i r} = \det(R_Q)`. Wrapping every distinct Ford circle base point onto Mac Baconai’s Euler phase ring sums identically to the Mertens function; bounding :math:`M(Q) = O(Q^{1/2+\varepsilon})` is strictly equivalent to the Riemann Hypothesis.

   Polar Prime Galaxy
      :math:`(r, \theta) = (p, p)` radians. Plotting primes in polar coordinates exposes multi-armed galaxies controlled by continued-fraction convergents :math:`m/k \approx 2\pi` (``44/7`` yields 20 prime arms; ``710/113`` yields 280 crystalline rays). By Dirichlet’s theorem, exactly :math:`\varphi(m)` arms remain active indefinitely.

   Vogel Golden Spiral
      :math:`r = \sqrt{n},\; \theta = 2\pi n(2 - \varphi)` (*Vogel, 1979*). Phyllotaxis sunflower embedding using the golden angle (:math:`\approx 137.508^\circ`); primes survive on :math:`\varphi(F_k)` of the :math:`F_k` Fibonacci parastichy arms.

   Modular Cardioid
      :math:`k \mapsto m\cdot k \pmod N` on :math:`S^1`. Times-table chord envelope on the unit circle; prime moduli yield clean bijections and crisp :math:`(m - 1)`-cusp caustics (cardioid at :math:`m = 2`, nephroid at :math:`m = 3`), while primitive roots trace single-orbit webs.

   Primorial Wheel
      :math:`P_k\# = p_1 p_2 \cdots p_k` (``6, 30, 210, 2310``). Concentric modular sieve isolating the :math:`\varphi(P_k\#)` coprime spokes capable of carrying primes :math:`> p_k`; survival decays as :math:`e^{-\gamma}/\ln p_k` by Mertens’s third theorem (1874).

   Apollonian–Ford Strip Gasket
      :math:`b' = 2(b_1 + b_2 + b_3) - b_4` (*Descartes, 1643; Ford, 1938*). Exact integer circle packing filling ``[0, 1] × [0, 1]`` containing every Ford circle :math:`C(p/q)` and interior non-Ford cavities; generalizes to 3D Ford spheres over :math:`\mathbb{Z}[i]`.

   Twin One-Ring Goldbach Mirror
      :math:`\mathcal{R}(t) > 0 \;\land\; \mathcal{R}(2n - t) > 0`. Counter-propagating One Ring pools whose simultaneous double silences enumerate every Goldbach partition :math:`2n = p + q`.

   GUE Level Repulsion
      :math:`P_{\mathrm{GUE}}(s) = (32/\pi^2) s^2 e^{-4s^2/\pi}` (*Montgomery, 1973; Odlyzko, 1987*). Unfolded spacing distribution of Riemann zeta zeros showing :math:`P(0) = 0`, contrasted with uncorrelated Poisson gaps :math:`e^{-s}`.
