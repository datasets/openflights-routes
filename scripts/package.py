"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
S = lambda name, desc: F(name, "string", desc)
pkg = {
    "name": "openflights-routes",
    "title": "OpenFlights Airline Routes, 2014",
    "description": "In June 2014 Frankfurt, Paris Charles de Gaulle and Amsterdam had direct flights to more airports than anywhere else, while Atlanta had the most airline routes. The OpenFlights route database: 67,663 routes between about 3,300 airports flown by about 550 airlines, a frozen snapshot from June 2014, with the OpenFlights airline and airport tables needed to read it.",
    "status": "enriched",
    "version": "2026.12.0",
    "keywords": [
        "OpenFlights routes", "airline routes dataset", "flight routes CSV", "airport network graph data",
        "routes.dat OpenFlights", "airline database", "airports database IATA ICAO", "global air network 2014",
        "busiest airports by destinations", "network analysis dataset", "airport connections", "flight route map data",
    ],
    "licenses": [{"name": "ODbL-1.0", "title": "Open Database License 1.0 (individual contents under the Database Contents License), as stated by OpenFlights",
                  "path": "https://opendatacommons.org/licenses/odbl/1-0/"}],
    "sources": [{"title": "OpenFlights / Airline Route Mapper: airport, airline and route databases", "path": "https://openflights.org/data.php"},
                {"title": "OpenFlights data files (GitHub, jpatokal/openflights)", "path": "https://github.com/jpatokal/openflights/tree/master/data"}],
    "upkeep": {"mode": "frozen", "snapshot": "2026-12-19"},
    "resources": [
        {"path": "data/routes.csv", "name": "routes", "title": "Airline routes, June 2014 (one row per airline per airport pair)",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             S("airline", "Airline IATA (2-letter) or ICAO (3-letter) code."),
             S("airline_id", "OpenFlights airline id (airlines.airline_id)."),
             S("source_airport", "Departure airport IATA or ICAO code, as in 2014."),
             S("source_airport_id", "OpenFlights airport id of the departure airport (airports.airport_id); blank if not matched."),
             S("destination_airport", "Arrival airport IATA or ICAO code, as in 2014."),
             S("destination_airport_id", "OpenFlights airport id of the arrival airport; blank if not matched."),
             F("codeshare", "boolean", "True if the route is a codeshare, flown by another airline."),
             F("stops", "integer", "Number of stops (0 for nonstop)."),
             S("equipment", "Aircraft types usually flown, space-separated codes (see the OpenFlights planes table)."),
         ], "primaryKey": ["airline", "source_airport", "destination_airport"]}},
        {"path": "data/airlines.csv", "name": "airlines", "title": "Airlines (OpenFlights airline database)",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             S("airline_id", "OpenFlights airline id."), S("name", "Airline name."), S("alias", "Alias, if any."),
             S("iata", "2-letter IATA code."), S("icao", "3-letter ICAO code."), S("callsign", "Callsign."), S("country", "Country or territory."),
             F("active", "boolean", "True if OpenFlights recorded the airline as operating."),
         ], "primaryKey": ["airline_id"]}},
        {"path": "data/airports.csv", "name": "airports", "title": "Airports (OpenFlights airport database, May 2019)",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             S("airport_id", "OpenFlights airport id."), S("name", "Airport name."), S("city", "Main city served."), S("country", "Country or territory."),
             S("iata", "3-letter IATA code, as of May 2019."), S("icao", "4-letter ICAO code."),
             F("latitude", "number", "Latitude, decimal degrees."), F("longitude", "number", "Longitude, decimal degrees."),
             F("altitude_ft", "number", "Altitude, feet."), S("utc_offset", "Hours offset from UTC."), S("dst", "Daylight saving time rule (E, A, S, O, Z, N, U)."),
             S("tz", "Time zone (tz database name)."), S("type", "Type: airport, station, port or unknown."), S("source", "Where OpenFlights got the record."),
         ], "primaryKey": ["airport_id"]}},
        {"path": "data/airports-by-routes.csv", "name": "airports-by-routes", "title": "Airports ranked by direct destinations, June 2014",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             S("airport_id", "OpenFlights airport id."), S("airport", "City and the airport code the routes use."), S("name", "Airport name."), S("country", "Country."),
             F("destinations", "integer", "Number of different airports with a route from this airport."),
             F("departing_routes", "integer", "Number of departing routes (each airline on an airport pair counts once)."),
         ], "primaryKey": ["airport_id"]}},
    ],
    "views": [{
        "name": "top-airports",
        "title": "Frankfurt, Paris and Amsterdam flew direct to the most airports in 2014",
        "description": "Number of different airports with a direct route from each airport, the 23 airports with routes to 150 or more, June 2014 (OpenFlights route database).",
        "resourceName": "airports-by-routes",
        "specType": "plot",
        "spec": {
            "height": 460, "marginLeft": 170,
            "x": {"grid": True, "label": "Airports with a direct route"},
            "y": {"label": None},
            "marks": [{"type": "barX", "x": "destinations", "y": "airport", "fill": "#1d4ed8", "sort": "destinations", "filter": [{"field": "destinations", "gte": 150}]}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
