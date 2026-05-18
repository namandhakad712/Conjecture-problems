# Agent Coordination Protocol

## Agent Roles

| Agent | File | Role |
|-------|------|------|
| **Conductor** | `agents/conductor.md` | Owns the agenda. Reads state, decides what to work on next, delegates to reasoner or literature, calls critic on completed reasoning, calls scribe to persist. |
| **Reasoner** | `agents/reasoner.md` | Deep mathematical reasoning. Generates conjectures, constructs arguments, explores proof strategies. Outputs structured reasoning into `reasoning/`. |
| **Critic** | `agents/critic.md` | Reviews reasoning artifacts for gaps, errors, or missing cases. Assigns confidence scores. Identifies weakest links. |
| **Literature** | `agents/literature.md` | Mines known results from web/literature. Maps the boundary between known and unknown. Suggests analogous structures. |
| **Scribe** | `agents/scribe.md` | Reads all new output, updates `sessions/current/*` files, archives old sessions, curates `knowledge/` and `proofs/`. |

## Execution Loop

```
1. Conductor reads:
   - sessions/current/AGENDA.md      (what to do)
   - sessions/current/PROGRESS.md    (what's been done)
   - sessions/current/OBSTACLES.md   (what's blocked)

2. Conductor decides ONE next action, invokes the appropriate agent.

3. Agent performs its function, writes output to reasoning/ or knowledge/.

4. Conductor invokes Critic to review the output.

5. Critic writes evaluation.

6. Conductor invokes Scribe to absorb everything into state.

7. Goto 1.
```

## File Ownership Rules

- Only **Scribe** writes to `sessions/current/*`
- Only **Reasoner** writes to `reasoning/*`
- Only **Literature** writes to `knowledge/*`
- Only **Critic** writes to `proofs/verification/`
- **Conductor** reads everything, writes only `AGENDA.md`
