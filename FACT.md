# Fact check: openflights-routes

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks from `archive/routes.dat` (67,663 lines; 568 airline codes; 3,425 airports by id or code) and `archive/airports.dat`: distinct destinations from FRA 239, CDG 237, AMS 232, Atatürk (id 1701, IST in routes) 227, ATL 217; departing routes ATL 915, ORD 558, PEK 535; by airline Ryanair (FR) 2,484, American 2,354, United 2,180; codeshares 14,597; routes with no airport id for one end 423; route ends whose id is not in airports.dat 530. openflights.org/data.php: 67,663 routes, 3,321 airports, 548 airlines as of June 2014; ODbL.

Claims not in the data: the licence (ODbL as stated by OpenFlights).
