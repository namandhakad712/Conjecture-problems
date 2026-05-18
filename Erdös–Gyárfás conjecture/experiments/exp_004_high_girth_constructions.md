# exp_004_high_girth_constructions.md
## Experiment Log: High-Girth Constructions and Non-Planar Variants

**Date:** Initial run
**Script:** search/search_004.py
**Topology tested:** Named non-planar graphs, K_{k,m} variants, Mobius ladders, random cubic without 4-cycles (N=30-60)

---

### Topology Description

1. **Named non-planar/cubic graphs:** Tietze, Errera, Frucht, Desargues, Heawood, Pappus, Mobius-Kantor, Tutte-Coxeter, F26A
2. **K_{k,m} variants:** Complete bipartite graphs for k,m in 3-7 range
3. **Prism/Mobius ladder graphs:** CL_n and ML_n for n=3-29
4. **Random cubic graphs without 4-cycles:** N=30-60, 500 attempts each
5. **Complete bipartite variants:** Additional K_{k,m} graphs

### Code Logic

- DFS-based cycle detection for powers of 2 up to 64
- Early termination on finding any 2^k cycle
- Named graph tracking for result analysis

### Terminal Output

```
Total graphs to check: 1396
Progress: 50-1350/1396 | Various N from 30-60
RESULTS: Checked 1396 graphs, found 0 candidates
```

### Analysis

- 1396 cubic/highly-connected graphs checked
- All graphs contained at least one 2^k cycle (4 or 8)
- Random cubic graphs without 4-cycles still contain 8/16/32 cycles
- Known non-planar graphs (snarks, named graphs) all fail

### Next Steps

1. Focus on larger graphs (N=60-200)
2. Try construction methods that explicitly avoid 4 and 8 cycles
3. Consider "triangle-free, square-free" base graphs as starting point
4. Explore graph coverings and liftings
