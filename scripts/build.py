"""Build data/*.csv from the OpenFlights .dat files: add header rows, turn \\N into blanks, and count routes per
airport for the chart.

    python3 scripts/build.py
"""
import collections, csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLS = {
    "routes": ["airline", "airline_id", "source_airport", "source_airport_id", "destination_airport", "destination_airport_id", "codeshare", "stops", "equipment"],
    "airlines": ["airline_id", "name", "alias", "iata", "icao", "callsign", "country", "active"],
    "airports": ["airport_id", "name", "city", "country", "iata", "icao", "latitude", "longitude", "altitude_ft", "utc_offset", "dst", "tz", "type", "source"],
}


def read(name):
    rows = []
    for r in csv.reader(open(ROOT / "archive" / f"{name}.dat", encoding="utf-8", newline="")):
        if len(r) != len(COLS[name]):
            raise SystemExit(f"{name}: {len(r)} fields in {r}")
        # The .dat files escape apostrophes (Xi\'an, sometimes d\\'Haiti): drop the escape marks.
        rows.append({k: ("" if v == "\\N" else re.sub(r"\\+'", "'", v).strip()) for k, v in zip(COLS[name], r)})
    return rows


def write(name, rows, fields):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    (ROOT / "data").mkdir(exist_ok=True)
    routes, airlines, airports = read("routes"), read("airlines"), read("airports")
    for r in routes:
        r["codeshare"] = "true" if r["codeshare"] == "Y" else "false"
    for a in airlines:
        a["active"] = {"Y": "true", "N": "false"}.get(a["active"].upper(), "")
    write("routes", routes, COLS["routes"])
    write("airlines", airlines, COLS["airlines"])
    write("airports", airports, COLS["airports"])
    by_id = {a["airport_id"]: a for a in airports}
    out, dests, codes = collections.Counter(), collections.defaultdict(set), collections.defaultdict(collections.Counter)
    for r in routes:
        if r["source_airport_id"] in by_id:
            out[r["source_airport_id"]] += 1
            codes[r["source_airport_id"]][r["source_airport"]] += 1
            dests[r["source_airport_id"]].add(r["destination_airport_id"] or r["destination_airport"])
    top = []
    for aid, n in sorted(out.items(), key=lambda kv: (-len(dests[kv[0]]), -kv[1])):
        a = by_id[aid]
        # label with the code the 2014 routes use (Istanbul Ataturk was IST then; airports.dat now has ISL)
        top.append({"airport_id": aid, "airport": f"{a['city']} ({codes[aid].most_common(1)[0][0]})", "name": a["name"], "country": a["country"],
                    "destinations": len(dests[aid]), "departing_routes": n})
    write("airports-by-routes", top, list(top[0].keys()))
    print(len(routes), "routes,", len(airlines), "airlines,", len(airports), "airports")


if __name__ == "__main__":
    main()
