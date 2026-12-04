# EU Pay Transparency Tracker Dataset

A weekly-updated open dataset (CC BY 4.0) measuring pay disclosure in new EU-27 job ads across all 27 member states ahead of and following national transposition of **Directive (EU) 2023/970** (EU Pay Transparency Directive). Built and maintained by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/eu-pay-transparency-tracker).

## Headline Snapshot

- **Reporting period (4-week rolling pool):** `2026-W45 to 2026-W48` (build `2026-W49`, refreshed `2026-12-04T12:59:49Z`)
- **New EU-27 employer-board ads (P1 fixed panel):** **55,971** across **2,758** employers
- **Ads stating pay:** **17.1% (16.8 to 17.5)** (9,592 ads)
- **Ranges (% of ads stating pay):** **70.1%** (median range width: **40.0%** from bottom to top)
- **Member states with national rule in force:** **8 of 27** (legal status checked 4 Dec 2026)
- **Frozen parser:** PTD parser v1 (frozen 4 Dec 2026, SHA `99145271cc4bff86`, reads all 24 official EU languages)
- **Live interactive tracker & country charts:** [https://jobsdato.com/data/eu-pay-transparency-tracker](https://jobsdato.com/data/eu-pay-transparency-tracker)

## Key Findings

- **Wide cross-country spread:** **Lithuania** leads at **70.6% (65.3 to 75.4)** (n = 310), while **Sweden** is lowest at **5.1% (4.3 to 6.1)** (n = 2,490).
- **Immediate jump after Spain's national decree (19 Nov 2026):** Among the same **369** panel employers posting before and after Royal Decree-law 39/2026, pay disclosure jumped **+7.0 points** (from **10.2%** to **17.2%**, 95% interval +5.1 to +8.9), backed by visible employer-level switches (BBVA: 0 of 11 to 15 of 17; Thales: 0 of 9 to 11 of 17; ABB: 1 of 41 to 10 of 18).
- **Pay ranges dominate, and spreads are wide:** Across the EU-27, **70.1%** of ads stating pay give a range rather than a single figure; the median range spans **40.0%** from lower bound to upper bound, and **43.2%** of ranges are at least 50% wide.
- **Stock of currently open ads:** Of **48,776** EU-27 employer-board ads open at build time, **15.9% (15.6 to 16.2)** state pay under frozen parser v1.
- **Employer mix disclosure:** The fixed panel covers **2,758** EU-27 employers (largest NACE Rev. 2 sections: Information and communication **35.8%**, Manufacturing **20.8%**).

## Charts

Interactive versions for every EU-27 country are available at [jobsdato.com/data/eu-pay-transparency-tracker](https://jobsdato.com/data/eu-pay-transparency-tracker).

### EU-27 Weekly Trend

![EU-27 Pay Transparency Weekly Trend](charts/chart-eu-27.png)

### Spain: Weekly Trend Around 19 Nov 2026 Decree

![Spain Pay Transparency Weekly Trend](charts/chart-spain.png)

Interactive Spain view: [https://jobsdato.com/data/eu-pay-transparency-tracker?country=spain](https://jobsdato.com/data/eu-pay-transparency-tracker?country=spain)

## EU-27 Country Breakdown (2026-W45 to 2026-W48)

New job ads from fixed employer panel P1 pooled across the four complete weeks `2026-W45 to 2026-W48`, sorted by share stating pay. Intervals are 95% Wilson confidence intervals. Cells with fewer than 100 ads are suppressed; range shares require at least 30 ads with pay and median widths require at least 20 valid ranges.

| Country | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width | National law status |
|---|---:|---:|---:|---:|---|
| **EU-27 (All)** | **55,971** | **17.1% (16.8 to 17.5)** | **70.1%** | **40.0%** | **8 of 27 in force** |
| [Lithuania](https://jobsdato.com/data/eu-pay-transparency-tracker?country=lithuania) | 310 | 70.6% (65.3 to 75.4) | 77.2% | 36.4% | In force (7 Jun 2026) |
| [Slovakia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=slovakia) | 323 | 66.3% (60.9 to 71.2) | 35.5% | 49.9% | In force (7 Jun 2026) |
| [Slovenia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=slovenia) | 243 | 52.7% (46.4 to 58.9) | 92.2% | 50.0% | No bill found |
| [Latvia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=latvia) | 161 | 50.3% (42.7 to 57.9) | 40.7% | 38.5% | Bill or draft |
| [Austria](https://jobsdato.com/data/eu-pay-transparency-tracker?country=austria) | 1,031 | 44.6% (41.6 to 47.7) | 21.3% | 57.2% | No Directive bill (older national rule) |
| [Italy](https://jobsdato.com/data/eu-pay-transparency-tracker?country=italy) | 3,664 | 44.5% (42.9 to 46.1) | 73.2% | 34.6% | In force (7 Jun 2026) |
| [Greece](https://jobsdato.com/data/eu-pay-transparency-tracker?country=greece) | 508 | 31.3% (27.4 to 35.5) | 69.2% | 50.0% | In force (1 Nov 2026) |
| [Ireland](https://jobsdato.com/data/eu-pay-transparency-tracker?country=ireland) | 3,970 | 24.3% (23.0 to 25.6) | 75.3% | 50.0% | No bill found |
| [Malta](https://jobsdato.com/data/eu-pay-transparency-tracker?country=malta) | 225 | 22.2% (17.3 to 28.1) | 82.0% | 44.4% | In force (5 Jun 2026) |
| [Poland](https://jobsdato.com/data/eu-pay-transparency-tracker?country=poland) | 4,170 | 22.2% (21.0 to 23.5) | 88.4% | 50.0% | In force (24 Dec 2025) |
| [Estonia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=estonia) | 218 | 21.1% (16.2 to 27.0) | 84.8% | 25.0% | In force (13 Jul 2026) |
| [Finland](https://jobsdato.com/data/eu-pay-transparency-tracker?country=finland) | 1,028 | 20.2% (17.9 to 22.8) | 70.7% | 22.2% | Adopted (1 Jan 2027 intended) |
| [Netherlands](https://jobsdato.com/data/eu-pay-transparency-tracker?country=netherlands) | 5,158 | 19.7% (18.7 to 20.8) | 68.5% | 39.0% | Bill (1 Jul 2027 proposed) |
| [Belgium](https://jobsdato.com/data/eu-pay-transparency-tracker?country=belgium) | 1,461 | 16.0% (14.2 to 18.0) | 64.5% | 47.2% | No bill found |
| [Czechia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=czechia) | 1,249 | 13.0% (11.2 to 14.9) | 72.8% | 50.0% | Bill (1 Jan 2027 proposed) |
| [Spain](https://jobsdato.com/data/eu-pay-transparency-tracker?country=spain) | 6,493 | 12.9% (12.1 to 13.7) | 74.0% | 50.0% | In force (19 Nov 2026) |
| [Germany](https://jobsdato.com/data/eu-pay-transparency-tracker?country=germany) | 11,025 | 11.0% (10.5 to 11.6) | 64.2% | 43.0% | No bill found |
| [Bulgaria](https://jobsdato.com/data/eu-pay-transparency-tracker?country=bulgaria) | 814 | 10.8% (8.9 to 13.1) | 88.6% | 37.5% | Bill or draft |
| [Portugal](https://jobsdato.com/data/eu-pay-transparency-tracker?country=portugal) | 1,839 | 10.7% (9.4 to 12.2) | 83.8% | 37.4% | Bill or draft |
| [Croatia](https://jobsdato.com/data/eu-pay-transparency-tracker?country=croatia) | 278 | 10.1% (7.1 to 14.2) | n/a | 38.5% | Bill or draft |
| [France](https://jobsdato.com/data/eu-pay-transparency-tracker?country=france) | 9,420 | 9.7% (9.1 to 10.3) | 74.9% | 29.2% | Bill or draft |
| [Luxembourg](https://jobsdato.com/data/eu-pay-transparency-tracker?country=luxembourg) | 321 | 9.7% (6.9 to 13.4) | 74.2% | 37.9% | No bill found |
| [Cyprus](https://jobsdato.com/data/eu-pay-transparency-tracker?country=cyprus) | 182 | 9.3% (5.9 to 14.4) | n/a | n/a | Bill or draft |
| [Hungary](https://jobsdato.com/data/eu-pay-transparency-tracker?country=hungary) | 1,129 | 9.1% (7.6 to 10.9) | 81.6% | 50.0% | No bill found |
| [Romania](https://jobsdato.com/data/eu-pay-transparency-tracker?country=romania) | 1,500 | 8.7% (7.3 to 10.2) | 75.4% | 42.9% | Bill or draft |
| [Denmark](https://jobsdato.com/data/eu-pay-transparency-tracker?country=denmark) | 1,225 | 5.6% (4.5 to 7.1) | 88.4% | 35.3% | Bill (1 Mar 2027 proposed) |
| [Sweden](https://jobsdato.com/data/eu-pay-transparency-tracker?country=sweden) | 2,490 | 5.1% (4.3 to 6.1) | 82.0% | 32.6% | Bill or draft |

## Before and After National Law

### Spain: law in force 19 Nov 2026

Comparing new ads from the same **369** panel employers that posted in Spain both before (2 Nov 2026 to 18 Nov 2026) and after (19 Nov 2026 to 29 Nov 2026) Royal Decree-law 39/2026 took effect, the share stating pay rose from **10.2%** to **17.2%** (**+7.0 percentage points**, 95% interval +5.1 to +8.9). The range share among ads stating pay dropped from **83.7%** to **67.6%**, reflecting the decree's text requiring initial pay.

Employer-level spot checks confirmed real compliance changes rather than a parser or mix artefact (for example, across the pre- and post-decree windows: **BBVA** moved from 0 of 11 ads stating pay to 15 of 17; **Thales** moved from 0 of 9 to 11 of 17 using "Initial Gross Annual Base Salary"; and **ABB** moved from 1 of 41 to 10 of 18).

| Cohort | Window | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width |
|---|---|---:|---:|---:|---:|
| Before (same employers) | 2 Nov 2026 to 18 Nov 2026 | 3,190 | 10.2% (9.2 to 11.3) | 83.7% | 50.0% |
| After (same employers) | 19 Nov 2026 to 29 Nov 2026 | 2,296 | 17.2% (15.7 to 18.8) | 67.6% | 50.1% |
| Before (all P1 boards) | 2 Nov 2026 to 18 Nov 2026 | 3,748 | 10.6% (9.7 to 11.6) | 79.9% | 50.0% |
| After (all P1 boards) | 19 Nov 2026 to 29 Nov 2026 | 2,745 | 16.0% (14.7 to 17.4) | 68.6% | 50.1% |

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
RoleFinder (jobsdato.com). EU Pay Transparency Tracker: Pay in New EU-27 Job Ads by Week (Method v1, build 2026-W49). Available at: https://jobsdato.com/data/eu-pay-transparency-tracker (CC BY 4.0).
```

BibTeX:

```bibtex
@dataset{rolefinder_eu_pay_transparency_2026,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{EU Pay Transparency Tracker: Pay in New EU-27 Job Ads by Week}},
  year         = {2026},
  version      = {v1 (2026-W49)},
  url          = {https://jobsdato.com/data/eu-pay-transparency-tracker},
  license      = {CC-BY-4.0}
}
```
