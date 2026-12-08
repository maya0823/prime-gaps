#!/usr/bin/env python3
"""
Find consecutive primes up to a limit and report the gaps between them.
Pure Python, standard library only.
"""

import sys


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    return [p for p in range(2, limit + 1) if is_prime(p)]


def prime_gaps(limit: int) -> list[tuple[int, int, int]]:
    """Return list of (prime, next_prime, gap)."""
    primes = primes_up_to(limit)
    if len(primes) < 2:
        return []
    gaps = []
    for i in range(len(primes) - 1):
        p = primes[i]
        q = primes[i + 1]
        gaps.append((p, q, q - p))
    return gaps


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python prime_gaps.py <limit>")
        print("Example: python prime_gaps.py 100")
        sys.exit(1)

    try:
        limit = int(sys.argv[1])
    except ValueError:
        print("Limit must be an integer.")
        sys.exit(1)

    if limit < 2:
        print("Limit must be at least 2.")
        sys.exit(1)

    gaps = prime_gaps(limit)
    if not gaps:
        print(f"No prime pairs up to {limit}.")
        return

    print(f"Prime gaps up to {limit}:")
    max_gap = 0
    max_pair = (0, 0)
    for p, q, g in gaps:
        print(f"{p} -> {q}  gap={g}")
        if g > max_gap:
            max_gap = g
            max_pair = (p, q)

    print()
    print(f"Largest gap: {max_gap} between {max_pair[0]} and {max_pair[1]}")


if __name__ == "__main__":
    main()
