"""Add the canton and district of each market to data/markets.csv.

Looks up each market's approximate coordinates in the official district
boundaries of the Instituto Geográfico Nacional (SNIT WFS, layer
limitedistrital_5k). Run it again after adding markets. It stops and writes
nothing if a lookup fails or returns something unexpected.
"""

import csv
import json
import ssl
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

WFS = "https://geos.snitcr.go.cr/be/IGN_5_CO/wfs"
LAYER = "IGN_5_CO:limitedistrital_5k"
UA = "ferias-cr-prototype/0.1 (personal learning project)"
PAUSE = 1
CSV = Path(__file__).resolve().parent.parent / "data" / "markets.csv"


def tls():
    ctx = ssl.create_default_context()
    if not ctx.get_ca_certs() and Path("/etc/ssl/cert.pem").exists():
        ctx.load_verify_locations("/etc/ssl/cert.pem")
    return ctx


def name(s):
    """SAN JUAN DE DIOS -> San Juan de Dios (connectors stay lowercase, except first)."""
    words = s.title().split()
    small = {"De", "Del", "La", "El", "Los", "Las", "Y"}
    # "El" after "de" is part of a proper name: San Isidro de El General
    return " ".join(
        w.lower() if i and w in small and not (w == "El" and words[i - 1] == "De") else w
        for i, w in enumerate(words)
    )


def district(lat, lon, ctx):
    query = urllib.parse.urlencode({
        "service": "WFS", "version": "1.1.0", "request": "GetFeature",
        "typeName": LAYER, "outputFormat": "application/json",
        "propertyName": "PROVINCIA,CANTÓN,DISTRITO",
        "CQL_FILTER": f"INTERSECTS(SHAPE, SRID=4326;POINT({lon} {lat}))",
    })
    req = urllib.request.Request(f"{WFS}?{query}", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
        data = json.load(r)  # raises if the answer is not JSON
    found = [f["properties"] for f in data.get("features", [])]
    if len(found) != 1:
        raise SystemExit(f"{lat},{lon}: expected 1 district, got {len(found)}. Nothing written.")
    p = found[0]
    return name(p["PROVINCIA"]), name(p["CANTÓN"]), name(p["DISTRITO"])


def main():
    ctx = tls()
    rows = list(csv.DictReader(CSV.open(encoding="utf-8")))
    today = date.today().isoformat()
    for r in rows:
        prov, canton, dist = district(r["lat_approx"], r["lon_approx"], ctx)
        if prov.lower() != r["province"].lower():
            print(f"  note: {r['name']} is in {prov} by coordinates, {r['province']} in the CSV")
        r["canton"], r["district"] = canton, dist
        r["area_source"] = f"IGN, límites distritales (SNIT), {today}, desde coordenadas aproximadas"
        print(f"{r['name']}: {dist}, {canton}")
        time.sleep(PAUSE)
    fields = list(rows[0].keys())
    with CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} markets updated")


if __name__ == "__main__":
    main()
