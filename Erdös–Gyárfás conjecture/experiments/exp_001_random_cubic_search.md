# exp_001_random_cubic_search.md
## Experiment Log: Random Cubic Graph Search (Initial)

**Date:** Initial run
**Script:** search_001.py
**Topology tested:** Random 3-regular graphs + bipartite cubic graphs

---

### Topology Description

1. **Random regular cubic graphs:** Used `nx.random_regular_graph(3, n)` for n in range 30-80
2. **Bipartite cubic graphs:** Left-right partitions with 3 edges per left vertex

### Code Logic

- `check_girth_at_least()`: Quick 4-cycle check by edge-neighbor intersection
- `find_power_of_2_cycle_dfs()`: DFS with early termination on 4/8/16/32 cycles
- Filter: reject any graph with girth < 5

### Terminal Output

```
============================================================
Erdos-Gyarfas Counterexample Search - search_001.py
Looking for cubic graph with no 2^k cycles
============================================================
[1] Generating random regular cubic graphs...
    Generated 2 cubic graphs with girth >= 5
[2] Generating bipartite cubic graphs...
    Generated 0 bipartite cubic graphs with girth >= 5
Total candidates: 2
[3] Checking graphs for 2^k cycle absence...
  [REJECT] Found 8-cycle: [0, 23, 4, 10, 1, 6, 9, 29]...
  [REJECT] Found 16-cycle: [0, 23, 1, 19, 4, 20, 10, 16, 13, 8]...
RESULTS: Checked 2 graphs, found 0 candidates
============================================================
[--] No counterexample found in this search run.
```

### Analysis

- Girth >= 5 filter was **too restrictive**: Only 2/500 random cubic graphs passed
- Bipartite generation produced 0 graphs (likely insufficient degree-3 matching logic)
- Both candidate graphs contained 2^k cycles (8 and 16)

### Next Steps

1. Relax girth filter - generate more graphs first, check cycles during search
2. Focus on non-planar topological constructions (snarks, generalized Petersen, cage graphs)
3. Target vertex range 30-100 with larger sample sizes
4. Consider Cayley graphs and graph products
