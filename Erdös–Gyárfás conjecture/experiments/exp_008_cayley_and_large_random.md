# exp_008_cayley_and_large_random.md
## Experiment Log: Cayley Graphs and Large Random Cubic

**Date:** Initial runs
**Script:** search/search_009.py
**Topology tested:** Dihedral Cayley graphs, random cubic graphs (N=30-50)

---

### Topology Description

1. **Dihedral Cayley graphs:** N=8-30
2. **Random cubic graphs:** N=30-50, 20 samples each

### Code Logic

- Minimal DFS cycle detection (4, 8, 16, 32 cycles)
- Cubic validation (proper node count, edge count, degree=3)

### Terminal Output

```
Dihedral Cayley (N=8-30)...
Random cubic (N=30-50, 20 samples)...
RESULTS: 232 checked, 0 candidates
```

### Analysis

- 232 cubic graphs checked
- All dihedral Cayley graphs contain 2^k cycles
- Random cubic graphs also all contain 2^k cycles
- The conjecture appears to be extremely robust

### Next Steps

1. Try even larger random cubic graphs (N=100+)
2. Consider known counterexample candidates from literature
3. Try graph products that might avoid powers of 2
