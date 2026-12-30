:type: log
:date: 2026-12-30
:tags: study, gap-triangles, pythagorean, rational-trigonometry, aura, baconai

Release v0.11.0 — Study #4: Prime-Gap Triangles & Combined Auras
================================================================

Inspired by **Mac Baconai’s** *“4 primes, 3 edges as one triangle and circle with a combined aura”* and *“Pisagor 3-4-5”* spark (plus **phi ARCHITECT’s** *“we paint with it”*), **Study #4** censuses all **100,017** consecutive 4-odd-prime windows up to :math:`p = 1{,}299{,}989`:

- **Unique Equable Theorem:** ``(6, 8, 10)`` (first at ``(677, 683, 691, 701)``) is the **#2 most common closed prime-gap triangle** (``1,206`` hits) and the **only equable consecutive prime-gap triangle in all of mathematics** (:math:`\Delta = 24 = P`).
- **Closure Surplus:** Real primes close ``31.97%`` of triangles vs. ``25.0%`` for random Cramér gaps.
- **Mod-6 Equilateral Theorem:** Every equilateral ``(g, g, g)`` with :math:`p_0 > 3` obeys :math:`6 \mid g` (first at ``251..269``).
- **Combined Aura Correlation:** Composite proper-divisor hits :math:`\sum(\tau(m)-2)` inside ``(p₀, p₃)`` correlate at ``r = 0.962`` with Perimeter and ``r = 0.860`` with Area.

See :doc:`../../studies/gap_triangles/index` for the live interactive Triangle-Aura Explorer, 220 DPI dark-observatory plates, and :mod:`geometor.primes.gap_triangles` exact symbolic verification.
