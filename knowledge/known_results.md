# Known Results

## Current Status
- Problem is **open** as of May 2026
- No known solution or counterexample has been published
- Listed on Conway's active $1,000 problems

## Related Known Results

### 1. Steiner Systems
If red triangles form a Steiner triple system S(2,3,99), then each pair of vertices appears in exactly one red triple. This is known to exist: an STS(99) exists iff 99 ≡ 1 or 3 (mod 6). Since 99 ≡ 3 (mod 6), an STS(99) exists.

But the red condition here is WEAKER than a Steiner system — it only requires each RED EDGE to be in exactly one triangle. Pairs connected by a BLUE edge have no restriction on triangle containment.

### 2. Decomposition into K_3 and C_4
The problem asks for an edge-decomposition of K_99 into red K_3's and blue C_4's, with the additional "uniqueness" constraint that each edge appears in exactly one such subgraph.

This is similar to: decomposing K_n into edge-disjoint copies of specified graphs.

### 3. Conway's Other Problems
Conway's $1,000 problems (from OEIS doc):
1. Sylver coinage after 16 — OPEN
2. K_99 coloring — OPEN
3. Thrackle conjecture — OPEN
4. Area-1 covering — OPEN
5. Climb to a prime — SOLVED (no, 13532385396179 is a fixed point)

### 4. Known Decompositions
- K_n can be decomposed into Hamiltonian cycles when n is odd
- K_n can be decomposed into 1-factors when n is even
- Steiner triple systems exist for n ≡ 1,3 (mod 6)
- Kirkman triple systems exist for n ≡ 3 (mod 6)

### 5. Constraints
- The total number of red edges must be a multiple of 3
- The total number of blue edges must be a multiple of 4
- r + b = C(99,2) = 4,851
- If r = 3R (R red triangles) and b = 4B (B blue quadrilaterals), then 3R + 4B = 4,851
