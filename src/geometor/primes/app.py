"""Command-line interface for ``geometor.primes``."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from .gaps import verify_andrica
from .one_ring import proper_divisors, silence_product_log

__all__ = [
    "build_parser",
    "main",
    "run",
]


def build_parser() -> argparse.ArgumentParser:
    """Construct the command-line argument parser.

    Returns:
        Configured :class:`argparse.ArgumentParser` instance.
    """
    parser = argparse.ArgumentParser(
        prog="primes",
        description="Geometric and symbolic explorations of prime numbers in GEOMETOR",
    )
    parser.add_argument(
        "--check",
        type=int,
        default=13,
        help="Inspect One Ring return divisors / ln R(t) at beat t (default: 13).",
    )
    parser.add_argument(
        "--andrica-max",
        type=int,
        default=100,
        help="Verify Andrica's conjecture up to prime index n (default: 100).",
    )
    return parser


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the command-line workflow.

    Args:
        argv: Optional sequence of CLI arguments (defaults to empty list when ``None``).

    Returns:
        Exit code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else [])

    t = max(2, int(args.check))
    divs = proper_divisors(t)
    log_r = silence_product_log(t)
    if log_r is None:
        print(f"One Ring beat t={t}: COMPOSITE, returning divisors={divs}")
    else:
        print(f"One Ring beat t={t}: SILENT (PRIME), ln R({t})={log_r:.4f}")

    ok, argmax_n, max_diff = verify_andrica(max(1, int(args.andrica_max)))
    status = "HOLDS" if ok else "FAILS"
    print(f"Andrica (1..{args.andrica_max}): {status}, max={max_diff:.6f} at n={argmax_n}")
    return 0


def main() -> None:
    """Console-script entry point."""
    raise SystemExit(run())
