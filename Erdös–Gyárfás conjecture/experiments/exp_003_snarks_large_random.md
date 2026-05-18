# exp_003_snarks_large_random.md
## Experiment Log: Snarks and Large Random Cubic Graph Search

**Date:** Initial run
**Script:** search_003.py
**Topology tested:** Known snarks, cage graphs, large random cubic graphs (N=30-70)

---

### Topology Description

1. **Known snarks:** Blanuša (38v), Flower J5 (20v), Szekeres (50v), Tutte (42v), Double Star (30v)
2. **Cage graphs:** Petersen, Heawood, McGee
3. **Large random cubic:** N=30-70, varying sample sizes per N

### Code Logic

- DFS-based cycle detection for powers of 2 up to 64
- Early termination on finding any 2^k cycle
- Named graph tracking for result analysis

### Terminal Output

```
Total graphs to check: 857
Progress: 100/857 | n=32, m=48 | Random-32
Progress: 200/857 | n=36, m=54 | Random-36
Progress: 300/857 | n=40, m=60 | Random-40
Progress: 400/857 | n=44, m=66 | Random-44
Progress: 500/857 | n=48, m=72 | Random-48
Progress: 600/857 | n=54, m=81 | Random-54
Progress: 700/857 | n=60, m=60 | Random-60
Progress: 800/857 | n=68, m=102 | Random-68
RESULTS: Checked 857 graphs, found 0 candidates
```

### Analysis

- 857 cubic graphs checked with no counterexample found
- All known snarks have 2^k cycles
- Random sampling at this scale suggests 2^k cycles are indeed ubiquitous
- The conjecture appears to hold for most graph classes

### Next Steps

1. Try graph expansions/liftings
2. Explore triangle-free highly connected graphs
3. Consider construction methods that explicitly avoid powers of 2
4. Focus on graphs with high girth (>= 5) as base cases
