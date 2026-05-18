# Kimberling Sequence Project

## Problem
"All the Positive Integers and Also All the Integers?" — Problem 13 from Clark Kimberling's unsolved problems list.
- **Prize**: $100 ($25 per sub-conjecture)
- **Sequence A131388**: a(1)=1, then self-generating via rules
- **Sequence A131389**: d(1)=0, the difference sequence

## Conjectures
1. a(k) runs through all positive integers ($25)
2. d(k) runs through all integers ($25)
3. If d(k) > 0 then d(k+1) > 0 or d(k+2) > 0 or d(k+3) > 0 ($25)
4. If d(k) < 0 then d(k+1) < 0 or d(k+2) < 0 or d(k+3) < 0 ($25)

## Progress
- [ ] Implement generator and verify against OEIS
- [ ] Analyze first 10^5 terms
- [ ] Check conjecture 1 (coverage of positive integers)
- [ ] Check conjecture 2 (coverage of all integers)
- [ ] Check conjecture 3 (sign pattern)
- [ ] Check conjecture 4 (sign pattern)

## Files
- system-prompt.md — AI agent persona
- mathematical-constraints.md — Problem definition and rules
- search/ — search scripts
- experiments/ — experiment logs
- research/ — research materials

## References
- https://faculty.evansville.edu/ck6/integer/unsolved.html (Problem 13)
- https://oeis.org/A131388
- https://oeis.org/A131389
