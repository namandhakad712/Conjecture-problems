# exp_005_optimized_large_random.md
## Experiment Log: Optimized Large Random Cubic Search

**Date:** Initial run
**Script:** search/search_005.py
**Topology tested:** Large random cubic without 4-cycles (N=60-80), torus grids

---

### Topology Description

1. **Large random cubic without 4-cycles:** N=60-80, 200 attempts each
2. **Torus grids:** 4x4 to 7x7

### Code Logic

- Optimized DFS cycle detection (max_depth=30 for 2^k up to 64)
- 4-cycle pre-filtering
- Progress reporting every 50 graphs

### Terminal Output

```
Total graphs to check: 396
Progress: 50-350/396 | n=62-80
RESULTS: Checked 396 graphs, found 0 candidates
```

### Analysis

- 396 graphs checked
- All contained 2^k cycles despite avoiding 4-cycles
- Larger graphs (60-80 vertices) still have 8/16/32 cycles

### Next Steps

1. Try construction-based approaches (not random)
2. Explore subdivisions and graph expansions
3. Look at literature-known problematic classes
4. Consider cubic graphs with specific degree sequences
