# exp_007_snarks_and_cages.md
## Experiment Log: Known Snarks and Cages

**Date:** Initial runs
**Script:** search/search_008.py
**Topology tested:** Known snarks and cubic graphs from networkx

---

### Topology Description

1. **Known snarks:** Petersen, Heawood, Frucht, Blanuša, Flower
2. **NetworkX cubic graphs:** Various named cubic graphs

### Code Logic

- Quick DFS cycle detection (4, 8, 16, 32, 64 cycles)
- Early termination on first 2^k cycle found

### Terminal Output

```
Checking Petersen (n=10)... Rejected: found 8-cycle
Checking Heawood (n=14)... Rejected: found 8-cycle
Checking Frucht (n=12)... Rejected: found 8-cycle
Checking Blanusa (n=38)... Rejected: found 16-cycle
Checking Flower (n=20)... Rejected: found 8-cycle
```

### Analysis

- All known snarks contain 2^k cycles
- Petersen has 8-cycle, Heawood has 8-cycle, Blanuša has 16-cycle
- The Flower snark also contains 8-cycle
- These well-studied graphs are not counterexamples

### Next Steps

1. Try Cayley graphs on more exotic groups
2. Explore graph subdivisions and coverings
3. Try larger random cubic graphs (N=100+)
4. Consider 3-regular graphs on higher-genus surfaces
