# exp_012_large_cubic_N100_160.md
## Experiment Log: Large Cubic Graphs N=100-160

**Date:** Initial run
**Script:** search/search_013.py
**Topology tested:** Random cubic graphs without 4-cycles, N=100-160

---

### Topology Description

- Random 3-regular graphs
- Strict cubic validation
- 4-cycle pre-filtering
- N=100-160, 20 samples each

### Code Logic

- Fast DFS cycle detection (4, 8, 16, 32 cycles)
- Strict cubic validation
- Optimized for speed

### Terminal Output

```
N=102-160: checked 104 strict cubic graphs
RESULTS: 104 checked, 0 candidates (0.8s)
```

### Analysis

- 104 strict cubic graphs checked in under 1 second
- All contained 2^k cycles despite avoiding 4-cycles
- No counterexamples found

### Next Steps

1. Try even larger graphs (N=200+)
2. Focus on specific construction methods
3. Consider known problematic classes from literature
4. Try graphs with specific properties (high girth, specific genus)
