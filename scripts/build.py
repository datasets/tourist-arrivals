"""Build international tourist arrivals by country from the OECD inbound tourism dataset.

archive/oecd-inbound-arrivals.csv  Arrivals rows of OECD DF_INBOUND (OECD.CFE.TOU:DSD_TOURISM_INTER@DF_INBOUND 1.1),
    https://sdmx.oecd.org/public/rest/data/OECD.CFE.TOU,DSD_TOURISM_INTER@DF_INBOUND,1.1/all?format=csvfilewithlabels
    (columns trimmed, MEASURE = ARRIVALS only)
-> data/arrivals.csv  one row per country, year, visitor type and survey source
-> data/recovery.csv  one row per country with a 2024 or 2025 figure: arrivals in 2019 and in the latest year, and the latest as % of 2019

Run: python3 scripts/build.py
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VISITOR = {"OVERNIGHT": "overnight", "SAME_DAY": "same-day", "_T": "all"}
SOURCE = {"TDS": "demand", "TSS": "supply"}
STATUS = {"A": "", "B": "break in series", "E": "estimated", "P": "provisional"}
REGIONS = {"BE1", "BE2", "BE3"}


def main():
    with open(ROOT / "archive" / "oecd-inbound-arrivals.csv", newline="", encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    rows, series, breaks = [], defaultdict(dict), defaultdict(set)
    for r in raw:
        if not r["OBS_VALUE"]:
            continue
        assert r["UNIT_MEASURE"] == "PS" and r["UNIT_MULT"] == "0", r
        v = float(r["OBS_VALUE"])
        flags = ", ".join(sorted({STATUS[s] for s in (r["OBS_STATUS"], r["OBS_STATUS2"]) if STATUS.get(s)}))
        rec = [r["Reference area"], r["REF_AREA"], int(r["TIME_PERIOD"]), VISITOR[r["VISITOR_TYPE"]], SOURCE[r["SOURCE"]], int(round(v)), flags]
        rows.append(rec)
        series[(r["REF_AREA"], r["Reference area"], rec[3], rec[4])][rec[2]] = v
        if "break in series" in flags:
            breaks[(r["REF_AREA"], rec[3], rec[4])].add(rec[2])
    rows.sort(key=lambda x: (x[0], x[2], x[3], x[4]))
    keys = {(x[1], x[2], x[3], x[4]) for x in rows}
    assert len(keys) == len(rows), "duplicate keys"
    with open(ROOT / "data" / "arrivals.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "code", "year", "visitor_type", "source", "arrivals", "flags"])
        w.writerows(rows)
    # Recovery: overnight visitors if available, else all visitors; demand-side survey if available, else supply-side.
    rec = []
    countries = sorted({(c, n) for c, n, _, _ in series if c not in REGIONS}, key=lambda x: x[1])
    for code, name in countries:
        for vt in ("overnight", "all"):
            for src in ("demand", "supply"):
                s = series.get((code, name, vt, src), {})
                later = [y for y in s if y >= 2024]  # recent figure only, so the comparison is like for like
                if 2019 in s and later:
                    y = max(later)
                    brk = any(2019 < b <= y for b in breaks[(code, vt, src)])
                    rec.append([name, code, vt, src, int(s[2019]), y, int(s[y]), f"{100 * s[y] / s[2019]:.1f}", brk])
                    break
            else:
                continue
            break
    with open(ROOT / "data" / "recovery.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "code", "visitor_type", "source", "arrivals_2019", "latest_year", "arrivals_latest", "latest_pct_of_2019", "break_since_2019"])
        w.writerows(sorted(rec, key=lambda x: -float(x[7])))
    print(f"{len(rows)} rows, {len(rec)} countries in recovery.csv")


if __name__ == "__main__":
    main()
