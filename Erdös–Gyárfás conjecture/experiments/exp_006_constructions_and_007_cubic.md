# exp_006_constructions_and_007_cubic.md
## Experiment Log: Constructions and Strict Cubic Search

**Date:** Initial runs
**Scripts:** search/search_006.py, search/search_007.py
**Topology tested:** Subdivisions, Cayley, Möbius expansions, strict cubic graphs (N=30-100)

---

### Topology Description

1. **search_006:** Subdivisions of Petersen/Heawood, dihedral Cayley, Mobius ladder subdivisions, Klein graphs, large random no-4cycle
2. **search_007:** Strict cubic (all vertices degree=3), random cubic graphs N=30-100

### Code Logic

- Cubic graph validation (all vertices degree 3, proper edge count)
- DFS cycle detection up to 64
- 4-cycle pre-filter

### Terminal Output (search_006)

```
RESULTS: Checked 186 graphs, found 3 candidates
  Candidate #1: n=55, m=60 (not cubic - degree 2 found)
  Candidate #2: n=77, m=84 (not cubic - degree 2 found)  
  Candidate #3: n=5, m=5 (not cubic - degree 2 found)
```

### Terminal Output (search_007)

```
Checked: 200-2400 | n=32-94
RESULTS: Checked 2500 cubic graphs, found 0 candidates
```

### Analysis

- Non-cubic graphs appeared in search_006 (degree < 3)
- 2500 strict cubic graphs all contained 2^k cycles
- The conjecture appears extremely robust for cubic graphs
- Need to explore more structured constructions

### Next Steps

1. Try snarks that are explicitly non-Hamiltonian
2. Explore 3-regular graphs on surfaces (high genus)
3. Consider Cayley graphs on groups other than cyclic/dihedral
4. Look at literature-specific constructions
