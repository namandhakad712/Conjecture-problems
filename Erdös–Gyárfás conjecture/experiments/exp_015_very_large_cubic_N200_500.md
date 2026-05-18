# exp_015_very_large_cubic_N200_500.md
## Experiment Log: Very Large Cubic Graphs N=200-500

**Date:** Initial run
**Script:** search/search_016.py
**Topology tested:** Random cubic, N=200-500, 50 samples each

---

### Topology Description

- Random 3-regular graphs
- Strict cubic validation
- N=200-500, 50 samples each

### Terminal Output

```
N=200-500: 50 valid cubic checked per size
==================================================
Total valid: 1550, Checked: 1550, Candidates: 0
Time: 5.7s
==================================================
```

### Analysis

- 1550 strict cubic graphs checked in 5.7 seconds
- All contained 2^k cycles
- No counterexamples found
- Very efficient search

### Cumulative Total

| Experiment | Graphs | Time |
|------------|--------|------|
| 001-014 | ~6200 | Various |
| 015 | 1550 | 6s |
| **TOTAL** | **~7750** | - |

### Key Finding

All 1550 graphs in N=200-500 range contain 2^k cycles. The conjecture holds even for very large cubic graphs.
