# Design Theory Background

## Steiner Triple Systems
An STS(v) is a pair (V, B) where V is a v-set and B is a collection of 3-subsets (blocks) such that every 2-subset of V is contained in exactly one block.

- Exists iff v ≡ 1 or 3 (mod 6)
- Number of blocks: v(v-1)/6
- Each point appears in (v-1)/2 blocks
- 99 ≡ 3 (mod 6), so STS(99) EXISTS

## Block Designs
A balanced incomplete block design (BIBD) with parameters (v, k, λ) has:
- v points
- blocks of size k
- each pair of points in exactly λ blocks

An STS is a (v, 3, 1)-BIBD.

## Graph Decomposition
A G-decomposition of K_n is a partition of the edge set into subgraphs each isomorphic to G.

Existence conditions:
- n(n-1) must be divisible by 2|E(G)|
- n-1 must be divisible by the gcd of degrees in G

For G = K_3: n(n-1) divisible by 6, n-1 divisible by 2 → n ≡ 1,3 (mod 6)
For G = C_4: n(n-1) divisible by 8, n-1 divisible by 2 → n ≡ 1 (mod 8) or n ≡ 0,1 (mod 4)?

Actually for C_4 decomposition of K_n: necessary conditions are n ≡ 1 (mod 8).
Because each C_4 uses 4 edges and 4 vertices. Each vertex in a C_4 has degree 2.
The total number of edges n(n-1)/2 must be divisible by 4, so n(n-1) divisible by 8.
This gives n ≡ 0 or 1 (mod 8).

But 99 ≡ 3 (mod 8), so K_99 cannot be decomposed ENTIRELY into C_4's.
However, we're mixing K_3 and C_4 decompositions.

## Related Open Problems
- Decomposition of K_n into mixed graph families is generally hard
- The existence of a K_3 + C_4 decomposition of K_99 with the uniqueness property is the open problem
