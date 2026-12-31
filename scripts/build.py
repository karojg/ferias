"""Generates prototype/index.html from data/. Usage: python3 scripts/build.py"""
import csv, json, math
from pathlib import Path

R = Path(__file__).resolve().parent.parent
DAYS = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
MESES = "ene. feb. mar. abr. may. jun. jul. ago. set. oct. nov. dic.".split()
UNITS = {"kg": "kg", "unit": "unidad", "bunch": "rollo", "head": "cabeza"}
LABELS = {  # lat, lon of each province's name
    "San José": (9.62, -84.12), "Alajuela": (10.62, -84.62), "Heredia": (10.52, -84.0),
    "Cartago": (9.78, -83.62), "Guanacaste": (10.42, -85.3), "Puntarenas": (8.98, -83.2),
    "Limón": (9.85, -83.25),
}
K = math.cos(math.radians(10))


def point(lon, lat):
    """Degrees to SVG units."""
    return round((lon + 86.05) * K * 250, 1), round((11.3 - lat) * 250, 1)


def simplify(p, tol):
    """Ramer-Douglas-Peucker: fewer vertices, same shape."""
    if len(p) < 3:
        return p
    (x1, y1), (x2, y2) = p[0], p[-1]
    length = math.hypot(x2 - x1, y2 - y1)
    ds = [abs((y2 - y1) * x - (x2 - x1) * y + x2 * y1 - y2 * x1) / length if length > 1e-6
          else math.hypot(x - x1, y - y1) for x, y in p]
    i = max(range(len(p)), key=ds.__getitem__)
    if ds[i] <= tol:
        return [p[0], p[-1]]
    return simplify(p[:i + 1], tol)[:-1] + simplify(p[i:], tol)


def rows(name):
    with open(R / "data" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def provinces():
    out = []
    for f in json.loads((R / "data/provinces.geojson").read_text(encoding="utf-8"))["features"]:
        g = f["geometry"]
        d = ""
        for pol in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            if min(c[1] for c in pol[0]) < 7:  # Cocos Island is left off the map
                continue
            r = [point(*c[:2]) for c in pol[0]]
            m = len(r) // 2
            q = simplify(r[:m + 1], .2)[:-1] + simplify(r[m:], .2)
            d += "M" + "L".join("%g %g" % c for c in q) + "Z"
        out.append([f["properties"]["province"], d])
    return out


markets = [[m["name"], m["province"], *point(float(m["lon_approx"]), float(m["lat_approx"])),
            [DAYS.index(d) for d in m["days"].split("|")], m["hours"], m["address"], m["source"],
            float(m["lat_approx"]), float(m["lon_approx"]), m["canton"], m["district"]]
           for m in rows("markets.csv")]
prices = {p["product"]: [int(p["price_colones"]), UNITS[p["unit"]],
                         f'{MESES[int(p["from"][5:7]) - 1]} {p["from"][:4]}', p["from"]]
          for p in rows("suggested_prices.csv")}
spanish = {r["product"]: r["spanish"] for r in rows("product_names.csv")}
products = [[spanish[s["product"]], s["type"][0], prices.get(s["product"], 0), [float(s[m]) for m in MONTHS]]
            for s in rows("season_2026.csv")]
labels = [[n, *point(lo, la)] for n, (la, lo) in LABELS.items()]
NAMES = {"Yuca parafinada": "parafinada", "Yuca sin parafina": "sin parafina"}


def rises():
    """Latest CNP feria price per product, with the previous month and the same month a year before."""
    series = {}
    for r in rows("feria_prices_monthly.csv"):
        if r["ferias"]:
            series.setdefault((r["product"], r["variety"]), {})[r["month"]] = (float(r["ferias"]), r["note"])
    out = []
    for (prod, var), s in sorted(series.items()):
        last = max(s)
        y, m = int(last[:4]), int(last[5:])
        prev = f"{y - (m == 1)}-{(m - 2) % 12 + 1:02d}"
        ago = f"{y - 1}-{m:02d}"
        name = NAMES.get(prod, prod) + (f" ({NAMES.get(var, var)})" if var else "")
        out.append([name, last, round(s[last][0]), round(s[prev][0]) if prev in s else 0,
                    round(s[ago][0]) if ago in s else 0, "jump" in s[last][1]])
    return out


def lines(xs):
    return ",\n".join(json.dumps(x, ensure_ascii=False) for x in xs)


data = (f"const PROV=[\n{lines(provinces())}];\nconst LAB={json.dumps(labels, ensure_ascii=False)};\n"
        f"// name, province, x, y, days (0=sunday), hours, address, source, lat, lon, canton, district\nconst MKT=[\n{lines(markets)}];\n"
        f"// product, type, [price, unit, date label, iso date], index jan..dec\nconst PRD=[\n{lines(products)}];\n"
        f"// CNP monthly feria price: product, month, price, previous month, same month a year before, unusual jump\n"
        f"const RISE=[\n{lines(rises())}];")
html = (R / "prototype/template.html").read_text(encoding="utf-8").replace("/*DATA*/", data)
(R / "prototype/index.html").write_text(html, encoding="utf-8")
print(f"{len(markets)} markets, {len(products)} products, {len(prices)} prices")
