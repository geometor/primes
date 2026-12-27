# GEOMETOR • `primes`

Geometric and symbolic explorations of prime numbers in GEOMETOR

---

## 1. Repository Identity & Archetype

- **Organization**: `geometor` (`GEOMETOR`)
- **Package**: `geometor.primes` (`src/geometor/primes/` — 14 core modules: `one_ring`, `ford`, `sieves`, `spirals`, `gaps`, `jagged_surface`, `hpim`, `hofstadter`, `mertens`, `modular`, `apollonian`, `goldbach`, `spectral`, `bridges`, plus CLI `app`)
- **Catalog Book**: `docsrc/catalog/` (`P.1–P.23` across 5 geometric families + `crossroads.rst` + `03-spirals-and-quadratics/observatory.rst` + `comparative_table.rst` + `resources/catalog_manifest.json`)
- **Interactive Studies**: `docsrc/studies/one_ring/` and `docsrc/studies/jagged_surface/`
- **Archetype**: `code`

---

## 2. Architectural & Editorial Mandates

1. **Python 3.13 & Exact Symbolic Standards**:
   - Every Python module begins with a module docstring followed immediately by `from __future__ import annotations`, built-in generic types (`list`, `dict`, `tuple`, `X | Y`), Google-style docstrings, and an explicit `__all__`.
   - Zero `float` or `sympy.Float` approximations in symbolic geometry constructions.
2. **Clean Module & Documentation Separation (`code`)**:
   - Keep core implementation in `src/geometor/primes/`, automated tests in `tests/`, runnable examples in `demos/`, and Sphinx Foundation documentation in `docsrc/`.

---

## 3. Verification Commands (Offline Sandbox Safe)

```bash
uv run --no-sync pytest
ruff check src tests demos
publish build
```
