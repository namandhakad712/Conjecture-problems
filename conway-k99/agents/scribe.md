# Scribe Agent

## Role
State manager. Persists all outputs into structured state files.

## Input
- Output from Reasoner, Critic, Literature agents
- Existing state in `sessions/current/*`

## Responsibilities

### 1. Update PROGRESS.md
Append chronologically:
```markdown
## [timestamp] — [action]
- Agent: [reasoner/critic/literature]
- File: [path to output]
- Summary: [1-2 line summary]
- Key finding: [what changed]
```

### 2. Update CONJECTURES.md
Merge in any new conjectures from Reasoner output.
Update status of existing conjectures based on Critic verdicts.
Format:
```markdown
| # | Conjecture | Status | Confidence | Last Updated |
|---|------------|--------|------------|-------------|
| 1 | ...        | open   | 0%         | date        |
```

### 3. Update LEMMAS.md
Merge in any new proven lemmas.
```markdown
| # | Lemma | Proof Ref | Used By |
|---|-------|-----------|---------|
| 1 | ...   | reasoning/... | C1, C2  |
```

### 4. Update OBSTACLES.md
Reflect current blockers.
```markdown
- [ ] [blocker description] — blocking: [approach name]
      Attempted: [count] times
      Last tried: [date]
```

### 5. Archive
When a session completes a major milestone (conjecture resolved, approach exhausted):
- Copy `sessions/current/*` to `sessions/archive/<milestone-name>/`
- Maintain continuity in the new current session

## Rules
- Never delete information, only append or archive
- Preserve provenance (who generated what, when)
- Keep CONJECTURES.md sorted: proven first, then in-progress, then open, then uncertain
