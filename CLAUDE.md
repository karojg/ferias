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

- `python3 scripts/fetch_prices.py` downloads CNP monthly prices into `data/feria_prices_monthly.csv`. Once a month; it stops and writes nothing if the site answers with something unexpected.
- `python3 scripts/add_areas.py` adds the canton and district of each market (official IGN boundaries) to `data/markets.csv`. Run it after adding markets.
- `python3 scripts/build.py` regenerates `prototype/index.html` from `data/` and `prototype/template.html`.
