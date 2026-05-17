"""FizzBuzz implementation with a small CLI."""
from __future__ import annotations

import sys


def fizzbuzz(n: int) -> str:
    """Return the FizzBuzz string for ``n``.

    ``n`` must be an integer in the inclusive range [1, 100]. ``bool`` is
    rejected explicitly because it is a subclass of ``int`` in Python.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an int")
    if n < 1 or n > 100:
        raise ValueError("n must be between 1 and 100")

    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python fizzbuzz.py <n>", file=sys.stderr)
        return 2
    try:
        n = int(argv[1])
    except ValueError:
        print(f"error: '{argv[1]}' is not an integer", file=sys.stderr)
        return 2
    try:
        print(fizzbuzz(n))
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
