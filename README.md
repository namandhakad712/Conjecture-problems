# Conway K_99 — Agentic Reasoning System

**Goal:** Solve Conway's K_99 edge-coloring problem ($1,000 prize).

**Problem:** Does there exist a 2-coloring of the edges of K_99 such that every red edge belongs to exactly one red triangle, and every blue edge belongs to exactly one blue quadrilateral?

**Method:** Multi-agent iterative reasoning system. Not brute-force search.

---

## System Architecture

```
conway-k99/
├── AGENTS.md              # Agent coordination protocol
├── agents/                # Agent definitions (system prompts + workflows)
│   ├── conductor.md       # Orchestrator — decides next action
│   ├── reasoner.md        # Core reasoning engine
│   ├── critic.md          # Proof checker & gap finder
│   ├── literature.md      # Knowledge miner
│   └── scribe.md          # State tracker & documenter
├── sessions/current/      # Live state
├── reasoning/             # Reasoning artifacts by strategy
├── knowledge/             # Curated problem knowledge
├── proofs/                # Evolving proof attempts
└── tools/                 # Minimal computation tools
```

## The Loop

```
Conductor → picks next subproblem → Reasoner → reasons → Critic → checks
    ↑                                                       |
    └──────── Scribe updates state ←────────────────────────┘
```

## Contrast with old system

| Aspect | Old (Erdős–Gyárfás) | New (Conway K_99) |
|--------|---------------------|-------------------|
| Approach | Brute-force search | AI reasoning |
| Output | `search_001.py` scripts | `reasoning/*.md` insights |
| State | `index.md` (flat list) | `sessions/current/*` (structured) |
| Loop | Write script → run → log | Reason → critique → update → refine |
| Intelligence | None (blind search) | Multi-agent self-iteration |
