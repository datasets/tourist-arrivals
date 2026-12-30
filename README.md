Just over half of 53 countries now draw more foreign visitors than before Covid; the United States is not one of them. Of the 53, 29 received more international visitors in 2025 (or 2024) than in 2019, and Mexico was level; Saudi Arabia received 67% more, Morocco 53% and Japan 34%. The US had 68 million overnight visitors in 2025, 14% fewer than in 2019 and 4 million fewer than in 2024. This dataset gives international tourist arrivals in 53 countries (and Belgium's three regions) each year from 2008 to 2025, with a table comparing each country's latest year with 2019, from the OECD.

## What stands out

- **The biggest gains**: Saudi Arabia (167% of its 2019 level), Morocco (153%), Egypt (147%), Malta (146%), Colombia (145%, all visitors) and Japan (134%, all visitors).
- **Spain had 97 million overnight visitors in 2025**, 16% more than in 2019; Türkiye had 62 million (+21%).
- **The US, the UK and Canada are still below 2019**: 86%, 88% and 89% of their 2019 numbers in 2025.
- **Israel had 29% of its 2019 visitors** in 2025, the lowest in the table. Ireland's 70% partly reflects a change of method; the OECD also flags breaks since 2019 for Chile, Serbia and the UK.

## Stories from this data

- [Why is everyone going to Japan?](https://datahub.io/blog/japan-tourism-boom): Japan's tourism boom: foreign visitors went from over 8 million in 2012 to about five times as many in 2025. The cheap yen is the obvious reason.

## Data

- `data/recovery.csv`: for each country with a 2024 or 2025 figure (53), the series used, arrivals in 2019 and in the latest year, the latest as a percentage of 2019, and whether the series has a break since 2019.
- `data/arrivals.csv`: one row per country, year, visitor type and survey source, 2008 to 2025 (about 2,400 rows), with OECD flags for breaks in series and estimates.

Countries measure arrivals in two ways, and some publish both: demand-side surveys count visitors at the border or by visitor surveys; supply-side surveys count guests arriving at hotels and other accommodation, so a visitor who stays in two places is counted twice and visitors staying with friends are missed. The recovery table uses overnight visitors from demand-side surveys where available, then supply-side, and all visitors (including same-day) for Japan, Korea, Australia and Colombia, which report no overnight series. The choice can change a country's result: in 2024 Italy was at 89% of 2019 on its demand survey but 114% on its accommodation survey (which then has a break in series in 2025), so compare countries with care and check which survey each country uses; the recovery table also marks series with a break in method. A few source values look like placeholders and are kept as published (Peru's same-day visitors show 0 for 2021). China and other big destinations outside the OECD's coverage are not included.

## Source and licence

OECD, [Inbound tourism](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_TOURISM_INTER%40DF_INBOUND&df[ag]=OECD.CFE.TOU) (OECD Tourism Statistics), arrivals. OECD data are licensed [CC BY 4.0](https://www.oecd.org/en/about/terms-conditions.html). Please credit the OECD.

## Upkeep

Frozen snapshot, retrieved on 19 December 2026 (data to 2025 for most countries). The source extract is in `archive/` with its checksum in `datapackage.json`; `python3 scripts/build.py` rebuilds both CSVs.
