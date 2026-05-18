# exp_011_comprehensive_strict_cubic.md
## Experiment Log: Comprehensive Strict Cubic Graph Search

**Date:** Initial run
**Script:** search/search_012.py
**Topology tested:** Known snarks, random cubic NO-4cycle (N=30-120), NetworkX cubic graphs, Cayley dihedral

---

### Topology Description

1. **Known snarks:** Blanusa, Flower, Horton (hardcoded)
2. **Random cubic NO-4cycle:** N=30-120, 50 samples each, strict cubic validation
3. **NetworkX cubic graphs:** Petersen, Heawood, Frucht
4. **Cayley dihedral:** N=8-50

### Code Logic

- `is_strict_cubic()`: Validates all vertices degree=3, proper edge count, even N
- `has_4cycle()`: Pre-filter to speed up search
- DFS cycle detection for 2^k cycles (4, 8, 16, 32, 64)
- Timeout: 600 seconds

### Terminal Output

```
[2] Random cubic NO-4cycle (N=30-120)...
  N=30: checked 11 cubic graphs
  N=32: checked 4 cubic graphs
  ... (all N=30-120 checked)
[3] NetworkX cubic graphs...
  Petersen: 8-cycle
  Heawood: 8-cycle
  Frucht: 8-cycle
RESULTS: 397 strict cubic graphs checked
Found 0 potential counterexamples (269.7 sec)
```

### Analysis

- 397 STRICT cubic graphs checked with proper validation
- All contained at least one 2^k cycle (8-cycle in named graphs)
- Random cubic NO-4cycle graphs all have 2^k cycles
- No counterexamples found despite extensive search

### Key Finding

Even with strict cubic validation and 4-cycle pre-filtering, all graphs contain 2^k cycles. The Erdos-Gyarfas conjecture appears very robust.

### Next Steps

1. Try even larger graphs (N=200+)
2. Focus on specific graph classes from literature
3. Consider construction methods that explicitly maintain degree 3
4. Try known vertex-transitive graphs of high order
