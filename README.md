People entering the US from Canada fell by a fifth in 2025, to 37 million; from Mexico, about 180 million crossed. How many people, vehicles and trucks enter the US across its land borders with Canada and Mexico each month since 1996, nationally and by port. From the Bureau of Transportation Statistics, updated monthly.

## What stands out

- **Crossings from Canada fell sharply in 2025.** 46.4 million people entered the US across the Canadian border in 2024 and 36.6 million in 2025, a fall of 21%. In 1996 it was 105.7 million.
- **The Mexican border is far busier.** About 180 million people crossed from Mexico in 2025, close to the 183 million of 2024. San Ysidro, between Tijuana and San Diego, alone saw more than 32 million.
- **Trade moved south.** 7.6 million trucks entered from Mexico in 2025, more than from Canada (5.3 million); in 1996 it was 3.3 million.

## Data

### data/border-crossings-monthly.csv

One row per month, border and measure, January 1996 to the latest month: inbound crossings of people (personal vehicle, bus and train passengers, pedestrians), and vehicles (personal vehicles, buses, trucks, trains), with the number of ports reporting.

### data/border-crossings-ports-yearly.csv

The same by port of entry (118 ports) and calendar year, with the number of months reported.

## Caveats

- **Inbound only, and not people's nationality.** Counts are entries into the US recorded by Customs and Border Protection, of anyone (US citizens included); exits are not counted, and the same person crossing daily is counted each time.
- **Land ports only**: airports and seaports are not included.
- **Summing measures**: add the four passenger and pedestrian measures for people; do not add people and vehicles.
- **The latest year is partial.**
- **Pedestrians from Mexico look double-counted in November 2025.** BTS gives 6.9 million, against 3.5 million the month before and 3.7 million the month after, and most ports show about twice their usual number. The files keep the published figure, which puts the 2025 total from Mexico at 182.8 million; with a normal November it would be about 179 million, slightly below 2024.
- **Bus counts are missing for most ports in October 2025.** Only 8 ports on the Canadian border and 5 on the Mexican border have a bus count that month, against about 40 and 15 the month before, so bus figures for 2025 are too low. Buses carry about 2% of the people counted from Canada and 1% from Mexico, so the totals barely change.

## Source and licence

Source: Bureau of Transportation Statistics, Border Crossing Entry Data (https://data.bts.gov/Research-and-Statistics/Border-Crossing-Entry-Data/keg4-3bc2), aggregated through its Socrata API, downloaded 19 December 2026.

Licence: public domain, a work of the US federal government. Please credit the Bureau of Transportation Statistics.

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the aggregates on the 25th of each month, rebuilds the CSVs and commits them after the data gate passes.
