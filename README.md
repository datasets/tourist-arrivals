Foreign visitors have come back to most of the world, but not to the United States. Of 53 countries with recent figures, 30 received more international visitors in 2025 (or 2024) than in 2019, before Covid; Saudi Arabia received 67% more, Morocco 53% and Japan 34%. The US had 68 million overnight visitors in 2025, 14% fewer than in 2019 and 4 million fewer than in 2024. This dataset gives international tourist arrivals in 56 countries each year from 2008 to 2025, with a table comparing each country's latest year with 2019, from the OECD.

## What stands out

- **The biggest gains were outside Europe and North America**: Saudi Arabia (167% of its 2019 level), Morocco (153%), Egypt (147%), Malta (146%), Colombia (145%) and Japan (134%).
- **Spain is the most visited country in the data**, with 97 million overnight visitors in 2025, 16% more than in 2019; Türkiye had 62 million (+21%).
- **The US, the UK and Canada are still below 2019**: 86%, 88% and 89% of their 2019 numbers in 2025.
- **Israel had 29% of its 2019 visitors** in 2025, the lowest in the table.

## Data

- `data/recovery.csv`: for each country with a 2024 or 2025 figure (53), arrivals in 2019 and in the latest year, and the latest as a percentage of 2019.
- `data/arrivals.csv`: one row per country, year, visitor type and survey source, 2008 to 2025 (about 2,400 rows), with OECD flags for breaks in series and estimates.

Countries measure arrivals in two ways, and some publish both: demand-side surveys count visitors at the border or by visitor surveys; supply-side surveys count guests arriving at hotels and other accommodation, so a visitor who stays in two places is counted twice and visitors staying with friends are missed. The recovery table uses overnight visitors from demand-side surveys where available, then supply-side, and all visitors (including same-day) for Japan, Korea, Australia and Colombia, which report no overnight series. Figures from different sources are not comparable between countries, only over time within a country. China and other big destinations outside the OECD's coverage are not included.

## Source and licence

OECD, [Inbound tourism](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_TOURISM_INTER%40DF_INBOUND&df[ag]=OECD.CFE.TOU) (OECD Tourism Statistics), arrivals. OECD data are licensed [CC BY 4.0](https://www.oecd.org/en/about/terms-conditions.html). Please credit the OECD.

## Upkeep

Frozen snapshot, retrieved on 19 December 2026 (data to 2025 for most countries). The source extract is in `archive/` with its checksum in `datapackage.json`; `python3 scripts/build.py` rebuilds both CSVs.
