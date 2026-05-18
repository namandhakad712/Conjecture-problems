# Graham's Coprime Problem — Erdős #376 ($1000 Prize)

**Are there infinitely many n such that C(2n, n) is coprime to 105?**

---

## What

A computational search for n such that **gcd(C(2n, n), 105) = 1** — i.e., the central binomial coefficient is not divisible by 3, 5, or 7.

By Kummer's theorem, this is equivalent to finding n such that:
- Base-3 digits are only **0 or 1**
- Base-5 digits are only **0, 1, or 2**
- Base-7 digits are only **0, 1, 2, or 3**

## Why

This is **Erdős problem #376** with a **$1000 prize** offered by Ronald Graham. The problem has been open since at least 1975. Erdős, Graham, Ruzsa, and Straus proved the two-prime case (e.g., coprime to 15). The three-prime case (105 = 3·5·7) remains open.

OEIS sequence **A030979** tracks known terms.

## Project Structure

| Path | Purpose |
|------|---------|
| `search/` | Python search scripts (numbered: `search_001.py` → ...) |
| `experiments/` | Experiment logs (`exp_001_*.md` → ...) |
| `erdos-resources/` | Problem statements, references, papers |
| `mathematical-constraints.md` | Kummer's theorem, digit constraints, search strategies |
| `system-prompt.md` | AI agent instructions (persona, workflow, win condition) |
| `index.md` | Master workspace index — AI's short-term memory |
| `initial-prompt.text` | Entry point prompt for any new AI |
| `sequence.md` | Known and discovered terms |
| `WINNER.md` | Results (when achieved) |

## How to Start a New AI on This Project

1. Read `initial-prompt.text` for the entry instruction.
2. Read `system-prompt.md` for the full agent workflow.
3. Read `mathematical-constraints.md` for the math.
4. Read `index.md` for current progress.
5. Begin iterating: design → code → run → document → update index.

---

*Prize: $1000 (Graham) · Status: Open · OEIS: A030979*
