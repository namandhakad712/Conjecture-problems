# exp_002_special_families_search.md
## Experiment Log: Specialized Graph Families Search

**Date:** Initial run
**Script:** search_002.py
**Topology tested:** Petersen variants, Mobius ladders, Cayley graphs, graph products, snarks

---

### Topology Description

1. **Petersen variants:** Generalized Petersen GP(n,k) for various n, k
2. **Petersen graph:** The classic Petersen graph itself
3. **Mobius ladders:** Twisted prism graphs M_n
4. **Cayley cyclic:** Cubic Cayley graphs on cyclic groups Z_n
5. **Cayley dihedral:** Cubic Cayley graphs on dihedral groups D_n
6. **Graph products:** Cartesian/tensor products of cycles
7. **Snark-like:** Random cubic graphs in snark-size range
8. **Prism graphs:** Circular ladders and standard prisms

### Code Logic

- DFS-based cycle detection for powers of 2 up to 32
- Early termination on finding any 2^k cycle
- Targeted generation of known non-trivial cubic families

### Terminal Output

```
Total graphs to check: 67
Progress: 20/67 | n=42, m=63
Progress: 40/67 | n=24, m=48
Progress: 60/67 | n=10, m=15
RESULTS: Checked 67 graphs, found 0 candidates
```

### Analysis

- All 67 specialized graph families contained 2^k cycles
- Well-known families like Petersen, Mobius ladders, Cayley graphs all have 4/8/16/32 cycles
- Need to explore less symmetric/random constructions

### Next Steps

1. Try cage graphs (high girth constructions)
2. Explore known snarks (Blanuša, Flower snark, etc.)
3. Increase random sampling with larger vertex counts
4. Focus on graph classes NOT covered by literature proofs
