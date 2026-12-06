# Updating the StopAlong facilities database

The app downloads `facilities.json` from GitHub Pages. Edit it, validate it, push it. No app update is needed.

Public file: https://jrdenton.github.io/stopalong-facilities/facilities.json

## How James asks for a change
Tell Grok Bot, in plain words, for example:
- "Moto Wetherby has closed its Costa."
- "Chapel House now has a coffee van."
- "Add a new site at <place>."

## What Grok Bot does
1. Edit the record in `facilities.json`. One record per service. Keep the `id` the same. Never reuse an id.
2. Set `lastChecked` to today's date and put the reason in `sourceNotes` (who said so, and when).
3. Run `python3 validate.py --bump`. It checks every record and adds 1 to `version` and updates `updatedAt`.
4. Commit and push to the `main` branch. GitHub Pages republishes in about a minute.
5. Check the public URL returns the new `version`.

## Field rules (validate.py enforces these)
- `facilities.toilets|coffee|food|shops`: `true`, `false` or `null`. `null` means unknown.
- `facilityStates`: `confirmed`, `likely` or `unknown`. Unknown goes with null. False is only ever `likely`.
- `type: motorway-services` must have toilets, coffee and food `true` / `confirmed` (DfT Circular 02/2013).
- `operator`: moto, roadchef, welcome-break, extra, applegreen, gridserve, westmorland, ionity, tesla or other.
- `brands`: list of `{name, type}` where type is coffee, food, shop, fuel or other.
- `chargers`: networks on site (Open Charge Map id, operator, max kW, plugs).
- Keep the OpenStreetMap ODbL attribution in the file.

## Where things live
- Repo: https://github.com/jrdenton/stopalong-facilities (public, branch `main`)
- Pages URL (the app reads this): https://jrdenton.github.io/stopalong-facilities/facilities.json
- Raw URL: https://raw.githubusercontent.com/jrdenton/stopalong-facilities/main/facilities.json
- The app also carries a bundled copy of the file as a first-run fallback, so a big change should also be copied into the app's `StopAlong/Resources/FacilitiesSeed.json` at the next app build.
