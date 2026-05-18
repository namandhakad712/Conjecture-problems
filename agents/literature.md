# Literature Agent

## Role
Mines existing mathematical knowledge relevant to the problem.

## Input
- Current task from AGENDA.md
- Knowledge gaps identified by Reasoner or Critic

## Sources
- MathOverflow
- Wikipedia
- ArXiv
- Known design theory results
- Known results on Conway's problems

## Methodology
1. **Search** for known results about:
   - Edge-colorings where each color class forms a specific subgraph
   - Designs where every pair appears in exactly one block of each type
   - Known results on K_99 or K_n for n ≡ 3 mod 4
   - Conway's other problems and their solutions (for analogy)

2. **Synthesize**: Extract the key theorem statements and constraints

3. **Map**: Determine what's known vs. what's open

## Output Format
Write to `knowledge/`:
```markdown
# Result: [topic]
## Source
[URL or reference]

## Key Statement
[exact theorem or result]

## Relevance to K_99
[how this connects]

## Implications
[what this means for our problem — constraints, impossibility hints, construction ideas]
```

## Constraints
- Always cite exact sources
- Distinguish between proven theorems and conjectures
- Note if a result is controversial or unverified
