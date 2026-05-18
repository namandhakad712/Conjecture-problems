#!/usr/bin/env python
"""
search_001.py - BASE-3 GENERATION + FILTER
Strategy: Generate numbers from binary strings interpreted in base 3,
then test base-5 and base-7 digit constraints.

For k-bit binary string → n = sum(b_i * 3^i)
Range: 0 to 3^k - 1 (approximately)
Candidate count: 2^k

This is the most natural approach because:
- Base 3 has the most restrictive allowed/total digit ratio (2/3) but
  the fastest-growing base, so digit positions are fewer.
- We generate ALL numbers satisfying the base-3 constraint, then filter.
"""

import sys
import math
import time

def base_digits(n, b):
    """Return list of digits of n in base b (least significant first)."""
    digits = []
    while n > 0:
        digits.append(n % b)
        n //= b
    return digits

def check_base(n, b, max_digit):
    """Check if all base-b digits of n are <= max_digit."""
    while n > 0:
        if n % b > max_digit:
            return False
        n //= b
    return True

def check_all(n):
    """Check if n satisfies all three digit constraints."""
    return (check_base(n, 3, 1) and
            check_base(n, 5, 2) and
            check_base(n, 7, 3))

def generate_from_base3(max_k, verbose=True):
    """
    Generate numbers from binary strings as base-3 numbers.
    For each k from 1 to max_k, enumerate all 2^k binary strings.
    """
    found = []
    total_checked = 0

    for k in range(1, max_k + 1):
        k_count = 0
        for bits in range(2 ** k):
            # Interpret bits as base-3 digits (bit i -> digit at position i)
            n = 0
            temp = bits
            mult = 1
            for _ in range(k):
                if temp & 1:
                    n += mult
                temp >>= 1
                mult *= 3

            total_checked += 1
            if check_base(n, 5, 2) and check_base(n, 7, 3):
                if check_base(n, 3, 1):  # Redundant but explicit
                    found.append(n)
                    k_count += 1

        if verbose and k_count > 0:
            max_n = 3 ** k - 1
            density = k_count / (2 ** k) * 100
            print(f"k={k:2d}  n≤{max_n:15,d}  found={k_count:5d}  "
                  f"candidates={2**k:12,d}  density={density:.4f}%")

    return found

def main():
    max_k = 15  # Up to 3^15 ≈ 14 million, 2^15 = 32,768 candidates

    print("=" * 60)
    print("SEARCH 001: Base-3 Enumeration + Filter")
    print("Strategy: Binary strings → base-3 → filter bases 5,7")
    print(f"Max k = {max_k} (n ≤ {3**max_k:,})")
    print("=" * 60)
    print()

    start = time.time()
    found = generate_from_base3(max_k)
    elapsed = time.time() - start

    print()
    print(f"Total found: {len(found)}")
    print(f"Time: {elapsed:.3f}s")

    # Print first 50 and last 10
    print(f"\nFirst 50 matches: {found[:50]}")
    if len(found) > 60:
        print(f"Last 10 matches: {found[-10:]}")

    # Save to file
    with open("experiments/exp_001_results.txt", "w") as f:
        for n in found:
            f.write(f"{n}\n")

    print(f"\nResults saved to experiments/exp_001_results.txt")
    print(f"Found {len(found)} numbers satisfying all constraints.")

if __name__ == "__main__":
    main()
