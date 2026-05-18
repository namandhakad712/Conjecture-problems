#!/usr/bin/env python
"""
search_001.py - BASE-3 GENERATION + FILTER
Strategy: Generate numbers from binary strings interpreted in base 3,
then test base-5 and base-7 digit constraints.

For each k (number of base-3 digits), enumerate all 2^(k-1) binary strings
where the most significant bit is 1 (ensuring each n is generated once).
Range: 3^(k-1) <= n < 3^k
Candidate count: 2^(k-1) for each k
"""

import sys
import time

def check_base(n, b, max_digit):
    """Check if all base-b digits of n are <= max_digit."""
    while n > 0:
        if n % b > max_digit:
            return False
        n //= b
    return True

def generate_from_base3(max_k, verbose=True):
    """
    Generate numbers from binary strings as base-3 numbers.
    For each k from 1 to max_k, enumerate all 2^(k-1) binary strings
    with the highest bit = 1 (giving exactly k base-3 digits).
    """
    found = []

    for k in range(1, max_k + 1):
        k_count = 0
        start_bits = 2 ** (k - 1) if k > 1 else 0
        end_bits = 2 ** k

        for bits in range(start_bits, end_bits):
            n = 0
            temp = bits
            mult = 1
            for _ in range(k):
                if temp & 1:
                    n += mult
                temp >>= 1
                mult *= 3

            if check_base(n, 5, 2) and check_base(n, 7, 3):
                found.append(n)
                k_count += 1

        if verbose and k_count > 0:
            max_n = 3 ** k - 1
            candidates = 2 ** (k - 1) if k > 1 else 1
            density = k_count / candidates * 100
            print(f"k={k:2d}  n<={max_n:15,d}  found={k_count:5d}  "
                  f"candidates={candidates:12,d}  density={density:.4f}%")

    return found

def main():
    max_k = 15

    print("=" * 60)
    print("SEARCH 001: Base-3 Enumeration + Filter (deduplicated)")
    print("Strategy: Binary strings -> base-3 -> filter bases 5,7")
    print(f"Max k = {max_k} (n <= {3**max_k:,})")
    print("=" * 60)
    print()

    start = time.time()
    found = generate_from_base3(max_k)
    elapsed = time.time() - start

    print()
    print(f"Unique matches found: {len(found)}")
    print(f"Time: {elapsed:.3f}s")

    if found:
        print(f"\nFirst 50: {found[:50]}")
        if len(found) > 60:
            print(f"Last 10: {found[-10:]}")

    out_path = "experiments/exp_001_results.txt"
    with open(out_path, "w") as f:
        for n in found:
            f.write(f"{n}\n")

    print(f"\nResults saved to {out_path}")
    print(f"Found {len(found)} unique numbers satisfying all constraints.")
    print(f"Max n checked: {3**max_k - 1:,}")

if __name__ == "__main__":
    main()
