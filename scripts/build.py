"""Generates prototype/index.html from data/. Usage: python3 scripts/build.py"""
import csv, json, math
from pathlib import Path

R = Path(__file__).resolve().parent.parent
DAYS = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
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
            [DAYS.index(d) for d in m["days"].split("|")], m["hours"], m["address"], m["source"]]
           for m in rows("markets.csv")]
prices = {p["product"]: [int(p["price_colones"]), p["unit"],
                         f'{MONTHS[int(p["from"][5:7]) - 1].capitalize()}. {p["from"][:4]}']
          for p in rows("suggested_prices.csv")}
products = [[s["product"], s["type"][0], prices.get(s["product"], 0), [float(s[m]) for m in MONTHS]]
            for s in rows("season_2026.csv")]
labels = [[n, *point(lo, la)] for n, (la, lo) in LABELS.items()]


def lines(xs):
    return ",\n".join(json.dumps(x, ensure_ascii=False) for x in xs)


data = (f"const PROV=[\n{lines(provinces())}];\nconst LAB={json.dumps(labels, ensure_ascii=False)};\n"
        f"// name, province, x, y, days (0=sunday), hours, address, source\nconst MKT=[\n{lines(markets)}];\n"
        f"// product, type, [price, unit, date], index jan..dec\nconst PRD=[\n{lines(products)}];")
html = (R / "prototype/template.html").read_text(encoding="utf-8").replace("/*DATA*/", data)
(R / "prototype/index.html").write_text(html, encoding="utf-8")
print(f"{len(markets)} markets, {len(products)} products, {len(prices)} prices")
