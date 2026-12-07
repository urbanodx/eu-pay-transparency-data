# EU Pay Transparency Tracker Dataset

A weekly-updated open dataset (CC BY 4.0) measuring pay disclosure in new EU-27 job ads across all 27 member states ahead of and following national transposition of **Directive (EU) 2023/970** (EU Pay Transparency Directive). Built and maintained by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/eu-pay-transparency-tracker).

## Headline Snapshot

- **Reporting period (4-week rolling pool):** `2026-W46 to 2026-W49` (build `2026-W50`, refreshed `2026-12-07T05:00:00Z`)
- **New EU-27 employer-board ads (P1 fixed panel):** **53,323** across **2,667** employers
- **Ads stating pay:** **17.3% (17.0 to 17.6)** (9,228 ads)
- **Ranges (% of ads stating pay):** **70.3%** (median range width: **42.0%** from bottom to top)
- **Member states with national rule in force:** **8 of 27** (legal status checked 4 Dec 2026)
- **Frozen parser:** PTD parser v1 (frozen 4 Dec 2026, SHA `99145271cc4bff86`, reads all 24 official EU languages)
- **Live interactive tracker & country charts:** [https://jobsdato.com/data/eu-pay-transparency-tracker](https://jobsdato.com/data/eu-pay-transparency-tracker)

## Key Findings

- **Wide cross-country spread:** **Lithuania** leads at **69.3% (64.0 to 74.0)** (n = 322), while **Sweden** is lowest at **4.7% (4.0 to 5.6)** (n = 2,668).
- **Immediate jump after Spain's national decree (19 Nov 2026):** Among the same **419** panel employers posting before and after Royal Decree-law 39/2026, pay disclosure jumped **+7.4 points** (from **10.4%** to **17.8%**, 95% interval +5.8 to +9.0), backed by visible employer-level switches in our 19 to 29 Nov spot check (BBVA: 0 of 11 to 15 of 17; Thales: 0 of 9 to 11 of 17; ABB: 1 of 41 to 10 of 18).
- **Pay ranges dominate, and spreads are wide:** Across the EU-27, **70.3%** of ads stating pay give a range rather than a single figure; the median range spans **42.0%** from lower bound to upper bound, and **44.3%** of ranges are at least 50% wide.
- **Stock of currently open ads:** Of **52,242** EU-27 employer-board ads open at build time, **17.0% (16.7 to 17.3)** state pay under frozen parser v1.
- **Employer mix disclosure:** The fixed panel covers **2,667** EU-27 employers (largest NACE Rev. 2 sections: Information and communication **35.8%**, Manufacturing **21.4%**).

## Charts

Interactive versions for every EU-27 country are available at [jobsdato.com/data/eu-pay-transparency-tracker](https://jobsdato.com/data/eu-pay-transparency-tracker).

### EU-27 Weekly Trend

![EU-27 Pay Transparency Weekly Trend](charts/chart-eu-27.png)

### Spain: Weekly Trend Around 19 Nov 2026 Decree

![Spain Pay Transparency Weekly Trend](charts/chart-spain.png)

Interactive Spain view: [https://jobsdato.com/data/eu-pay-transparency-tracker?country=spain](https://jobsdato.com/data/eu-pay-transparency-tracker?country=spain)

## EU-27 Country Breakdown (2026-W46 to 2026-W49)

New job ads from fixed employer panel P1 pooled across the four complete weeks `2026-W46 to 2026-W49`, sorted by share stating pay. Intervals are 95% Wilson confidence intervals. Cells with fewer than 100 ads are suppressed; range shares require at least 30 ads with pay and median widths require at least 20 valid ranges.

| Country | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width | National law status |
|---|---:|---:|---:|---:|---|
| **EU-27 (All)** | **53,323** | **17.3% (17.0 to 17.6)** | **70.3%** | **42.0%** | **8 of 27 in force** |
| [Lithuania](https://jobsdato.com/data/eu-pay-transparency-tracker?country=lithuania) | 322 | 69.3% (64.0 to 74.0) | 74.9% | 33.3% | In force (7 Jun 2026) |
| [Slovakia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=slovakia) | 260 | 63.5% (57.5 to 69.1) | 33.9% | 50.0% | In force (7 Jun 2026) |
| [Slovenia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=slovenia) | 234 | 48.3% (42.0 to 54.7) | 92.9% | 50.0% | No bill found |
| [Latvia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=latvia) | 152 | 47.4% (39.6 to 55.3) | 45.8% | 38.5% | Bill or draft |
| [Italy](https://jobsdato.com/data/eu-pay-transparency-tracker?country=italy) | 3,554 | 45.4% (43.7 to 47.0) | 73.9% | 33.8% | In force (7 Jun 2026) |
| [Austria](https://jobsdato.com/data/eu-pay-transparency-tracker?country=austria) | 1,002 | 45.0% (42.0 to 48.1) | 22.4% | 57.1% | No Directive bill (older national rule) |
| [Greece](https://jobsdato.com/data/eu-pay-transparency-tracker?country=greece) | 535 | 30.3% (26.5 to 34.3) | 74.1% | 50.1% | In force (1 Nov 2026) |
| [Ireland](https://jobsdato.com/data/eu-pay-transparency-tracker?country=ireland) | 3,578 | 24.2% (22.8 to 25.6) | 75.0% | 50.0% | No bill found |
| [Poland](https://jobsdato.com/data/eu-pay-transparency-tracker?country=poland) | 3,938 | 23.2% (21.9 to 24.5) | 88.0% | 50.0% | In force (24 Dec 2025) |
| [Netherlands](https://jobsdato.com/data/eu-pay-transparency-tracker?country=netherlands) | 4,744 | 19.6% (18.5 to 20.8) | 68.5% | 40.1% | Bill (1 Jul 2027 proposed) |
| [Estonia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=estonia) | 226 | 19.5% (14.8 to 25.1) | 81.8% | 29.6% | In force (13 Jul 2026) |
| [Malta](https://jobsdato.com/data/eu-pay-transparency-tracker?country=malta) | 198 | 17.7% (13.0 to 23.6) | 71.4% | 40.0% | In force (5 Jun 2026) |
| [Belgium](https://jobsdato.com/data/eu-pay-transparency-tracker?country=belgium) | 1,431 | 16.3% (14.5 to 18.3) | 66.5% | 50.0% | No bill found |
| [Finland](https://jobsdato.com/data/eu-pay-transparency-tracker?country=finland) | 1,196 | 16.1% (14.2 to 18.3) | 72.5% | 19.1% | Adopted (1 Jan 2027 intended) |
| [Czechia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=czechia) | 1,082 | 14.8% (12.8 to 17.0) | 70.0% | 50.0% | Bill (1 Jan 2027 proposed) |
| [Spain](https://jobsdato.com/data/eu-pay-transparency-tracker?country=spain) | 6,282 | 14.7% (13.9 to 15.6) | 72.0% | 50.0% | In force (19 Nov 2026) |
| [Portugal](https://jobsdato.com/data/eu-pay-transparency-tracker?country=portugal) | 1,781 | 10.9% (9.6 to 12.5) | 81.0% | 42.9% | Bill or draft |
| [Germany](https://jobsdato.com/data/eu-pay-transparency-tracker?country=germany) | 10,378 | 10.8% (10.3 to 11.5) | 64.5% | 49.9% | No bill found |
| [Bulgaria](https://jobsdato.com/data/eu-pay-transparency-tracker?country=bulgaria) | 753 | 10.5% (8.5 to 12.9) | 87.3% | 37.5% | Bill or draft |
| [Croatia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=croatia) | 270 | 10.0% (7.0 to 14.2) | n/a | 38.5% | Bill or draft |
| [Hungary](https://jobsdato.com/data/eu-pay-transparency-tracker?country=hungary) | 1,050 | 10.0% (8.3 to 12.0) | 73.3% | 50.0% | No bill found |
| [France](https://jobsdato.com/data/eu-pay-transparency-tracker?country=france) | 8,944 | 9.6% (9.1 to 10.3) | 77.9% | 33.3% | Bill or draft |
| [Romania](https://jobsdato.com/data/eu-pay-transparency-tracker?country=romania) | 1,369 | 9.3% (7.9 to 10.9) | 74.8% | 45.0% | Bill or draft |
| [Luxembourg](https://jobsdato.com/data/eu-pay-transparency-tracker?country=luxembourg) | 340 | 8.5% (6.0 to 12.0) | n/a | 34.8% | No bill found |
| [Cyprus](https://jobsdato.com/data/eu-pay-transparency-tracker?country=cyprus) | 151 | 7.9% (4.6 to 13.4) | n/a | n/a | Bill or draft |
| [Denmark](https://jobsdato.com/data/eu-pay-transparency-tracker?country=denmark) | 1,162 | 6.1% (4.9 to 7.6) | 84.5% | 31.3% | Bill (1 Mar 2027 proposed) |
| [Sweden](https://jobsdato.com/data/eu-pay-transparency-tracker?country=sweden) | 2,668 | 4.7% (4.0 to 5.6) | 77.8% | 31.9% | Bill or draft |

## Before and After National Law

### Spain: law in force 19 Nov 2026

Comparing new ads from the same **419** panel employers that posted in Spain both before (2 Nov 2026 to 18 Nov 2026) and after (19 Nov 2026 to 6 Dec 2026) Royal Decree-law 39/2026 took effect, the share stating pay rose from **10.4%** to **17.8%** (**+7.4 percentage points**, 95% interval +5.8 to +9.0). The range share among ads stating pay dropped from **80.6%** to **70.0%**, reflecting the decree's text requiring initial pay.

Employer-level spot checks in the initial 10-day post-decree window (2 to 18 Nov vs 19 to 29 Nov 2026) confirmed real compliance changes rather than a parser or mix artefact (**BBVA** moved from 0 of 11 ads stating pay to 15 of 17; **Thales** moved from 0 of 9 to 11 of 17 using "Initial Gross Annual Base Salary"; and **ABB** moved from 1 of 41 to 10 of 18).

| Cohort | Window | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width |
|---|---|---:|---:|---:|---:|
| Before (same employers) | 2 Nov 2026 to 18 Nov 2026 | 3,330 | 10.4% (9.4 to 11.5) | 80.6% | 50.0% |
| After (same employers) | 19 Nov 2026 to 6 Dec 2026 | 3,617 | 17.8% (16.6 to 19.1) | 70.0% | 50.0% |
| Before (all P1 boards) | 2 Nov 2026 to 18 Nov 2026 | 3,748 | 10.6% (9.7 to 11.6) | 79.9% | 50.0% |
| After (all P1 boards) | 19 Nov 2026 to 6 Dec 2026 | 4,236 | 16.8% (15.7 to 18.0) | 70.9% | 50.0% |

### Greece: law in force 1 Nov 2026 (indicative only)

Because closed ads are purged 30 days after closing, Greece's pre-law comparison uses a survivor-matched design keeping only ads listed at least 18 days on boards watched since early October (18 Oct 2026 to 31 Oct 2026 vs 1 Nov 2026 to 14 Nov 2026). Treat this as an indicative signal rather than a full measurement (31 employers posted in both windows).

| Cohort | Window | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width |
|---|---|---:|---:|---:|---:|
| Before (survivor-matched) | 18 Oct 2026 to 31 Oct 2026 | 125 | 20.0% (13.9 to 27.9) | n/a | 45.6% |
| After (survivor-matched) | 1 Nov 2026 to 14 Nov 2026 | 174 | 31.6% (25.2 to 38.9) | 76.4% | 47.1% |
| Before (same employers) | 18 Oct 2026 to 31 Oct 2026 | 86 | 19.8% (12.7 to 29.4) | n/a | n/a |
| After (same employers) | 1 Nov 2026 to 14 Nov 2026 | 109 | 34.9% (26.6 to 44.2) | 71.1% | 49.7% |

## Files in This Repository

| File | Contents | Direct live URL |
|---|---|---|
| [data/eu-pay-transparency.json](data/eu-pay-transparency.json) | Complete structured JSON payload (weekly series, 4-week pools by country/role/language, before/after tables, employer base, national laws, method log) | [https://jobsdato.com/api/public/eu-pay-transparency](https://jobsdato.com/api/public/eu-pay-transparency) |
| [data/eu-pay-transparency-tracker.csv](data/eu-pay-transparency-tracker.csv) | Master CSV combining weekly EU-27 totals, 4-week country, role, language, and before/after tables | [https://jobsdato.com/data/eu-pay-transparency-tracker.csv](https://jobsdato.com/data/eu-pay-transparency-tracker.csv) |
| [data/eu-pay-transparency-tracker-weekly.csv](data/eu-pay-transparency-tracker-weekly.csv) | Weekly time series by country and EU-27 with national law status and switch-on week flags | [https://jobsdato.com/data/eu-pay-transparency-tracker-weekly.csv](https://jobsdato.com/data/eu-pay-transparency-tracker-weekly.csv) |
| [data/eu-pay-transparency-tracker-employers.csv](data/eu-pay-transparency-tracker-employers.csv) | Fixed-panel employer counts, size proxy brackets, and NACE Rev. 2 sector shares by country | [https://jobsdato.com/data/eu-pay-transparency-tracker-employers.csv](https://jobsdato.com/data/eu-pay-transparency-tracker-employers.csv) |
| [data/eu-pay-transparency-tracker-national-laws.csv](data/eu-pay-transparency-tracker-national-laws.csv) | Primary-source legal tracker for all 27 member states (official gazette citations, status, in-force or proposed dates) | [https://jobsdato.com/data/eu-pay-transparency-tracker-national-laws.csv](https://jobsdato.com/data/eu-pay-transparency-tracker-national-laws.csv) |
| [charts/chart-eu-27.png](charts/chart-eu-27.png) | EU-27 weekly 3-panel chart (share stating pay, range share, median range width) | [https://jobsdato.com/data/eu-pay-transparency-tracker/chart-eu-27.png](https://jobsdato.com/data/eu-pay-transparency-tracker/chart-eu-27.png) |
| [charts/chart-spain.png](charts/chart-spain.png) | Spain weekly 3-panel chart with 19 Nov 2026 law marker | [https://jobsdato.com/data/eu-pay-transparency-tracker/chart-spain.png](https://jobsdato.com/data/eu-pay-transparency-tracker/chart-spain.png) |

## Quick Usage

### Download with curl

```bash
curl -sSLO https://raw.githubusercontent.com/urbanodx/eu-pay-transparency-data/pro/data/eu-pay-transparency-tracker.csv
curl -sSLO https://raw.githubusercontent.com/urbanodx/eu-pay-transparency-data/pro/data/eu-pay-transparency-tracker-weekly.csv
curl -sSLO https://raw.githubusercontent.com/urbanodx/eu-pay-transparency-data/pro/data/eu-pay-transparency-tracker-national-laws.csv
curl -sSLO https://raw.githubusercontent.com/urbanodx/eu-pay-transparency-data/pro/data/eu-pay-transparency.json
```

### Load in Python (stdlib only)

```python
import csv, urllib.request

url = "https://raw.githubusercontent.com/urbanodx/eu-pay-transparency-data/pro/data/eu-pay-transparency-tracker-weekly.csv"
lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()
rows = list(csv.DictReader(lines))
spain = [r for r in rows if r["slug"] == "spain"]
for r in spain:
    print(r["week"], r["n"], f"{r['share_pay']}%", r["law_status"])
```

## Methodology Summary

- **Fixed employer panel (P1):** Restricted to employer ATS career sites registered on RoleFinder before **26 Oct 2026** so weekly movements reflect employer behavior rather than new board additions. New ads are ads first seen in that ISO week (posted within 14 days when the board reports a posting date).
- **Frozen multilingual parser:** PTD parser v1 (frozen 4 Dec 2026, code hash `99145271cc4bff86`) reads each ad's own title and body text across all 24 official EU languages. Readings are stored permanently in a non-purged ledger when first seen; the weekly build refuses to run if parser code changes under the same version.
- **Uncertainty & suppression:** Shares carry 95% Wilson intervals; median range widths carry order-statistic 95% intervals. Cells under 100 ads (50 for weekly points) are suppressed; range shares require at least 30 pay ads and range widths require at least 20 valid ranges with upper/lower ratios between 1.01 and 4.0.
- **National laws & employer composition:** Transposition dates and citations come from primary official gazettes, parliaments, and ministries for all 27 member states. Employer size uses open roles on RoleFinder as a labelled proxy, and NACE Rev. 2 sections are classified per employer.
- **Update cadence:** RoleFinder rebuilds the tracker every Monday at 05:00 UTC after the completed ISO week closes; this repository automatically syncs every Monday at 07:00 UTC.

## Citation & License

This dataset and charts are published under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE)** (https://creativecommons.org/licenses/by/4.0/). You are free to share, republish, and adapt the data and charts for journalism, research, and commercial analysis with attribution linking to [https://jobsdato.com/data/eu-pay-transparency-tracker](https://jobsdato.com/data/eu-pay-transparency-tracker).

### Suggested Citation

Plain text:

```text
RoleFinder (jobsdato.com). EU Pay Transparency Tracker: Pay in New EU-27 Job Ads by Week (Method v1, build 2026-W50). Available at: https://jobsdato.com/data/eu-pay-transparency-tracker (CC BY 4.0).
```

BibTeX:

```bibtex
@dataset{rolefinder_eu_pay_transparency_2026,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{EU Pay Transparency Tracker: Pay in New EU-27 Job Ads by Week}},
  year         = {2026},
  version      = {v1 (2026-W50)},
  url          = {https://jobsdato.com/data/eu-pay-transparency-tracker},
  license      = {CC-BY-4.0}
}
```
