# Master Workspace Index: Graham's Coprime Problem (Erdős #376)

This file acts as the AI's short-term memory. **AI INSTRUCTION:** Update this file at the end of every execution cycle.

## Current Goal
Find infinitely many n such that gcd(C(2n,n), 105) = 1, or prove only finitely many exist.
Prize: $1000 (Graham) — Erdős problem #376.

## Status
**Project initialized.** No experiments run yet.

## Mathematical Core
By Kummer's theorem: n passes iff its base-3 digits are only {0,1}, base-5 digits only {0,1,2}, and base-7 digits only {0,1,2,3}. This is a pure combinatorial digit-constraint search.

## Execution History

*   **exp_001** — Base-3 enumeration search up to k=15 (n≈14M). Found 13 terms matching OEIS A030979 exactly. [Details](experiments/exp_001_base3_enumeration.md)

## Document Pool Registry
*   search/ - All search scripts
*   experiments/ - All experiment logs
*   erdos-resources/ - Problem statements and references
*   mathematical-constraints.md - Core mathematical constraints (Kummer's theorem, digit constraints)
*   system-prompt.md - AI agent instructions
*   index.md - Master workspace index (this file)
*   sequence.md - Known and discovered terms
*   WINNER.md - Final results (when achieved)

## Known Terms (A030979)
All n from 1 to 100 satisfy the constraints (trivially, since the digit constraints are loose for small numbers). The non-trivial question is whether infinitely many such n exist as n → ∞.
