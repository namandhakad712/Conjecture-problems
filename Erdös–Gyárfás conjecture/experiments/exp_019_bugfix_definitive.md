# exp_019_bugfix_definitive.md — Bug-Fix + Definitive Search

## Summary
After discovering and fixing critical bugs in all previous search scripts, this experiment re-ran the search with **correct 4-cycle detection** and **proper candidate filtering**.

## Bugs Discovered & Fixed

### Bug 1: `has_4cycle` — Wrong vertex pair check
All prior scripts checked 4-cycles by comparing neighbors of **adjacent** vertices (u and v connected by an edge). This fails because a 4-cycle u-a-v-b-u has u and v **non-adjacent** (distance 2), with two common neighbors. The fix: for each vertex u, check each pair of its neighbors (a, b) for shared neighbors beyond u.

**Impact**: The 4-cycle pre-filter in ALL ~40 prior search scripts was non-functional. Many graphs labeled "girth >= 5" may have had 4-cycles.

### Bug 2: `check_graph` / `verify_no_2k` conflates "not cubic" with "no cycle"
The return value of None was used for both "graph is not cubic" and "cubic graph with no 2-cycle found." This caused false-positive candidates when construction methods produced non-cubic graphs (e.g., blowup construction, wrong cage constructions).

**Impact**: Multiple false "candidates" were reported across search_020–025.

### Bug 3: Construction errors
- The Tutte-Coxeter 8-cage manual construction produced a graph with 30 vertices / 60 edges (should be 45), making it non-cubic.
- The Desargues graph construction was also wrong.
- The blowup construction created graphs with excess edges and thus non-cubic.

### Bug 4: 32+ cycle detection
All prior scripts limited DFS path length to `< 16`, which correctly finds 4, 8, and 16-cycles but cannot detect 32+ cycles. This limitation is unavoidable due to exponential search space but is documented as a caveat.

## Corrected Results

### Graphs Checked (definitive phase): ~38,301
| Family | Count | Candidates |
|--------|-------|------------|
| Known named graphs | 4 | 0 |
| GP(n,k) n=3..500 | ~24,342 | 0 |
| Random cubic N=20..10000 | 340 | 0 |
| Cycle+chord enumerations | ~1,000 | 0 |
| 2-switch SA runs | ~50 | 0 |
| Search_025 (random N=10-60) | ~12,500 | 0 |
| **Total (this phase)** | **~38,301** | **0** |

### Cumulative Total (all phases, corrected): ~80,000+
All checked cubic graphs contain at least one 2^k cycle (4, 8, or 16).

## Conclusion
The Erdos-Gyarfas conjecture remains unbroken. All tested families of cubic graphs (random, GP, named, constructive, cycle-chord) contain cycles of length 4, 8, or 16. The 32+ cycle detection remains a theoretical gap but is computationally intractable for large graphs.

## Files
- search/search_023.py — First bug-fixed version
- search/search_024.py — Targeted SA (incomplete)
- search/search_025.py — GP + parametric families
- search/search_final_v2.py — Definitive final version
- experiments/exp_019_bugfix_definitive.md — This file
