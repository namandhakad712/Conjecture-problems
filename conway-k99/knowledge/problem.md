# Problem: Conway's K_99 Edge-Coloring

## Statement (Exact)
> Is there a coloring of the edges of K_99 red or blue in which every red edge belongs to a unique red triangle and every blue edge to a unique blue quadrilateral?

## Source
- Originally listed by John Conway as one of his five $1,000 problems
- Documented in OEIS document: https://oeis.org/A248380/a248380.pdf
- Status: **UNSOLVED** (as of 2026)

## Parameters
- Graph: K_99 (complete graph on 99 vertices)
- Colors: 2 (red, blue)
- Edges: C(99,2) = 4,851 total edges
- Red condition: Each red edge belongs to exactly one red triangle (K_3)
- Blue condition: Each blue edge belongs to exactly one blue quadrilateral (C_4)

## Immediate Consequences
- Every red triangle consists of 3 red edges, and each of those edges belongs to exactly this triangle
- Every blue quadrilateral consists of 4 blue edges, and each of those edges belongs to exactly this quadrilateral
- Red triangles are edge-disjoint (no edge in two triangles)
- Blue quadrilaterals are edge-disjoint
- Red triangles and blue quadrilaterals partition the edge set of K_99

## Key Numbers
- 99 vertices
- 4,851 edges
- Each red triangle covers 3 edges
- Each blue quadrilateral covers 4 edges
- Degree of each vertex: 98

## Prize
- $1,000 USD (offered by John Conway, presumably administered by his estate/heirs)
