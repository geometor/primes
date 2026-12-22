:navigation: footer
:order: 10
:nav_title: Usage
:kicker: Python 3.13 Symbolic API & CLI
:description: Build exact rational pools, parabola sieves, prime spirals, and square-root gap verifications in Python.

=====
Usage
=====

Run the ``primes`` CLI or call ``geometor.primes`` directly in Python 3.13 (zero-float symbolic geometry via ``SymPy`` and ``geometor.model``):

Quick Start (Python)
--------------------

.. code-block:: python

   from geometor.primes import (
       build_parabola_sieve_model,
       build_phase_model,
       build_pool_model,
       is_gaussian_prime,
       proper_divisors,
       silence_product_log,
       ulam_coords,
       verify_andrica,
   )

   # One Ring at beat 12 (composite) vs beat 13 (prime silence)
   print(proper_divisors(12))      # [2, 3, 4, 6]
   print(silence_product_log(13))  # 6.5657... (ln R(13) > 0)
   pool_12 = build_pool_model(12)
   phase_13 = build_phase_model(13)

   # Matiyasevich-Stechkin parabola sieve (x = y^2)
   parabola = build_parabola_sieve_model(12)

   # Spirals, complex primes & Andrica's conjecture
   print(ulam_coords(13))          # (-2, 1)
   print(is_gaussian_prime(1, 1))  # True
   print(verify_andrica(1000))     # (True, 4, 0.670873...)

CLI & Verification Gates
------------------------

.. code-block:: bash

   primes --check 13 --andrica-max 500
   uv run --no-sync pytest
   ruff check src tests demos
   publish build
