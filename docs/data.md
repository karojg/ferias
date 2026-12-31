# Data: sources and limits

**Markets.** La Teja articles (Dec. 2023) with information from the Junta Nacional de Ferias, an undated Junta list and local guides. The source is on each row.
- There are 53. The press mentions 66, 73 and 79: markets are missing.
- Coordinates are for the town, not the entrance. Lomas del Río (Pavas) falls just outside the San José outline.
- Empty hours means "to be confirmed".

**Season.** [PIMA 2026 calendar](https://www.pima.go.cr/wp-content/uploads/2026/05/Frutas-y-Hortalizas-Calendario-Estacionalidad-segun-Precios-para-el-ano-2026.pdf), with Cenada wholesale prices from 2018 to 2025.
- It is an index, not colones. 1 is read as the typical level; the PDF does not define the scale.
- Extracted from the PDF with help from a model. 12 products were cross-checked in a second reading; the rest still need checking against the PDF.
- It does not include every product or variety in the calendar.
- Product names were translated to English; the PDF uses the Spanish names.

**Prices.** CNP suggested lists for August 15–17, 2025 and September 4–6, 2026, taken from news media.
- They are two separate dates, not a historical average.
- They are suggested prices and apply to the Metropolitan Area.
- Don't compare across different units (kg, unit, bunch, head).

**CNP price sources reviewed (2026-12-25).** From [CNP national prices](https://www.cnp.go.cr/sim/Precios_Nacionales.aspx).
- *Monthly, per product (CSV):* URL pattern `https://www.cnp.go.cr/sim/precios/precios_nacionales/precios_nacionales_mensuales/<product>/PNH_<product>_2000-2026.csv`. Works for `zanahoria` and `tomate`; `papa` and `cebolla` return 404 (different name, unknown). The `2026` in the name will likely change each year. Example: `PNH_zanahoria_2000-2026.csv`. Pipe-separated, Latin-1. Columns: year, month, PRODUCTOR, CENADA, BORBON, FERIAS, SUPERMERCADOS. Last value in the carrot file: July 2026. Unit not stated in the file (footnote "1/" not included): to confirm.
- *Weekly monitoring (PPTX):* [example, week 49 2026](https://www.cnp.go.cr/sim/precios/precios_nacionales/precios_nacionales/monitoreos/2026/M_Precios_47-semana_49-2026.pptx). Power BI images, not data. Source stated on the slide: supermarket reports. 5 vegetables. The number after `M_Precios_` is not the week, so the URL is not predictable.
- *Market alerts (PDF):* bimonthly report with text and charts. Consumer prices are from supermarkets.
- The site has bot protection on its pages; direct file URLs download with a normal request.

**Provinces.** Natural Earth, public domain.

To do: review the terms of use of each source.
