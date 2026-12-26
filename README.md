In June 2014 Frankfurt, Paris Charles de Gaulle and Amsterdam had direct flights to more airports than anywhere else, about 235 each; Atlanta had the most airline routes, 915, but to fewer places. This is the OpenFlights route database, widely used for teaching network analysis: 67,663 routes between about 3,300 airports, flown by about 550 airlines (OpenFlights' counts), frozen at June 2014, with the OpenFlights airline and airport tables needed to read it.

## What stands out

- **Europe's hubs reached the most places.** Frankfurt (239 airports), Paris CDG (237), Amsterdam (232) and Istanbul Atatürk (227) led; Atlanta (217) was fifth.
- **Atlanta had the most routes.** Counting each airline on each airport pair, Atlanta had 915 departing routes, Chicago O'Hare 558 and Beijing 535.
- **Ryanair flew the most routes,** 2,484, ahead of American (2,354) and United (2,180).

## Data

- `data/routes.csv`: one row per airline per airport pair, with airline and airport codes and OpenFlights ids, codeshare flag, stops and aircraft types.
- `data/airlines.csv`: the OpenFlights airline table (6,162 airlines, many historical or tiny), last updated by OpenFlights in February 2017.
- `data/airports.csv`: the OpenFlights airport table (7,698 airports), last updated by OpenFlights in May 2019.
- `data/airports-by-routes.csv`: airports ranked by the number of airports they had a direct route to, with departing routes.

For a maintained airport table see [core/airport-codes](https://datahub.io/core/airport-codes) (OurAirports).

## Caveats

- **Routes are historical.** OpenFlights' third-party route source stopped updating in June 2014; routes that started or ended since are not reflected.
- **The airports table is from 2019, the routes from 2014.** Neither is current. Some airport codes changed in between: Istanbul Atatürk was IST in 2014 and is ISL in the airport table; routes keep the 2014 codes. Some airports in the routes are missing from the airport table (530 route ends), and 423 routes have no airport id for one end in the source itself.
- **Some airline rows are untidy in the source.** About 50 have the callsign in the `country` column, and some countries are spelled more than one way. A few airlines have punctuation where their codes should be, as in the source: Jayrow (id 13394), for one, has an apostrophe and backslashes (`'` and `'\\`). They are kept as published.
- **Two airports have the wrong place in the source.** Sun Island in the Maldives has São Paulo's time zone, and a hospital heliport in Newnan, Georgia, is listed under Mali. We left both as they are.
- **A route is an airline on an airport pair,** including codeshares (14,597 rows), so routes count airline offers, not distinct flights or frequencies.

## Source and licence

OpenFlights / Airline Route Mapper, [airport, airline and route databases](https://openflights.org/data.php), files from [jpatokal/openflights](https://github.com/jpatokal/openflights/tree/master/data), retrieved 19 December 2026 and archived in `archive/`.

Open Database License 1.0 (individual contents under the Database Contents License), as stated by OpenFlights: credit OpenFlights, and share derived databases under the same licence.

Changes made here: header rows added, `\N` turned into blanks, spaces trimmed from values, escape marks before apostrophes removed, codeshare and active flags turned into true/false, and routes counted per airport.

## Upkeep

Frozen snapshot: the routes stopped updating in June 2014. `scripts/fetch.py` and `scripts/build.py` rebuild `data/` from the OpenFlights files.
