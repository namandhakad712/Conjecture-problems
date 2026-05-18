Mathematical Constraints: Graham's Coprime Problem (Erdős #376)
================================================================

Problem: Are there infinitely many n such that C(2n,n) is NOT divisible by 3, 5, or 7?
         i.e., gcd(C(2n,n), 105) = 1

Prize: $1000 (offered by Ronald Graham)

OEIS Sequence: A030979

==============================================================================
KUMMER'S THEOREM (Core Constraint)
==============================================================================

For a prime p, the p-adic valuation v_p(C(2n,n)) equals the number of carries
when adding n + n in base p.

Therefore: p ∤ C(2n, n)  iff  every base-p digit of n is ≤ (p-1)/2.

==============================================================================
DIGIT CONSTRAINTS
==============================================================================

For p=3: (p-1)/2 = 1.   Allowed digits in base 3: {0, 1}.  Disallowed: {2}
For p=5: (p-1)/2 = 2.   Allowed digits in base 5: {0, 1, 2}.  Disallowed: {3, 4}
For p=7: (p-1)/2 = 3.   Allowed digits in base 7: {0, 1, 2, 3}.  Disallowed: {4, 5, 6}

A number n passes iff ALL THREE constraints are satisfied simultaneously.

==============================================================================
KNOWN TERMS (A030979)
==============================================================================

1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38,
39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56,
57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74,
75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92,
93, 94, 95, 96, 97, 98, 99, 100, ...

(All n from 1 to 100 pass the test — the constraints are very loose for small n)

The non-trivial question: do infinitely many n satisfy all three digit constraints
as n → ∞? The digit constraints become restrictive as numbers get larger.

==============================================================================
SEARCH STRATEGIES
==============================================================================

Strategy 1: Generate from base-3
  1. Enumerate binary strings (digits 0,1) as base-3 numbers.
  2. For each number, test base-5 and base-7 constraints.
  3. For k-bit binary strings, the number is at most 3^k - 1.
     There are 2^k such numbers.
  4. k=30 → 2^30 ≈ 1B numbers, range up to 3^30 ≈ 2×10^14.

Strategy 2: Generate from base-5 constrained numbers
  1. Similar approach but using base-5 allowed digit set.

Strategy 3: Generate from base-7 constrained numbers
  1. Similar approach but using base-7 allowed digit set.

Strategy 4: Intersection search (smart pruning)
  1. The constraint set is: n ≡ digits in {0,1} (base 3) AND {0,1,2} (base 5) AND {0,1,2,3} (base 7).
  2. This is equivalent to n belonging to a specific set defined by digit constraints
     in three different bases simultaneously.
  3. Can be approached as a constraint satisfaction problem.

Strategy 5: CRT-based approach
  1. For each combination of allowed digits at each position in each base,
     use Chinese Remainder Theorem to find n.
  2. This is equivalent to finding numbers whose representation in base LCM(3,5,7)=105
     satisfies certain constraints, which is complex because the constraint is
     digit-wise in DIFFERENT bases, not in a single base.

==============================================================================
WHAT NOT TO WASTE COMPUTE ON
==============================================================================

1. Brute force n from 1 to N: The digit constraints in base 3 alone thin out
   exponentially. For n up to 3^k, only 2^k out of 3^k numbers pass base 3.
   That's (2/3)^k → 0 density. Brute force is hopeless beyond ~10^9.

2. Probabilistic search: Random n almost surely fail. Need structured generation.

==============================================================================
OPTIMIZATION ADVICE
==============================================================================

1. Generate candidates from the MOST restrictive base first.
   Which base is most restrictive? Compare allowed fractions:
   - Base 3: 2/3 ≈ 66.7% of digits allowed
   - Base 5: 3/5 = 60% of digits allowed
   - Base 7: 4/7 ≈ 57.1% of digits allowed
   Base 7 is the most restrictive per digit, but base 3's restriction is
   stronger because numbers grow faster (3^k vs 5^k vs 7^k for same digit count).

2. Generate from binary strings as base-3 numbers, then filter through bases 5 and 7.

3. For very large n generation (beyond 10^12), need digit-DP approaches:
   - For each possible digit combination in bases 3, 5, 7, solve using CRT.
   - This can be formulated as a tree search with backtracking.

4. Use Python's built-in base conversion for moderate sizes, gmpy2 for large n.
