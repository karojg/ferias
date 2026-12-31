# Data: sources and limits

**Markets.** La Teja articles (Dec. 2023) with information from the Junta Nacional de Ferias, an undated Junta list and local guides. The source is on each row.
- There are 53. The press mentions 66, 73 and 79: markets are missing.
- Coordinates are for the town, not the entrance. Lomas del Río (Pavas) falls just outside the San José outline.
- Empty hours means "to be confirmed".

**Season.** [PIMA 2026 calendar](https://www.pima.go.cr/wp-content/uploads/2026/05/Frutas-y-Hortalizas-Calendario-Estacionalidad-segun-Precios-para-el-ano-2026.pdf), with Cenada wholesale prices from 2018 to 2025.
- It is an index, not colones. 1 is read as the typical level; the PDF does not define the scale.
- Extracted from the PDF with help from a model. 12 products were cross-checked in a second reading; the rest still need checking against the PDF.
- It does not include every product or variety in the calendar.
- Product names were translated to English in `season_2026.csv`; the page shows Spanish names from `data/product_names.csv`, translated back by us. Still to check against the PDF's exact names.

**Prices.** CNP suggested lists for August 15–17, 2025 and September 4–6, 2026, taken from news media.
- They are two separate dates, not a historical average.
- They are suggested prices and apply to the Metropolitan Area.
- Don't compare across different units (kg, unit, bunch, head).

**CNP price sources reviewed (2026-12-25).** From [CNP national prices](https://www.cnp.go.cr/sim/Precios_Nacionales.aspx).
- *Monthly, per product (CSV):* only **7 products**: cebolla, jengibre, papa, tiquisque, tomate, yuca, zanahoria. Pattern `.../precios_nacionales_mensuales/<product>/PNH_<product>_<first year>-2026.csv`; the first year changes by product (papa and cebolla: 1996; jengibre: 2001; the rest: 2000), so don't guess URLs. The file list comes from the JSON the page itself uses: `https://www.cnp.go.cr/app_httphandlers/subsitios.ashx?format=json&id=515&tree=1` (folders) and `?format=json&id=<folder id>` (files). Pipe-separated, Latin-1. Columns: year, month, PRODUCTOR, CENADA, BORBON, FERIAS, SUPERMERCADOS. Last value (carrot, tomato): July 2026. The header is not identical across files (`PRODUCTOR 1/` vs `PRODUCTOR1`).
- *Formats differ by file:* pipe or comma separated, columns in different order, some markets missing (ginger has no Borbón or supermarkets), cassava has two varieties, `N.D.` for not available, one decimal comma (`87,5`), one month with an asterisk (`Abr*`, meaning not stated; kept in the `note` column). `scripts/fetch_prices.py` handles these and stops on anything else.
- *Unit of the monthly CSV:* not stated. CNP's own xlsx of the same data says "la unidad no se especifica en el CSV". **Cross-check (2026-12-30):** April 2026 values for tomato, onion and potato in the PRODUCTOR, CENADA and SUPERMERCADOS columns match the market alerts PDF (Mar–Apr 2026), which states ¢/kg (potato supermarket: 1264 vs 1261; the rest exact). So ¢/kg is well supported for those columns; the FERIAS column is not in that PDF, so for it ¢/kg is an inference.
- *Monthly fruit reports (PDF):* `.../precios_nacionales_mensuales/frutas/2026/PNS_Frutas_<mm>-30-<mm>-2026.pdf`. Orange, avocado and pineapple, with **weekly** prices for Cenada, Borbón, **Ferias** and supermarkets, unit stated (e.g. ¢/unidad). The November 2026 report has weeks up to Nov 23. More current than the CSVs, but PDF.
- *Other monthly folders:* organic products CSV (2021–2026), comparison and basic-basket presentations.
- *Weekly monitoring (PPTX):* [example, week 49 2026](https://www.cnp.go.cr/sim/precios/precios_nacionales/precios_nacionales/monitoreos/2026/M_Precios_47-semana_49-2026.pptx). Power BI images, not data. Source stated on the slide: supermarket reports. 5 vegetables. The number after `M_Precios_` is not the week, so the URL is not predictable.
- *Market alerts (PDF):* bimonthly report with text and charts. Consumer prices are from supermarkets.
- The site has bot protection on its pages; direct file URLs download with a normal request.

**Provinces.** Natural Earth, public domain.

**Terms of use (reviewed 2026-12-30).**
- No terms of use or license found on cnp.go.cr or pima.go.cr (web search and site pages). Not finding them is not the same as permission.
- Both are public institutions. Costa Rica's open public data decree ([Decreto 40199-MP](https://leap.unep.org/en/countries/cr/national-legislation/decreto-no-40199-mp-apertura-de-datos-publicos)) asks institutions to publish public data openly; the exact reuse wording was not confirmed.
- Meanwhile: always cite the source and date, link to the original file, download politely (once a month, identifying User-Agent), and ask CNP to confirm reuse and the unit.
- La Teja and other news media: used only to locate data, never republished.

**Market hours (searched 2026-12-30).** No official list with hours found (Junta Nacional de Ferias, CNP, municipalities). Only travel guides, which contradict each other (e.g. Zapote: Saturday 5 a.m.–1 p.m. in one guide, Sunday in another). Not added. According to [The Tico Times (June 2026)](https://ticotimes.net/2026/06/17/farmers-markets-the-best-place-to-buy-local), deferia.cr no longer works and recommends asking each municipality. Zapote is not in `markets.csv`.

**Canton and district (2026-12-30).** `canton`, `district` and `area_source` in `markets.csv` come from `scripts/add_areas.py`, which looks up each market's approximate coordinates in the official district boundaries of the Instituto Geográfico Nacional (SNIT WFS `IGN_5_CO:limitedistrital_5k`). Because the coordinates mark the town, not the entrance, a market near a boundary can land in the neighbouring district: "Lomas del Río, Pavas" comes out as Uruca. Neighbourhoods (barrios) such as Zapote have no official boundary in this layer, so a search for "zapote" still finds nothing.

**Language.** `markets.csv` hours, addresses and source labels are now in Spanish (2026-12-30).

**Display names.** "¿Subió?" uses the CNP product names as they come (Cebolla, Yuca parafinada…).
