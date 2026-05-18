# Conjecture Problems

A monorepo collecting AI-assisted attempts at unsolved mathematical conjecture problems. Each subdirectory is a self-contained project with its own problem dossier, multi-agent reasoning system, search scripts, and experiment logs.

**All 5 projects remain unsolved.**

## Projects

### 1. `conway-k99/` — Conway's K₉₉ Edge-Coloring Problem

- **Prize:** $1,000 (Conway)
- **Question:** Does there exist a 2-coloring of K₉₉ edges such that every red edge belongs to exactly one red triangle and every blue edge belongs to exactly one blue quadrilateral?
- **Approach:** Multi-agent iterative reasoning (Conductor → Reasoner → Critic → Scribe)
- **Status:** Unsolved. Full problem dossier at `ONE-SHOT-COMMAND.md` (704 lines). 5 AI agents (Claude, Gemini, GPT-4, Grok, Mistral) all failed — problem is equivalent to a longstanding open question in strongly regular graphs.
- **Attempt:** Attempt #1 of this project. Overestimated tractability.

### 2. `beal-conjecture/` — Beal's Conjecture

- **Prize:** $1,000,000 (AMS)
- **Question:** If Aˣ + Bʸ = Cᶻ with x, y, z > 2, then A, B, C share a common prime factor.
- **Approach:** One-shot AI command with multi-model evaluation
- **Status:** Unsolved. 4/5 top models (Kimi, Qwen, DeepSeek, GPT-5) independently identified the same fundamental obstruction: the modular method fails when all exponents are odd ≥ 3 because Ribet's level lowering cannot handle the prime 2. One model (Mistral) produced a flawed "proof" that hand-waved multi-Frey conditions.
- **Attempt:** Attempt #2 of this project. Overestimated tractability.

### 3. `Erdős–Gyárfás conjecture/` — Erdős–Gyárfás Conjecture

- **Prize:** None specified
- **Question:** Does every graph with minimum degree ≥ 3 contain a cycle whose length is a power of two?
- **Approach:** Brute-force computational search (34 Python scripts, 19 experiment logs)
- **Status:** Unsolved. ~80,000+ cubic graphs checked (random, snarks, Cayley, cages, GP(n,k), etc.). Bugs discovered in experiments 1-18 (broken 4-cycle filter), fixed in experiment 19. Zero counterexamples found across N=20 to 3000 vertices. Literature suggests any counterexample must have >30 vertices (Markström).
- **Note:** This is the most computationally explored problem in this repo.

### 4. `Grahams-Coprime-Problem/` — Graham's Coprime Problem (Erdős #376)

- **Prize:** $1,000 (Ronald Graham)
- **Question:** Are there infinitely many n such that gcd(C(2n, n), 105) = 1?
- **OEIS:** A030979 (known terms: 0, 1, 10, 756, 757, 3160, 3186, 3187, 3250, 7560, 7561, 7651, 20007)
- **Approach:** Equivalent (via Kummer's theorem) to digit constraints in bases 3, 5, 7. Python search scripts for base-3 enumeration up to k=18+.
- **Status:** Unsolved. The two-prime case (gcd = 3·5 = 15) is solved; the three-prime case (3·5·7 = 105) remains open.

### 5. `Kimberling-Sequence/` — Kimberling's Problem 13

- **Prize:** $100 ($25 per sub-conjecture, Clark Kimberling)
- **Question:** Four conjectures about sequences a(k) (A131388) and d(k) (A131389), defined by a greedy algorithm with negative and positive steps.
- **Approach:** Python search scripts for sequence generation, rule comparison, and violation analysis (6 scripts).
- **Status:** Unsolved. Terms verified up to N=100,000. All 4 sub-conjectures remain open.
- **Conjectures:**
  1. a(k) runs through all positive integers ($25)
  2. d(k) runs through all integers ($25)
  3. If d(k) > 0 then d(k+1), d(k+2), or d(k+3) > 0 ($25)
  4. If d(k) < 0 then d(k+1), d(k+2), or d(k+3) < 0 ($25)

## Repository Structure

```
Conjecture-problems/
├── README.md                     ← You are here
├── .gitignore
├── beal-conjecture/              ← Beal's Conjecture ($1M)
├── conway-k99/                   ← Conway's K₉₉ ($1K)
├── Erdős–Gyárfás conjecture/     ← Power-of-two cycles (computational)
├── Grahams-Coprime-Problem/      ← Erdős #376 ($1K)
└── Kimberling-Sequence/         ← Kimberling Problem 13 ($100)
```

Each project directory is self-contained with its own:
- **Dossier:** Problem statement, constraints, known results
- **Search scripts:** Computational exploration code
- **Experiment logs:** Results from each search round
- **Agent prompts:** System prompts and reasoning architecture

## History

This monorepo was created on 18 May 2026 by merging 5 separate repositories:
- `namandhakad712/conway-k99` (git history preserved)
- `namandhakad712/Grahams-Coprime-Problem` (git history preserved)
- `namandhakad712/Kimberling-Sequence` (git history preserved)
- `namandhakad712/Erdos-Gyarfas-conjecture` (no prior git, added as files)
- Beal's Conjecture (no prior git, added as files)
