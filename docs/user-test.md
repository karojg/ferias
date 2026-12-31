# User test: 2 people (Phase 0)

Goal: find out whether a real feria shopper understands the prototype and would use it. With 2 people this gives signals, not proof.

## Who

- 2 people who go to the feria at least twice a month (persona 1 profile). If possible, one older than 55 and one who shops on a budget (persona 3).
- Not people who helped build this.

## Rules

- Ask for verbal consent. Don't record audio or video, don't write down names. Use P1 and P2 and an age range.
- Use the person's own phone if possible, otherwise your laptop.
- Don't help. If they ask "what do I do?", answer "¿qué haría usted?". Write down where they got stuck.
- About 20 minutes.

## Script (in Spanish, as said to the participant)

### 1. Opening (1 min)

"Gracias por ayudarme. Estoy probando una idea, no a usted: si algo no se entiende, es culpa del diseño. Puede pensar en voz alta. No grabo nada ni anoto su nombre. ¿Le parece bien?"

### 2. Before the prototype (5 min)

Use the interview questions in `docs/plan.md`. Don't mention the app yet.

1. Cuénteme la última vez que fue a la feria. ¿Cómo decidió a cuál ir?
2. ¿Cómo decidió qué comprar?
3. ¿Cómo supo si un precio estaba bien?
4. ¿Qué salió mal o le hizo perder tiempo o plata?
5. ¿Revisó algo antes de ir?

### 3. Tasks with the prototype (10 min)

Read each task aloud. Don't point at the screen.

| # | Task (say this) | It worked if | Tests |
|---|---|---|---|
| T1 | "Busque una feria cerca de donde vive que abra el sábado." | They find it within 1 min, with search (name, district or canton), "Cerca de mí" or the map | Map, filters, search |
| T2 | "¿Qué conviene comprar este mes?" | They name 2 products from "Buen momento" | Season view |
| T3 | "¿El tomate está más caro que el mes pasado? ¿Cuánto?" | They say +14% (or "subió") from the table | "¿Subió?" table |
| T4 | "Arme su compra: 2 kilos de papa y 1 de cebolla. ¿Cuánto le saldría?" | They reach ≈ ₡2 743 with the calculator (Papa twice, Cebolla once) | Calculator |
| T5 | "Mándele esa lista a alguien por WhatsApp." (Stop before they send it.) | They find the "= WhatsApp" key | Sharing |
| T6 | "¿Cuándo es mejor comprar aguacate?" | They pick "Aguacate Hass (nacional)" and read the best month from the chart | Product selector, bar chart |

Zanahoria is selected by default, so T6 asks about another product. T3 and T4 use July 2026 data. If `fetch_prices.py` brings new data, update the expected answers first.

### 4. Closing questions (4 min)

1. ¿Qué fue lo más útil? ¿Y lo más confuso?
2. ¿Le cree a los precios? ¿Por qué sí o no?
3. "Los precios son de julio." ¿Le sirven igual?
4. ¿Lo usaría antes de ir a la feria? ¿Cada cuánto?
5. Si pudiera cambiar una cosa, ¿cuál sería?

## What to write down per person

```
P_  · age range: __ · goes to the feria: __ times/month · device: phone/laptop

Before the prototype (key quotes):
-

Tasks: ✅ done alone / ⚠️ with trouble / ❌ couldn't
T1 _  T2 _  T3 _  T4 _  T5 _  T6 _
Where they got stuck:
-

Closing answers:
-

Surprises (things I didn't expect):
-
```

Write the notes on the same day. Don't save names or contact details in the repo.

## Go / no-go (proposal, adjust before the test)

Decide afterwards in a short page (`docs/discovery.md`), using the 2 sessions:

- **Go** if both people finish T1, T3 and T4 alone **and** at least one says they would use it before going to the feria.
- **Change before continuing** if a task fails for both people: fix it and test again.
- **No-go / rethink** if neither person would use it, or if the price data being months old makes it useless for them.
