"""Downloads CNP monthly national prices (one CSV per product) into data/feria_prices_monthly.csv.

Usage: python3 scripts/fetch_prices.py

- The file list comes from the JSON the CNP page itself uses, so URLs are not guessed.
- Polite: identifying User-Agent and a pause between requests. Run it once a month.
- If the site answers with something that is not the expected data (a bot challenge,
  an error page, a new format), it stops with a message and does not write anything.
"""
import csv, html, io, json, os, re, ssl, sys, time, urllib.request
from datetime import date
from pathlib import Path

R = Path(__file__).resolve().parent.parent
OUT = R / "data" / "feria_prices_monthly.csv"
SITE = "https://www.cnp.go.cr"
LIST = SITE + "/app_httphandlers/subsitios.ashx?format=json&id={}"
ROOT = 515  # folder "Precios Nacionales Mensuales"
UA = "ferias-cr-prototype/0.1 (personal learning project; monthly)"
PAUSE = 2  # seconds between requests
MONTHS = "ene feb mar abr may jun jul ago sep oct nov dic".split()
MARKET_COLS = ["productor", "cenada", "borbon", "ferias", "supermercados"]
UNIT = "CRC/kg (inferred, see docs/data.md)"


def tls():
    """Verified TLS. python.org builds on macOS may ship without CA certificates: fall back to the system's."""
    ctx = ssl.create_default_context()
    if not os.path.exists(ssl.get_default_verify_paths().openssl_cafile) and os.path.exists("/etc/ssl/cert.pem"):
        ctx.load_verify_locations("/etc/ssl/cert.pem")
    return ctx


CTX = tls()


def fail(msg):
    sys.exit(f"ERROR: {msg}\nNothing was written.")


def get(url):
    time.sleep(PAUSE)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
            return r.read(), r.headers.get("Content-Type", "")
    except Exception as e:
        fail(f"could not download {url}: {e}")


def get_json(url):
    body, ctype = get(url)
    if "json" not in ctype:
        fail(f"expected JSON from {url}, got '{ctype}'. The site may be asking for a bot check.")
    return json.loads(body)


def product_files():
    """[(product, csv_url)] for every product folder with a PNH_*.csv file."""
    tree = get_json(LIST.format(ROOT) + "&tree=1")
    out = []
    for node in tree[0]["nodes"] or []:
        if node["nodes"]:  # folders with subfolders (grains, fruits) are other reports
            continue
        for f in get_json(LIST.format(node["idSubsitio"])):
            if re.search(r"/PNH_[^/]+\.csv$", f["URL"]):
                out.append((html.unescape(node["text"]), SITE + "/" + f["URL"].replace(" ", "%20")))
    return out


COLUMNS = {  # normalized header -> output column
    "ANO": "year", "MES": "month", "MESES": "month", "TIPODEYUCA": "variety",
    "PRODUCTOR": "productor", "CENADA": "cenada", "BORBON": "borbon",
    "FERIAS": "ferias", "SUPERMERCADOS": "supermercados",
}
EMPTY = {"", "nd"}  # "N.D." = not available


def norm(h):
    h = h.upper().translate(str.maketrans("ÁÉÍÓÚÑ", "AEIOUN"))
    h = re.sub(r"[^A-Z]", "", h)
    return h


def number(v, product, line):
    if re.sub(r"[^a-z]", "", v.lower()) in EMPTY and not re.search(r"\d", v):
        return ""
    v = v.replace(",", ".")  # no thousands separators in these files; comma is a decimal
    if not re.fullmatch(r"\d+(\.\d+)?", v):
        fail(f"{product}: price is not a number in {line}.")
    return v


def parse(product, url):
    body, ctype = get(url)
    if "html" in ctype:
        fail(f"expected a CSV from {url}, got an HTML page.")
    text = body.decode("latin-1")
    first = text.splitlines()[0]
    reader = csv.reader(io.StringIO(text), delimiter="|" if "|" in first else ",")
    head = [norm(h) for h in next(reader)]
    unknown = [h for h in head if h not in COLUMNS]
    if unknown or "FERIAS" not in head:
        fail(f"{product}: unexpected columns {head}. The format may have changed.")
    cols = [COLUMNS[h] for h in head]
    rows = []
    for line in reader:
        if not line or not line[0].strip():
            continue
        r = dict(zip(cols, (x.strip() for x in line)))
        month = r["month"].lower()
        note = "*" if month.endswith("*") else ""  # meaning of the asterisk is not stated
        m = month.rstrip("*")[:3].replace("set", "sep")
        if not r["year"].isdigit() or m not in MONTHS:
            fail(f"{product}: unexpected row {line}.")
        prices = {k: number(r.get(k, ""), product, line) for k in MARKET_COLS}
        if not any(prices.values()):  # months not published yet
            continue
        rows.append({"product": product, "variety": r.get("variety", ""),
                     "month": f"{r['year']}-{MONTHS.index(m) + 1:02d}", **prices, "note": note})
    if not rows:
        fail(f"{product}: no prices in {url}.")
    return rows


HARD = 5  # a month-over-month change bigger than this stops the run
FLAG = 2  # bigger than this is kept but marked "jump" in the note column


def validate(rows):
    """Stops on impossible data; marks unusual feria changes. Returns the flagged rows."""
    flagged, prev, seen = [], {}, set()
    for r in rows:  # sorted by product, variety, month
        key = (r["product"], r["variety"])
        if key + (r["month"],) in seen:
            fail(f"{key} {r['month']}: duplicated month.")
        seen.add(key + (r["month"],))
        for k in MARKET_COLS:
            if r[k] and float(r[k]) <= 0:
                fail(f"{key} {r['month']}: {k} price is {r[k]}.")
        if not r["ferias"]:
            continue
        x = float(r["ferias"])
        if key in prev:
            ratio = x / prev[key][1]
            if ratio > HARD or ratio < 1 / HARD:
                fail(f"{key}: feria price went from {prev[key][1]:g} ({prev[key][0]}) to {x:g} ({r['month']}).")
            if ratio > FLAG or ratio < 1 / FLAG:
                r["note"] = " ".join(filter(None, [r["note"], "jump"]))
                flagged.append(f"{key[0]} {key[1]} {prev[key][0]} -> {r['month']}: {prev[key][1]:g} -> {x:g}".replace("  ", " "))
        prev[key] = (r["month"], x)
    return flagged


def main():
    files = product_files()
    if not files:
        fail("no product CSVs found in the CNP list.")
    today = date.today().isoformat()
    rows = []
    for product, url in files:
        got = parse(product, url)
        for r in got:
            r.update(unit=UNIT, source=url, downloaded=today)
        rows += got
        feria = [r["month"] for r in got if r["ferias"]]
        print(f"{product}: {len(got)} rows, latest feria price {max(feria) if feria else 'none'}")
    rows.sort(key=lambda r: (r["product"], r["variety"], r["month"]))
    flagged = validate(rows)
    if flagged:
        print(f"{len(flagged)} unusual feria changes (more than {FLAG}x), kept and marked 'jump':")
        print("\n".join("  " + f for f in flagged))
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["product", "variety", "month", *MARKET_COLS,
                                          "note", "unit", "source", "downloaded"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(files)} products, {len(rows)} rows -> {OUT.relative_to(R)}")


if __name__ == "__main__":
    main()
