:type: construction
:order: 3
:canonical_id: P.20
:canonical_name: primorial_wheel
:excerpt: Wrapping integers around concentric primorial moduli P_k# = 6, 30, 210, 2310 isolates the φ(P_k#) coprime spokes capable of carrying primes > p_k, exposing the exact sieve engine behind ghost corridors and Mertens's third theorem.
:categories: 02-parabolic-and-classical-sieves
:tags: primorial, wheel-sieve, eratosthenes, mertens, totient

.. _primorial_wheel:
.. _P.20:

P.20 · Concentric Primorial Wheel Sieves
========================================

**Canonical**: ``primorial_wheel`` | **Originator**: Eratosthenes · :person:`Franz Mertens <mertens-1874>` | **Date**: 1874 | **Domain**: :math:`\mathbb{Z} / P_k\#\mathbb{Z}` | **Module**: :mod:`geometor.primes.modular`

.. enunciation::

   Wrap the natural numbers around the **primorial wheel** :math:`P_k\# = p_1 p_2 \cdots p_k` (:math:`6, 30, 210, 2310, \dots`). Every spoke sharing a factor with :math:`P_k\#` is permanently eliminated after one sweep, leaving exactly :math:`\varphi(P_k\#) = \prod_{i=1}^{k}(p_i - 1)` active coprime rails—explaining the dark **ghost corridors** visible in Polar Prime Galaxies (**P.17**) and Fibonacci sunflowers (**P.18**). By **Mertens’s third theorem**, spoke survival decays as :math:`e^{-\gamma} / \ln p_k`.

.. image:: primorial_wheel_plate.png
   :alt: P.20 — Concentric Primorial Wheels (6, 30, 210) paired with Mertens third theorem decay curve
   :width: 100%

Exact Symbolic :math:`P_2\# = 6` Hexagon
----------------------------------------

Constructed in :mod:`geometor.model` with zero floating-point values inside :math:`\mathbb{Q}(\sqrt{3})` via ``build_primorial_wheel_model(2)``—isolating the twin-prime rails ``r_1`` and ``r_5`` (:math:`6k \pm 1`).

.. picture:: primorial_wheel_6.svg
   :alt: Exact zero-float Explorer SVG of the P_2# = 6 Primorial Wheel in Q(sqrt(3))

Primorial Survival Table
------------------------

.. list-table:: Exact Spoke Survival :math:`\varphi(P_k\#) / P_k\#`
   :widths: 12 12 16 16 18 26
   :header-rows: 1

   * - :math:`k`
     - :math:`p_k`
     - :math:`P_k\#`
     - Active Spokes
     - Exact Survival
     - Mertens :math:`e^{-\gamma}/\ln p_k`
   * - 1
     - 2
     - 2
     - 1
     - 50.0%
     - 81.0%
   * - 2
     - 3
     - 6
     - **2** (``6k±1``)
     - **33.3%**
     - 51.1%
   * - 3
     - 5
     - 30
     - **8**
     - **26.7%**
     - 34.9%
   * - 4
     - 7
     - 210
     - **48**
     - **22.9%**
     - 28.9%
   * - 5
     - 11
     - 2,310
     - **480**
     - **20.8%**
     - 23.4%

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import build_primorial_wheel_model, primorial, primorial_wheel_spokes

   assert [primorial(k) for k in range(1, 5)] == [2, 6, 30, 210]
   assert primorial_wheel_spokes(4)["totient"] == 48
   wheel_6 = build_primorial_wheel_model(2)  # zero floats, Q(sqrt(3))

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Mertens (1874) <mertens-1874>`, :cite:`Nicomachus Introductio I.13 <nicomachus-introductio>`
- **Related Models**: :doc:`../01-eratosthenes-sieve/index` (``P.4``) · :doc:`../../01-wave-and-circle-sieves/05-modular-cardioids/index` (``P.19``) · :doc:`../../crossroads`
- **Concepts**: :term:`Primorial Wheel <primorial-wheel>` · :term:`Sieve of Eratosthenes <sieve-of-eratosthenes>`
