# Plan

**Hypothesis:** people who go to the farmers' market want to know which one to go to, what is worth buying this week and at what price.

| Phase | Done when |
|---|---|
| 0. Discovery | There is a page with problem, user, metric and a go/no-go decision |
| 1. Data | It updates itself, alerts when it fails and detects bad data |
| 2. Agent | It answers the real questions from the interviews, with source and date |
| 3. Evals | A change that makes results worse does not get published |
| 4. Operation | 10 people use it and there is an improvement made because something failed |
| 5. Case | An outsider understands it in 5 minutes |

## Decision (2026-12-25): prototype first

Phase 0 starts with a prototype instead of interviews. Reason: I am user 0 and I learn faster by building; a prototype also gets more concrete reactions than abstract questions.

- **First user:** persona 1, the weekly regular (see `docs/proto-personas.md`). Questions: "did this go up?" and "what's in season?"
- **Known bias:** I am building for myself first. The prototype has to be shown to 2 real people before Phase 0 is done.
- Phase 0 is still done only when the discovery page with a go/no-go exists.

## Decision (2026-12-25): v1 prices = CNP monthly feria prices

- **Main source:** CNP national monthly prices, one CSV per product (`PNH_<product>_2000-2026.csv`), column `FERIAS`. Answers "did this go up?" with history since 2000.
- **Rule:** official source only. If there is no current value, show "No current reference prices" instead of an old or made-up value. Define "current" for monthly data (pending).
- **Automation:** files have direct URLs that download with a normal request. A script downloads them once a month with an identifying User-Agent. If the site answers with a bot challenge, the script stops and alerts; it does not try to get around it.
- **Later:** CNP weekly report (supermarket prices) for a feria vs. supermarket comparison; bimonthly market alerts as context.

## Status (2026-12-25)

- Issues #1–#9 created in GitHub. Not yet in project 7: `gh` needs `gh auth refresh -s project`.
- Monthly CSV URL pattern found and tested (see `docs/data.md`). Tomato and carrot download; potato and onion names unknown.
- Latest feria value in both files: July 2026.
- Cross-check: tomato April 2026, SUPERMERCADOS column = 1831, same as the "consumer" price in the market alerts PDF. Confirms the alerts use supermarket prices.

**Update (2026-12-30):**
- Product list found: only 7 products have a monthly CSV (see `docs/data.md`). The v1 "did it go up?" covers 7 products, not 48.
- Unit: ¢/kg supported by a cross-check with the market alerts PDF; for the FERIAS column it is an inference (#4).
- Fruit / vegetable filter done in the prototype (#5), pending review.
- New finding: monthly fruit PDFs have weekly feria prices for orange, avocado and pineapple, with the unit stated.

**Decisions (2026-12-30):**
- **"Current":** always show the price with its month (e.g. "Tomato at ferias: ¢1388/kg · July 2026"). If the latest value is more than 6 months old, show "No current reference prices".
- **v1 scope:** the 7 products with a monthly CSV.
- **Unit:** shown as "¢/kg (inferred)" until CNP confirms it.
- **Fruit PDFs** (weekly feria prices for orange, avocado, pineapple): later, not in v1.

**Done:** `scripts/fetch_prices.py` downloads the 7 CSVs into `data/feria_prices_monthly.csv` (#1).

**Done (2026-12-30, later):**
- "Did it go up?" section in the prototype (#3): latest feria price, change vs. the month before and vs. a year before. Older than 6 months: "No current reference prices". The same rule now hides old suggested prices in the season view.
- Validation (#2): stops on zero/negative prices, duplicated months or a change above 5x; marks changes above 2x as "jump" (13 in the history, none recent).
- Terms of use reviewed: none found; see `docs/data.md`.

**Done (2026-12-30, persona walkthrough):** see `docs/persona-review.md` (simulated, not validation). Spanish interface, search and "near me", phone layout, calculator (#7), WhatsApp sharing.

**Next:**
1. Send the email to CNP (reuse and unit, #4).
2. Show the prototype to 2 people (Phase 0) and write the go/no-go page.
3. Run `fetch_prices.py` again in late January: by February the July data turns 7 months old and stops showing.

## Now: prototype, one feature at a time

Finish each one before starting the next.

1. **Filter by fruit / vegetable** in the season view. The `type` column already exists in `season_2026.csv`.
2. **More products in the season view.** Extract more rows from the PIMA PDF. Each new row is checked against the PDF.
3. **Shopping budget calculator.** The user picks products and quantities and gets an approximate total using CNP suggested prices.
   - Show the date and unit of each price. Products without a CNP price say so; no made-up price.
   - It is an estimate: suggested prices, Metropolitan Area.
4. **Show the prototype to 2 people** (persona 1 profile) using the interview questions below.

## Interviews (with the prototype)

1. Tell me about the last time you went to the feria. How did you decide which one to go to?
2. How did you decide what to buy?
3. How did you know whether a price was good?
4. What went wrong or made you waste time or money?
5. What did you check before going, if anything?

Don't mention the app or AI until the end. Show the prototype last. Don't upload names or personal data of the people interviewed.

## Open questions

- What does it add compared to deferia.cr (UCR), which already shows days, places and products by canton?
- ~~Who is the first user?~~ Decided: the weekly regular (persona 1). To validate.
- Is there a history of CNP weekly lists to calculate an average in colones?
- Complete the list of markets.

## Out of scope for now

Mobile app, payments, price prediction or perfect coverage of the whole country.
