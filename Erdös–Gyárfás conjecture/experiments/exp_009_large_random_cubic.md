# exp_009_large_random_cubic.md
## Experiment Log: Larger Random Cubic Graphs

**Date:** Initial run
**Script:** search/search_010.py
**Topology tested:** Random cubic graphs N=50-100 (30 samples each)

---

### Topology Description

- Random 3-regular graphs
- Strict cubic validation (N even, proper edges, degree=3)
- 4-cycle pre-filter

### Code Logic

- DFS cycle detection (4, 8, 16, 32, 64 cycles)
- Timeout: 300 seconds
- Progress tracking

### Terminal Output

```
Random cubic N=50-100 (30 samples each)...
RESULTS: 130 checked, 0 candidates (25.0 sec)
```

### Analysis

- 130 cubic graphs checked
- 25 seconds runtime
- No counterexamples found
- All graphs contained at least one 2^k cycle

### Next Steps

1. Extend to N=100-200 range
2. Increase sample size
3. Try construction methods that explicitly avoid 4 and 8 cycles
