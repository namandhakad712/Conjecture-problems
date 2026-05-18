# Erdős Problem #376

## Problem Statement (from erdosproblems.com)

Are there infinitely many n such that C(2n,n) is coprime to 105?

## Source
[ErGr80,p.71] — Erdős and Graham, 1980

## Tags
number theory, binomial coefficients, base representations

## Status
OPEN (not falsifiable by finite computation — requires infinite statement)
Prize: $1000 (offered by Ronald Graham, mentioned in [Gu04] and [BeHa98])

## Known Results
- Erdős, Graham, Ruzsa, and Straus [EGRS75] proved that for any two odd primes p and q,
  there are infinitely many n such that C(2n,n) is coprime to pq.
- This is equivalent (via Kummer's theorem) to whether there are infinitely many n
  which have only digits 0,1 in base 3, digits 0,1,2 in base 5, and digits 0,1,2,3 in base 7.
- The sequence of such n is A030979 in the OEIS.
- Bloom and Croot [BlCr25] proved that if p1,p2,p3 are sufficiently large primes,
  then there are infinitely many n such that almost all of the base-p_i digits are < p_i/2.
  In other words, for all ε>0, there are infinitely many n such that C(2n,n) is coprime
  to p1p2p3, except for a factor of size ≤ n^ε.

## References
- [ErGr80] P. Erdős and R. L. Graham, Old and new problems and results in combinatorial number theory, L'Enseignement Mathématique, Geneva, 1980.
- [EGRS75] P. Erdős, R. L. Graham, I. Z. Ruzsa, and E. G. Straus, On the prime factors of C(2n,n), Math. Comp. 29 (1975), 83–92.
- [BlCr25] T. F. Bloom and E. Croot, A near-optimal result for the Erdős–Graham problem, 2025.
- [Gu04] R. K. Guy, Unsolved Problems in Number Theory, 3rd ed., Springer, 2004 (Problem B33).
- [Po15c] C. Pomerance, The article on central binomial coefficients.
- [BeHa98] D. Berend and C. Harmon (reference to Graham's $1000 offer).
