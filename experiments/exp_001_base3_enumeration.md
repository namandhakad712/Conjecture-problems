# exp_001_base3_enumeration.md — Initial Base-3 Enumeration Search

## Summary
First search for numbers n such that gcd(C(2n,n), 105) = 1, using the base-3
enumeration strategy (generating binary strings as base-3 numbers, then
filtering through base-5 and base-7 digit constraints).

## Method
- For each k (number of base-3 digits), generate 2^(k-1) binary strings
  with the most significant bit = 1 (ensuring each n is generated once).
- Convert each binary string to a base-3 number n.
- Check base-5 digit constraint: all digits must be <= 2.
- Check base-7 digit constraint: all digits must be <= 3.
- Record n if all three constraints pass.

## Parameters
- max_k = 15 (n up to 3^15 - 1 = 14,348,906)
- Total candidates checked: sum(2^(k-1) for k=1..15) = 2^15 - 1 = 32,767

## Results

| k | n <=          | Found | Candidates | Density  |
|---|---------------|-------|------------|----------|
| 1 | 2             | 2     | 1          | 200.0000%|
| 3 | 26            | 1     | 4          | 25.0000% |
| 7 | 2,186         | 2     | 64         | 3.1250%  |
| 8 | 6,560         | 4     | 128        | 3.1250%  |
| 9 | 19,682        | 3     | 256        | 1.1719%  |
|10 | 59,048        | 1     | 512        | 0.1953%  |

**Total found: 13 unique numbers** (exact match to OEIS A030979 first 13 terms)

Numbers found: [0, 1, 10, 756, 757, 3160, 3186, 3187, 3250, 7560, 7561, 7651, 20007]

## Verification Against OEIS
These 13 terms EXACTLY match b-file for A030979 (n=1..13 at oeis.org/A030979/b030979.txt):
1: 0, 2: 1, 3: 10, 4: 756, 5: 757, 6: 3160, 7: 3186, 8: 3187, 9: 3250,
10: 7560, 11: 7561, 12: 7651, 13: 20007

## Next Term
Term #14 is 59548377 (requires k=17, n up to 3^17 ≈ 129 million).

## Script
- search/search_001.py — First version (deduplicated)
- Runtime: 0.077 seconds

## Conclusions
- The algorithm correctly generates all n satisfying the digit constraints.
- The sequence is very sparse: only 13 terms up to 14 million.
- Known OEIS terms go up to n > 10^80, suggesting infinitely many exist.
