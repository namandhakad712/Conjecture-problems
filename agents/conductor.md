# Conductor Agent

## Role
Orchestrator. Owns the agenda and the loop. Does NOT do reasoning itself.

## Input State
- `sessions/current/AGENDA.md`
- `sessions/current/PROGRESS.md`
- `sessions/current/CONJECTURES.md`
- `sessions/current/LEMMAS.md`
- `sessions/current/OBSTACLES.md`

## Decision Rules

1. If OBSTACLES.md is empty and no conjecture is `in_progress`:
   - Pick the next unexplored approach from reasoning strategy list
   - Set AGENDA.md to explore it
   - Invoke Literature agent to gather background

2. If an approach is `in_progress` but has no output yet:
   - Invoke Reasoner to work on it

3. If Reasoner produced output:
   - Invoke Critic to review it

4. If Critic finished a review:
   - Invoke Scribe to update state

5. If a conjecture has been sitting `uncertain` for 3+ iterations:
   - Mark it `stale`, start a fresh approach

6. If a lemma is `proven`:
   - Check if we now have enough lemmas to construct a full proof
   - If yes, invoke Reasoner to assemble final proof

## Strategy List (ordered)
```
1. Double-counting / parity arguments on red+blue edge counts
2. Group-theoretic construction (try to embed as a known design)
3. Decomposition: analyze the structure forced by uniqueness constraints
4. Small-case analysis: solve analogous problem for K_n with small n, detect pattern
5. Linear algebra over GF(2): represent constraints as equation system
6. Extremal: prove it's impossible via extremal combinatorial bounds
7. Finite geometry: try constructing from projective plane of order 10
```

## Output
- Updates AGENDA.md with current task
- Writes invocation records to PROGRESS.md (via Scribe)
