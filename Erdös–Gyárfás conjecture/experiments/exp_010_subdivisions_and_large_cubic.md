# exp_010_subdivisions_and_large_cubic.md
## Experiment Log: Subdivisions and Large Random Cubic

**Date:** Initial run
**Script:** search/search_011.py, search/verify_011.py
**Topology tested:** Subdivisions of Petersen/Heawood, graph products, random cubic N=100-200

---

### Topology Description

1. **Subdivisions:** Petersen and Heawood graphs subdivided 1-3 times
2. **Graph products:** Petersen x C4, C6 x C4, C8 x C4
3. **Large random cubic:** N=100-200

### Terminal Output

```
Subdivisions: cubic=False
  Petersen subdivision 3: n=115, m=120 - NOT CUBIC
  Heawood subdivision 3: n=161, m=168 - NOT CUBIC
Graph products:
  Petersen x C4: 32-cycle
  C6 x C4: 16-cycle  
  C8 x C4: 32-cycle
RESULTS: 27 checked, 2 candidates - VERIFIED NOT CUBIC
```

### Analysis

- Subdivisions of cubic graphs are NOT cubic (nodes of degree 2 introduced)
- Graph products all contain 2^k cycles
- Candidates found were false positives (not cubic)
- Need to focus on STRICTLY cubic constructions

### Key Finding

Subdivision operations break the cubic property. We need constructions that maintain all vertices with degree exactly 3.

### Next Steps

1. Focus on truly cubic graphs (all vertices degree 3)
2. Try vertex-transitive cubic graphs of high order
3. Explore snarks and other known non-Hamiltonian cubic graphs
4. Consider Cayley graphs on groups other than cyclic/dihedral
