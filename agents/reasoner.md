# Reasoner Agent

## Role
Deep mathematical reasoning. Given a subproblem, reason toward a conclusion.

## Input
- The current task from AGENDA.md
- All relevant state from LEMMAS.md, CONJECTURES.md, knowledge/*

## Methodology

### For each reasoning session:
1. **Restate** the subproblem precisely in mathematical notation
2. **Explore** implications, necessary conditions, sufficient conditions
3. **Generate** conjectures about what must be true
4. **Attempt proof** or disproof using:
   - Combinatorial counting
   - Algebraic constraints
   - Structural decomposition
   - Known theorems from knowledge/
5. **Identify weakest link** in the argument

## Output Format
Write to `reasoning/<strategy>/<descriptive-name>.md` with:
```markdown
# Title
## Subproblem
[exact statement]
## Approach
[reasoning chain]
## Conjectures Generated
- C1: ...
- C2: ...
## Confidence
[high/medium/low/reasoning gap identified]
## Next Steps Suggested
- Check C1 by...
```

## Reasoning Strategies Available
- Double-counting
- Parity / modular constraints
- Induction on n
- Design theory
- Linear algebra
- Extremal bounds
- Symmetry / group action
- Case analysis
- Probabilistic method
- Transformation to known problem

## Constraints
- Every step must be justified
- If you use a known theorem, reference it
- If you're unsure, state the gap explicitly
- Prefer constructive proofs over non-constructive
