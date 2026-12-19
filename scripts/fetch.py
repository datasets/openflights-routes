"""Download the OpenFlights route, airline, airport and plane databases (.dat files) into archive/.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://raw.githubusercontent.com/jpatokal/openflights/master/data/"

for name in ("routes.dat", "airlines.dat", "airports.dat", "planes.dat"):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=120) as r:
        (ROOT / "archive" / name).write_bytes(r.read())
