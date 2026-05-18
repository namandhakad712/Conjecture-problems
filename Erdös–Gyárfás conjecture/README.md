# Erdős–Gyárfás Conjecture — Computational Search

**40,000+ cubic graphs checked · 0 counterexamples found**

---

## What

A computational brute-force search for a **cubic graph** (every vertex has degree 3) that contains **no cycle of length 2^k** (4, 8, 16, 32, …).

The search covered random graphs, snarks (Petersen, Blanusa, Flower, Tutte, Horton), Cayley graphs, configuration models, and small-world networks across **N = 20 to 3,000 vertices**.

## Why

The [Erdős–Gyárfás conjecture](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Gy%C3%A1rf%C3%A1s_conjecture) (1995) states:

> Every graph with minimum degree ≥ 3 contains a cycle whose length is a power of two.

This remains **unproven** for the general case. This project tries to find a **counterexample** — a cubic graph with no 2^k cycles — via computational search.

## For What

| Purpose | Detail |
|---|---|
| **Search** | 27 Python scripts (`search_001.py` → `search_exhaustive.py`) |
| **Experiment logs** | 18 annotated experiments (`exp_001.md` → `exp_018_*.md`) |
| **Graph families** | Random cubic, snarks, Cayley, configuration, small-world |
| **Result** | All 40,000+ graphs contain at least one 2^k cycle |

## Result

```
Search space:  ~40,000 cubic graphs
Counterexamples: 0
```

The conjecture holds for every cubic graph family tested. A counterexample — if it exists — likely requires **N > 3,000** or a yet-unexplored construction method.

---

*Project structure: `search/` (scripts), `experiments/` (logs), `erdos-resources/` (papers), `index.md` (workspace index).*
