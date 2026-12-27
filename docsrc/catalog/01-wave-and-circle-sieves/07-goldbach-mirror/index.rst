:type: construction
:order: 7
:canonical_id: P.22
:canonical_name: goldbach_mirror
:title: Goldbach Comet & Twin One-Ring Mirror
:subtitle: Counter-Propagating Wave Pools & Double-Silence Chords
:family: 01-wave-and-circle-sieves
:featured_image: catalog/01-wave-and-circle-sieves/07-goldbach-mirror/goldbach_comet_plate.png
:featured_image_alt: Goldbach Comet and Twin One-Ring Mirror double-silence chords at 2n = 100
:kicker: P.22 · Family 01 · Goldbach (1742) & Hardy–Littlewood (1923)
:description: Counter-propagating One Ring pools (t forward, 2n − t backward) turn Goldbach partitions 2n = p + q into simultaneous double-silence chords.

P.22 · Goldbach Comet & Twin One-Ring Mirror
============================================

.. image:: goldbach_comet_plate.png
   :alt: Goldbach Comet g(2n) for 2n <= 4000 colored mod 6 with Hardy-Littlewood base envelope and Twin One-Ring Mirror at 2n = 100
   :align: center
   :width: 100%

Twin Counter-Rotating Pools
---------------------------

Running two copies of :person:`Mac Baconai <mac-baconai>`’s One Ring (**P.1**) in opposition — beat :math:`t` forward and beat :math:`2n - t` backward — converts **Goldbach’s conjecture** (:math:`2n = p + q`) into a purely acoustic-geometric condition:

.. math::

   \mathcal{R}(t) > 0 \quad \text{and} \quad \mathcal{R}(2n - t) > 0 \quad \Longleftrightarrow \quad (t,\, 2n - t) \text{ is a Goldbach double-silence chord.}

At :math:`2n = 100`, exactly **6** double silences ring clear: ``3+97``, ``11+89``, ``17+83``, ``29+71``, ``41+59``, and ``47+53``.

The Hardy–Littlewood Comet
--------------------------

Plotting :math:`g(2n)` across even integers up to :math:`4{,}000` exposes sharp horizontal bands stratified by :math:`2n \bmod 6`: multiples of :math:`6` sit roughly twice as high because the singular-series factor :math:`(p - 1)/(p - 2)` boosts :math:`p = 3` by a factor of :math:`2`, floating above the smooth base envelope :math:`C_2 \cdot 2n / (\ln 2n)^2`.

Implemented in :mod:`geometor.primes.goldbach` (``goldbach_pairs``, ``goldbach_count``, ``goldbach_comet_series``, ``twin_ring_mirror_silence``, ``goldbach_hardy_littlewood_estimate``).

Cross-Links
-----------

- :doc:`../01-one-ring-pool/index` (**P.1**) — Forward silence product :math:`\mathcal{R}(t)`.
- :doc:`../../02-parabolic-and-classical-sieves/03-primorial-wheel/index` (**P.20**) — Why :math:`2n \equiv 0 \pmod{6}` doubles pair density.
- :doc:`../../crossroads` — Live **Goldbach Mirror** Rosetta lens & **Bridge 12**.
