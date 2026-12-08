# StopAlong facilities database
UK motorway service areas and rapid-charging hubs, with the facilities StopAlong cares about (toilets, coffee, food, shops).
`facilities.json` is the data. `validate.py` checks it. See `UPDATING.md`.

Data licence: contains information derived from OpenStreetMap (c) OpenStreetMap contributors, ODbL 1.0; operator websites (facts); Open Charge Map; DfT Circular 02/2013.

## facilities-v3.json (UK rapid-charging sites with nearby places)

`facilities-v3.json` is a snapshot of the StopAlong UK rapid-charging sites database (schema version 3, slim format), published for newer StopAlong builds: 5,848 sites, each with nearby toilets, cafes and restaurants within 402 m, walking distance and time, and an easy-access flag (a walk of 3 minutes or less). Snapshot of 8 Dec 2026; built from the draft database by `make_slim.py`. It is not updated automatically, coverage is incomplete, and some entries may be stale.

`facilities.json` (schema 1, 160 records) is unchanged and stays for older app builds.

## Attribution and licences

The wording below follows the attribution block in the `attribution` block in `facilities-v3.json`.

- **Open Charge Map** — charging site, connector, power and operator data from [Open Charge Map](https://openchargemap.org), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and per-provider licences. Some records come from the UK National Charge Point Registry (OGL v3.0).
- **OpenStreetMap** — facility locations and the walking network © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database Licence (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/). This file is a derived database and is itself made available under the ODbL.
- **Fastned** — charging site data from Fastned UK Open Data, used under Fastned's Fair Use Policy. Fastned must be credited as the source wherever this data is shown to others. No Fastned logo is used.
- **Operator open data (Public Charge Point Regulations 2023)** — operator charging data published under the Public Charge Point Regulations 2023, used in line with the Open Government Licence v3.0.
- **Be.EV** — Be.EV charging site data from Be.EV open data (Fuuse-hosted) published under the Public Charge Point Regulations 2023; licence basis: PCPR 2023 open data, for commercial use.
- **Sainsbury's Smart Charge** — Sainsbury's Smart Charge charging site data from Smart Charge open data published under the Public Charge Point Regulations 2023; licence basis: PCPR 2023 open data, for commercial use.
- **Eco-Movement (Ionity, evyve, ESB)** — Ionity, evyve and ESB (ESB ecars, ESB Energy) charging site data from the Eco-Movement PCPR API (OCPI 2.2.1), which supplies operator open data published under the Public Charge Point Regulations 2023. Licence and attribution wording to be confirmed for commercial use.
- **Zest** — Zest charging site data from the Zest OCPI open data snapshot (8 Dec 2026), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): credit Zest as the source. Zest asks for a fresh request each month.
- **Osprey** — Osprey Charging site data from the Osprey Charging Network open data API published under the Public Charge Point Regulations 2023. Osprey tariffs are maximum prices and are not linked to connectors; better prices are available in the Osprey app and via third-party MSPs. Licence wording to be confirmed for commercial use.
- **Tesla (supercharge.info)** — Tesla Supercharger locations, stall counts and power from supercharge.info (community-maintained; no formal data licence published).
- **Core sites** — coordinates, opening hours, facilities and brands for Moto, Roadchef and Welcome Break sites are from each operator's own public site pages (facts only). Fastned station names, addresses, coordinates, opening hours, connector types, maximum power and charging-spot counts for the core sites are from Fastned public station pages (facts only). Nearest-postcode lookups use postcodes.io (OS data © Crown copyright and database right, Royal Mail data © Royal Mail copyright and database right, ONS data, OGL v3.0). Motorway service area rule: DfT Circular 02/2013.

Please keep this attribution if you reuse the data.
