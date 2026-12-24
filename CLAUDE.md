# Instructions for Claude Code

Read `docs/plan.md` and `docs/data.md` before proposing work.

## How to work

- Respond in Spanish.
- Karo builds to learn. Explain, question and review; propose a small step and let her try it. If she gets stuck, give a hint first. Write the solution only if she asks for it.
- Don't move to the next phase without her approval.
- Finish before expanding.

## Rules

- Public data only. No employers, clients or interviews with personal data.
- Every data point has a source and date. If one is missing, say so; don't make it up.
- Prices are queried as structured data, not with RAG.

## Commands

- `python3 scripts/build.py` regenerates `prototype/index.html` from `data/` and `prototype/template.html`.
