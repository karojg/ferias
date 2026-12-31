# Persona walkthrough of the prototype (2026-12-30)

> **Simulated, not validated.** Written by walking through the prototype as each proto-persona in `docs/proto-personas.md`. No real person was involved. It finds problems to fix before showing the prototype to real people; it does **not** count as the 2 interviews that close Phase 0.

Prototype state: commit `2452c4c`. Facts checked against `data/`: 53 markets, 9 with hours; 40 market rows sourced from La Teja (Dec. 2023); "Did it go up?" covers 7 products, latest month July 2026.

## Findings by persona

### 1. The weekly regular (68, Zapote)
Task: "Did tomato go up? What's in season?"
- ✅ "Did it go up?" answers it in one line: tomato ¢1,388/kg, +14% vs. the month before.
- ❌ **The site is in English.** This persona would leave at the first heading.
- ❌ "July 2026" in December: for someone who goes every Saturday, a 5-month-old price is not "this week".
- ⚠️ Small text (13–15 px) for sources and notes; "typical", "seasonal pattern" are abstract words.
- ⚠️ No way to share by WhatsApp, the likely channel.
- ❓ There is no market named Zapote in the list. Check whether one exists before showing the map to this persona.

### 2. The newcomer (27, Heredia centro)
Task: "Which feria near me, which day, what time?"
- ✅ Region "Heredia (6)" + Day filter answer "which day" quickly.
- ❌ **Hours: only 9 of 53 markets have hours.** "Hours to be confirmed" is the answer this persona came for.
- ❌ No "near me" or search by canton/district; province is too broad.
- ⚠️ No payment info (card, SINPE).
- ⚠️ On a phone, the full market list (53 items) is shown before anything else, so seasonal and price sections are far down.

### 3. The family budget (41, Paraíso, Cartago)
Task: "What's cheap this week for my basic list?"
- ✅ "Good time / Better to wait" lists help plan meals; Paraíso and Llanos de Santa Lucía appear on the map.
- ❌ **No budget calculator** (#7): the main thing this persona would use.
- ❌ Prices cover 7 products; fruit for the kids has no current price.
- ⚠️ The CNP monthly file does not say which region its average covers, so prices in Cartago may differ. *(Corrected: an earlier version said "Metropolitan Area"; that applies to the weekly suggested lists, not to this file.)*

### 4. The soda owner (52, Liberia)
Task: "Which products will go up in the coming months?"
- ✅ "When should I buy" chart (12 months) fits menu planning; Liberia is on the map.
- ⚠️ The seasonal pattern is wholesale (Cenada), which is closer to how this persona buys; the page could say so as a plus.
- ❓ Probably buys at Cenada or from suppliers, not ferias: may be out of scope (as assumed).

### 5. The student (21, San Pedro)
Task: "What's cheap and in season this month, on my phone?"
- ✅ "What to buy in December" is the simplest view for this persona.
- ⚠️ Vargas Araya (Montes de Oca) is in the list, but finding it means scrolling 21 San José markets.
- ⚠️ Same phone problem as persona 2: long list first.
- ⚠️ The dotted route and its English stop names are decorative; they don't help find anything.

## Data issues seen in the walkthrough

| Issue | Where | Severity |
|---|---|---|
| 44 of 53 markets without hours | `data/markets.csv` | High |
| Market data mostly from Dec. 2023 (40 rows) | `data/markets.csv` | High |
| Some sources are travel/directory sites, not official | `data/markets.csv` (Agenttravel, The Costa Rica Directory, Oreamuno Turístico) | Medium |
| Feria prices 5 months old; regional (Metropolitan Area) | `data/feria_prices_monthly.csv` | Medium, shown honestly |
| Only 7 products with a feria price | CNP publishes only 7 monthly CSVs | Medium, source limit |
| Missing markets (press mentions 66–79) | `data/markets.csv` | Medium |

## Proposed changes, by impact

1. **Spanish interface** (all personas; blocks persona 1).
2. **Market hours and dates:** fill in from an official source (Junta Nacional de Ferias / municipalities) and date each row.
3. **Phone layout:** cap the market list height on small screens, or collapse it.
4. **Search by canton or "near me"** (personas 2, 5).
5. **Budget calculator** (#7) for the 7 products with a current price (persona 3).
6. **Share by WhatsApp** (persona 1).
7. **Say that the region of the average is not stated** next to the price table.

## What only real interviews can answer

- Would persona 1 trust a CNP price more than their vendor?
- Is "which feria" or "what price" the bigger problem?
- Would anyone check the site **before** going?

## Changes made (2026-12-30)

| # | Change | Status |
|---|---|---|
| 1 | Spanish interface (texts, days, months, product names, market hours and addresses) | Done |
| 2 | Market hours | **Not done:** no official source found; see `docs/data.md` |
| 3 | Market list capped at 60% of the screen height on phones | Done |
| 4 | Search by name, canton or neighbourhood (accents ignored) and "Cerca de mí" (sorted by distance; location stays in the browser) | Done |
| 5 | Budget calculator for products with a current feria price | Done |
| 6 | Share prices and the shopping list by WhatsApp | Done |
| 7 | Note that the CNP file does not state the region | Done |

## Round 2 (2026-12-30): `docs/user-test.md` script with the dummies

Simulated again, not validation. Each task was checked against the real page in headless Chrome (search results, totals). How the personas react is a guess based on `docs/proto-personas.md`.

| Task | P1 Zapote, 68 | P2 Heredia, 27 | P3 Paraíso, 41 | P4 Liberia, 52 | P5 San Pedro, 21 |
|---|---|---|---|---|---|
| T1 feria near home on Saturday | ❌ "zapote" → 0 results, empty list with no message | ⚠️ 6 results, but "Heredia, centro" is Friday/Saturday with no hours | ✅ "Paraíso" (Saturday) | ✅ Liberia, Thursday 5 a.m.–6 p.m. (but not Saturday) | ❌ "san pedro" → 0 results; Vargas Araya (Montes de Oca) is in San Pedro but the search doesn't know that |
| T2 what to buy this month | ✅ | ✅ | ✅ | ⚠️ "% cheaper" is about Cenada wholesale; P4 buys wholesale, so useful | ✅ |
| T3 did tomato go up | ⚠️ finds +14%, but asks why the month says "julio" in December | ✅ | ✅ | ✅ | ✅ |
| T4 2 kg papa + 1 kg cebolla | ⚠️ taps Papa twice expecting 2 kg; the second tap does nothing | ✅ ₡2 743 | ✅ ₡2 743 | ⚠️ buys 20 kg: 19 taps on +1 | ✅ |
| T5 WhatsApp | ✅ | ✅ | ✅ | ✅ | ✅ |
| T6 best month for carrot | ✅ but too easy: Zanahoria is already selected by default | ✅ | ✅ | ✅ | ✅ |

### Findings

1. **Search finds nothing for neighbourhood names that aren't in the data** (Zapote, San Pedro), and an empty result shows a blank list. Checked: 0 results for both.
2. **Tapping a product key again does nothing.** Calculators add on each tap; P1 expects 2 taps = 2 kg.
3. **No quick way to enter large amounts** (P4).
4. **Saturday shows 33 ferias, only 5 with hours.** Known; no official source (see `docs/data.md`).
5. **"julio 2026" in December raises doubts.** The page doesn't say near the table why prices are 5 months old.
6. **Script bug:** T6 asks about the product that is selected by default, so it tests nothing.
7. **Not verified on a real phone:** headless Chrome won't go below 500 px wide. At 500 px nothing overflows and the market list is capped at 60% of the screen (454 of 757 px).

### Proposed changes

- Empty search: say "No encontramos ferias con «…»" and offer "Cerca de mí" and "ver todas".
- Search also matches districts/neighbourhoods: add an `area` column to `markets.csv` (e.g. Vargas Araya → San Pedro). Each value needs a source.
- Calculator: each tap on a product key adds 1 kg.
- Calculator: allow typing the kilos on the display, or add a +5 key.
- Under the "¿Subió?" table: "El CNP publica estos precios con unos meses de atraso."
- Script: change T6 to another product (e.g. aguacate) and choose the default product so it isn't the answer.

### Changes made (2026-12-30)

| Change | Status |
|---|---|
| Empty search says so and offers "Ver las más cercanas" and "Ver todas" | Done |
| Search by district and canton (official IGN boundaries, `scripts/add_areas.py`); "san pedro" now finds Vargas Araya | Done. Barrios such as Zapote still find nothing |
| Each tap on a product key adds 1 kg; new +5 key | Done |
| Note under "¿Subió?" on why the latest month is months old | Done |
| T6 in the script now asks about aguacate | Done |
