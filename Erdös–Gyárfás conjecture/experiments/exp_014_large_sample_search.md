# exp_014_large_sample_search.md
## Experiment Log: Large Sample Search N=60-200

**Date:** Initial run
**Script:** search/search_015.py
**Topology tested:** Random cubic NO-4cycle, N=60-200, 100 samples per size

---

### Topology Description

- Random 3-regular graphs
- Strict cubic validation (all vertices degree 3)
- 4-cycle pre-filtering
- N=60-200, 100 samples each
- Total: 1210 valid cubic graphs checked

### Code Logic

- Fast DFS cycle detection (4, 8, 16, 32 cycles)
- Progress tracking every size
- Timeout: 600 seconds

### Terminal Output

```
N=60: 20/100 valid cubic
N=62: 19/100 valid cubic
...
N=200: 18/100 valid cubic
==================================================
Total valid cubic graphs: 1210
Checked: 1210
Candidates: 0
Time: 13.2s
==================================================
```

### Analysis

- 1210 STRICT cubic graphs checked in 13 seconds
- All contained 2^k cycles despite avoiding 4-cycles
- No counterexamples found
- Efficient: 13 seconds for 1210 graphs

### Cumulative Total

| Experiment | Graphs | Time |
|------------|--------|------|
| 001-013 | ~5000 | Various |
| 014 | 1210 | 13s |
| **TOTAL** | **~6200** | - |

### Key Finding

Even with large sample sizes across N=60-200, no counterexamples found. The Erdos-Gyarfas conjecture appears to hold extremely robustly for cubic graphs.
