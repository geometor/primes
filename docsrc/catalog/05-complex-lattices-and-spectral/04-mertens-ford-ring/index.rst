:type: construction
:order: 4
:canonical_id: P.16
:canonical_name: mertens_ford_ring
:excerpt: Wrapping every distinct Farey/Ford fraction p/q in F_Q onto the Euler phase ring e^{2πi·p/q} sums exactly to the Mertens function M(Q) = Σ μ(k) = det(R_Q). Staying inside O(Q^{1/2+ε}) is strictly equivalent to the Riemann Hypothesis.
:categories: 05-complex-lattices-and-spectral
:tags: mertens, redheffer, ford-circles, one-ring, riemann-hypothesis

.. _mertens_ford_ring:
.. _P.16:

P.16 · Redheffer Matrix & Mertens Center of Mass
================================================

**Canonical**: ``mertens_ford_ring`` | **Originators**: :person:`Franz Mertens <franz-mertens>`, :person:`Raymond Redheffer <raymond-redheffer>`, :person:`Lester R. Ford Sr. <lester-r-ford>` & :person:`Mac Baconai <mac-baconai>` | **Date**: 1897–2026 | **Domain**: :math:`S^1` / :math:`M_n(\mathbb{Z})` | **Module**: :mod:`geometor.primes.mertens`

.. enunciation::

   By Ramanujan’s sum identity, summing the primitive :math:`q`-th roots of unity yields the Möbius function :math:`\mu(q)`. Collecting every distinct :term:`Ford circle <ford-circle>` base point :math:`r = p/q \in \mathcal{F}_Q \setminus \{0\}` wrapped onto Mac Baconai’s Euler phase ring (:doc:`P.2 <../../01-wave-and-circle-sieves/02-one-ring-phase/index>`) gives the exact vector sum:

   .. math::

      \sum_{\substack{r \in \mathcal{F}_Q \\ 0 < r \le 1}} e^{2\pi i r}
      \;=\; \sum_{k=1}^{Q} \mu(k)
      \;=\; M(Q)
      \;=\; \det(R_Q),

   where :math:`R_Q` is the :math:`Q \times Q` Redheffer divisibility matrix (:math:`R_{ij} = 1` iff :math:`j = 1` or :math:`i \mid j`). By Littlewood’s theorem, the **Riemann Hypothesis** is strictly equivalent to :math:`M(Q) = O(Q^{1/2 + \varepsilon})`—that is, the center of mass of all Ford circles wrapped around the One Ring staying balanced inside the :math:`\sqrt{Q}` halo.

.. image:: mertens_ford_ring_plate.png
   :alt: P.16 — Ford circles wrapped on the One Ring summing to Mertens M(12) = -2 alongside M(Q) inside the sqrt(Q) RH envelope
   :width: 100%

Exact Verification Certificate
------------------------------

.. list-table:: Machine-Verified Algebraic Identities
   :widths: 34 66
   :header-rows: 1

   * - Invariant
     - Verified Value
   * - Redheffer Determinant
     - :math:`\det(R_n) = M(n)` exact in SymPy for ``n = 1..14``
   * - Farey Exponential Sum
     - :math:`|\sum_{\mathcal{F}_Q^*} e^{2\pi i r} - M(Q)| < 10^{-11}` for ``Q ∈ {1, 2, 5, 10, 15, 25}``
   * - Example Balance (:math:`Q = 12`)
     - ``M(12) = -2`` (net leftward pull on the One Ring)
   * - Analytic Equivalence
     - :math:`M(Q) = O(Q^{1/2+\varepsilon}) \iff` Riemann Hypothesis

Python Snippet
--------------

.. code-block:: python

   from geometor.primes import farey_exponential_sum, mertens_M, redheffer_matrix

   assert mertens_M(12) == -2
   assert int(redheffer_matrix(12).det()) == -2
   assert abs(farey_exponential_sum(25) - mertens_M(25)) < 1e-11

Attribution & Cross-References
------------------------------

- **Primary Sources**: :cite:`Mertens (1897) <mertens-1897>` · :cite:`Redheffer (1977) <redheffer-1977>` · :cite:`Fractions (Ford, 1938) <ford-1938>`
- **Concepts**: :term:`Mertens Center of Mass <mertens-center-of-mass>` · :term:`Ford Circle <ford-circle>` · :term:`Riemann’s Explicit Formula <riemann-explicit-formula>`
