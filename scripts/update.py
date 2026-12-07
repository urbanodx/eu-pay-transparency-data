#!/usr/bin/env python3
"""Fetch the live EU Pay Transparency Tracker data, CSVs, and charts from jobsdato.com
and regenerate data/, charts/, and README.md.

Zero third-party dependencies (Python 3.11+ standard library only).
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CHARTS_DIR = ROOT / "charts"
README_PATH = ROOT / "README.md"

BASE_URL = "https://jobsdato.com"
TRACKER_URL = f"{BASE_URL}/data/eu-pay-transparency-tracker"
API_URL = f"{BASE_URL}/api/public/eu-pay-transparency"
REPO_URL = "https://github.com/urbanodx/eu-pay-transparency-data"
RAW_BASE = "https://raw.githubusercontent.com/urbanodx/eu-pay-transparency-data/pro"
CC_BY_URL = "https://creativecommons.org/licenses/by/4.0/"
USER_AGENT = f"urbanodx-eu-pay-transparency-dataset/1.0 (+{REPO_URL})"

REQUEST_TIMEOUT = 30
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

CSV_SOURCES: list[tuple[str, str]] = [
    ("eu-pay-transparency-tracker.csv", f"{BASE_URL}/data/eu-pay-transparency-tracker.csv"),
    ("eu-pay-transparency-tracker-weekly.csv", f"{BASE_URL}/data/eu-pay-transparency-tracker-weekly.csv"),
    ("eu-pay-transparency-tracker-employers.csv", f"{BASE_URL}/data/eu-pay-transparency-tracker-employers.csv"),
    ("eu-pay-transparency-tracker-national-laws.csv", f"{BASE_URL}/data/eu-pay-transparency-tracker-national-laws.csv"),
]

CHART_SOURCES: list[tuple[str, str]] = [
    ("chart-eu-27.png", f"{TRACKER_URL}/chart-eu-27.png"),
    ("chart-spain.png", f"{TRACKER_URL}/chart-spain.png"),
]


def clean_text(value: str) -> str:
    text = (value or "").replace("\u2014", " - ").replace("\u2013", "-")
    return re.sub(r"\s+", " ", text).strip()


def md_escape(value: str) -> str:
    return clean_text(value).replace("|", "\\|")


def http_get(url: str, accept: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": accept,
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Unexpected HTTP {resp.status} for {url}")
            return resp.read()
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} fetching {url}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error fetching {url}: {exc.reason}") from exc


def fmt_date(iso_str: str | None) -> str:
    if not iso_str:
        return ""
    try:
        d = dt.date.fromisoformat(iso_str[:10])
        return f"{d.day} {d.strftime('%b %Y')}"
    except ValueError:
        return clean_text(iso_str)


def fmt_pct(value: float | int | None) -> str:
    if value is None:
        return "n/a"
    return f"{float(value):.1f}%"


def fmt_share_ci(row: dict[str, Any]) -> str:
    if row.get("suppressed") or row.get("share_pay") is None:
        return "n/a"
    lo = row.get("ci_lo")
    hi = row.get("ci_hi")
    if lo is not None and hi is not None:
        return f"{float(row['share_pay']):.1f}% ({float(lo):.1f} to {float(hi):.1f})"
    return f"{float(row['share_pay']):.1f}%"


def fmt_range_pct(row: dict[str, Any]) -> str:
    val = row.get("share_range_of_pay")
    if row.get("suppressed") or val is None:
        return "n/a"
    return f"{float(val):.1f}%"


def fmt_spread(row: dict[str, Any]) -> str:
    val = row.get("median_spread_pct")
    if row.get("suppressed") or val is None:
        return "n/a"
    return f"{float(val):.1f}%"


def fmt_law_status(law: dict[str, Any] | None) -> str:
    if not isinstance(law, dict):
        return "No bill found"
    status = str(law.get("status") or "none_found")
    date_label = fmt_date(law.get("date"))
    if status == "in_force":
        return f"In force ({date_label})" if date_label else "In force"
    if status == "adopted":
        return f"Adopted ({date_label} intended)" if date_label else "Adopted"
    if status == "bill":
        return f"Bill ({date_label} proposed)" if date_label else "Bill or draft"
    older = clean_text(str(law.get("older_rule") or ""))
    if older:
        return "No Directive bill (older national rule)"
    return "No bill found"


def render_before_after_section(before_after: list[dict[str, Any]]) -> list[str]:
    lines: list[str] = []
    if not before_after:
        return lines

    lines.append("## Before and After National Law")
    lines.append("")

    for item in before_after:
        slug = str(item.get("slug") or "")
        name = clean_text(str(item.get("name") or slug))
        law_day = fmt_date(item.get("law_day"))
        verdict = clean_text(str(item.get("verdict") or ""))
        bw = item.get("before_window") or []
        aw = item.get("after_window") or []
        before_label = f"{fmt_date(bw[0])} to {fmt_date(bw[1])}" if len(bw) == 2 else ""
        after_label = f"{fmt_date(aw[0])} to {fmt_date(aw[1])}" if len(aw) == 2 else ""
        before = item.get("before") or {}
        after = item.get("after") or {}

        suffix = " (indicative only)" if verdict == "indicative" else ""
        lines.append(f"### {name}: law in force {law_day}{suffix}")
        lines.append("")

        if slug == "spain":
            same_n = int(item.get("same_employers") or 0)
            diff = item.get("diff") or {}
            pp = diff.get("pp")
            lo = diff.get("lo")
            hi = diff.get("hi")
            lines.append(
                f"Comparing new ads from the same **{same_n:,}** panel employers that posted in Spain both "
                f"before ({before_label}) and after ({after_label}) Royal Decree-law 39/2026 took effect, "
                f"the share stating pay rose from **{fmt_pct(before.get('share_pay'))}** to "
                f"**{fmt_pct(after.get('share_pay'))}** (**+{float(pp):.1f} percentage points**, "
                f"95% interval +{float(lo):.1f} to +{float(hi):.1f}). "
                f"The range share among ads stating pay dropped from **{fmt_pct(before.get('share_range_of_pay'))}** "
                f"to **{fmt_pct(after.get('share_range_of_pay'))}**, reflecting the decree's text requiring initial pay."
            )
            lines.append("")
            lines.append(
                "Employer-level spot checks in the initial 10-day post-decree window (2 to 18 Nov vs 19 to 29 Nov 2026) "
                "confirmed real compliance changes rather than a parser or mix artefact "
                "(**BBVA** moved from 0 of 11 ads stating pay to 15 of 17; **Thales** moved from 0 of 9 to 11 of 17 "
                "using \"Initial Gross Annual Base Salary\"; and **ABB** moved from 1 of 41 to 10 of 18)."
            )
            lines.append("")
            lines.append("| Cohort | Window | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width |")
            lines.append("|---|---|---:|---:|---:|---:|")
            rows = [
                ("Before (same employers)", before_label, before),
                ("After (same employers)", after_label, after),
            ]
            if item.get("panel_before") and item.get("panel_after"):
                rows.extend(
                    [
                        ("Before (all P1 boards)", before_label, item["panel_before"]),
                        ("After (all P1 boards)", after_label, item["panel_after"]),
                    ]
                )
            for label, win, row in rows:
                lines.append(
                    f"| {label} | {win} | {int(row.get('n') or 0):,} | "
                    f"{fmt_share_ci(row)} | {fmt_range_pct(row)} | {fmt_spread(row)} |"
                )
            lines.append("")
        elif slug == "greece":
            min_days = int(item.get("min_listed_days") or 18)
            same_n = int(item.get("same_employers") or 0)
            lines.append(
                f"Because closed ads are purged 30 days after closing, Greece's pre-law comparison uses a "
                f"survivor-matched design keeping only ads listed at least {min_days} days on boards watched "
                f"since early October ({before_label} vs {after_label}). Treat this as an indicative signal "
                f"rather than a full measurement ({same_n:,} employers posted in both windows)."
            )
            lines.append("")
            lines.append("| Cohort | Window | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width |")
            lines.append("|---|---|---:|---:|---:|---:|")
            rows = [
                ("Before (survivor-matched)", before_label, before),
                ("After (survivor-matched)", after_label, after),
            ]
            if item.get("same_before") and item.get("same_after"):
                rows.extend(
                    [
                        ("Before (same employers)", before_label, item["same_before"]),
                        ("After (same employers)", after_label, item["same_after"]),
                    ]
                )
            for label, win, row in rows:
                lines.append(
                    f"| {label} | {win} | {int(row.get('n') or 0):,} | "
                    f"{fmt_share_ci(row)} | {fmt_range_pct(row)} | {fmt_spread(row)} |"
                )
            lines.append("")

    return lines


def render_readme(data: dict[str, Any]) -> str:
    week = clean_text(str(data.get("week") or ""))
    generated_at = clean_text(str(data.get("generated_at") or ""))
    last_complete_week = clean_text(str(data.get("last_complete_week") or ""))
    laws_checked = fmt_date(data.get("laws_checked"))

    parser = data.get("parser") or {}
    parser_ver = parser.get("version", 1)
    parser_frozen = fmt_date(parser.get("frozen"))
    parser_sha = clean_text(str(parser.get("sha") or ""))

    panel = data.get("panel") or {}
    panel_id = clean_text(str(panel.get("id") or "P1"))
    panel_before = fmt_date(panel.get("registered_before"))
    panel_boards = int(panel.get("boards_with_eu_ads") or 0)

    pool = data.get("pool") or {}
    pool_weeks = pool.get("weeks") or []
    period_label = f"{pool_weeks[0]} to {pool_weeks[-1]}" if len(pool_weeks) >= 2 else last_complete_week
    eu = pool.get("eu") or {}
    countries: list[dict[str, Any]] = list(pool.get("countries") or [])
    stock = data.get("stock") or {}
    laws: dict[str, Any] = data.get("laws") or {}

    in_force_count = sum(1 for v in laws.values() if isinstance(v, dict) and v.get("status") == "in_force")
    total_countries = len(laws) or 27

    eu_n = int(eu.get("n") or 0)
    eu_with_pay = int(eu.get("with_pay") or 0)

    valid_countries = [
        c for c in countries if not c.get("suppressed") and c.get("share_pay") is not None
    ]
    sorted_countries = sorted(
        countries,
        key=lambda c: (
            c.get("share_pay") is None,
            -(float(c["share_pay"]) if c.get("share_pay") is not None else -1.0),
            clean_text(str(c.get("name") or "")),
        ),
    )

    highest = max(valid_countries, key=lambda c: float(c["share_pay"])) if valid_countries else None
    lowest = min(valid_countries, key=lambda c: float(c["share_pay"])) if valid_countries else None

    eu_employer_row = next(
        (e for e in (data.get("employers") or []) if e.get("slug") == "eu-27"),
        {},
    )
    employers_total = int(eu_employer_row.get("employers") or panel_boards)
    ict_share = eu_employer_row.get("ict_share")
    sectors = eu_employer_row.get("sectors") or {}
    mfg_share = sectors.get("C")

    spain_ba = next(
        (b for b in (data.get("before_after") or []) if b.get("slug") == "spain"),
        None,
    )

    lines = [
        "# EU Pay Transparency Tracker Dataset",
        "",
        (
            "A weekly-updated open dataset (CC BY 4.0) measuring pay disclosure in new EU-27 job ads "
            "across all 27 member states ahead of and following national transposition of **Directive (EU) 2023/970** "
            "(EU Pay Transparency Directive). Built and maintained by "
            f"[RoleFinder (jobsdato.com)]({TRACKER_URL})."
        ),
        "",
        "## Headline Snapshot",
        "",
        f"- **Reporting period (4-week rolling pool):** `{period_label}` (build `{week}`, refreshed `{generated_at}`)",
        f"- **New EU-27 employer-board ads ({panel_id} fixed panel):** **{eu_n:,}** across **{employers_total:,}** employers",
        f"- **Ads stating pay:** **{fmt_share_ci(eu)}** ({eu_with_pay:,} ads)",
        f"- **Ranges (% of ads stating pay):** **{fmt_range_pct(eu)}** (median range width: **{fmt_spread(eu)}** from bottom to top)",
        f"- **Member states with national rule in force:** **{in_force_count} of {total_countries}** (legal status checked {laws_checked})",
        f"- **Frozen parser:** PTD parser v{parser_ver} (frozen {parser_frozen}, SHA `{parser_sha}`, reads all 24 official EU languages)",
        f"- **Live interactive tracker & country charts:** [{TRACKER_URL}]({TRACKER_URL})",
        "",
        "## Key Findings",
        "",
    ]

    if highest and lowest:
        lines.append(
            f"- **Wide cross-country spread:** **{clean_text(highest['name'])}** leads at "
            f"**{fmt_share_ci(highest)}** (n = {int(highest['n']):,}), while "
            f"**{clean_text(lowest['name'])}** is lowest at "
            f"**{fmt_share_ci(lowest)}** (n = {int(lowest['n']):,})."
        )

    if spain_ba:
        sp_before = spain_ba.get("before") or {}
        sp_after = spain_ba.get("after") or {}
        sp_diff = spain_ba.get("diff") or {}
        lines.append(
            f"- **Immediate jump after Spain's national decree (19 Nov 2026):** Among the same "
            f"**{int(spain_ba.get('same_employers') or 0):,}** panel employers posting before and after "
            f"Royal Decree-law 39/2026, pay disclosure jumped **+{float(sp_diff.get('pp') or 0):.1f} points** "
            f"(from **{fmt_pct(sp_before.get('share_pay'))}** to **{fmt_pct(sp_after.get('share_pay'))}**, "
            f"95% interval +{float(sp_diff.get('lo') or 0):.1f} to +{float(sp_diff.get('hi') or 0):.1f}), "
            f"backed by visible employer-level switches in our 19 to 29 Nov spot check "
            f"(BBVA: 0 of 11 to 15 of 17; Thales: 0 of 9 to 11 of 17; ABB: 1 of 41 to 10 of 18)."
        )

    lines.append(
        f"- **Pay ranges dominate, and spreads are wide:** Across the EU-27, **{fmt_range_pct(eu)}** of ads "
        f"stating pay give a range rather than a single figure; the median range spans **{fmt_spread(eu)}** "
        f"from lower bound to upper bound, and **{fmt_pct(eu.get('share_wide_50_pct'))}** of ranges are "
        f"at least 50% wide."
    )

    if stock.get("n") and stock.get("share_pay") is not None:
        lines.append(
            f"- **Stock of currently open ads:** Of **{int(stock['n']):,}** EU-27 employer-board ads open "
            f"at build time, **{fmt_share_ci(stock)}** state pay under frozen parser v{parser_ver}."
        )

    if ict_share is not None and mfg_share is not None:
        lines.append(
            f"- **Employer mix disclosure:** The fixed panel covers **{employers_total:,}** EU-27 employers "
            f"(largest NACE Rev. 2 sections: Information and communication **{float(ict_share):.1f}%**, "
            f"Manufacturing **{float(mfg_share):.1f}%**)."
        )

    lines.extend(
        [
            "",
            "## Charts",
            "",
            f"Interactive versions for every EU-27 country are available at [jobsdato.com/data/eu-pay-transparency-tracker]({TRACKER_URL}).",
            "",
            "### EU-27 Weekly Trend",
            "",
            "![EU-27 Pay Transparency Weekly Trend](charts/chart-eu-27.png)",
            "",
            "### Spain: Weekly Trend Around 19 Nov 2026 Decree",
            "",
            f"![Spain Pay Transparency Weekly Trend](charts/chart-spain.png)",
            "",
            f"Interactive Spain view: [{TRACKER_URL}?country=spain]({TRACKER_URL}?country=spain)",
            "",
            f"## EU-27 Country Breakdown ({period_label})",
            "",
            (
                "New job ads from fixed employer panel "
                f"{panel_id} pooled across the four complete weeks `{period_label}`, sorted by share stating pay. "
                "Intervals are 95% Wilson confidence intervals. Cells with fewer than 100 ads are suppressed; "
                "range shares require at least 30 ads with pay and median widths require at least 20 valid ranges."
            ),
            "",
            "| Country | New ads | State pay (95% CI) | Ranges (% of pay ads) | Median range width | National law status |",
            "|---|---:|---:|---:|---:|---|",
            (
                f"| **EU-27 (All)** | **{eu_n:,}** | **{fmt_share_ci(eu)}** | "
                f"**{fmt_range_pct(eu)}** | **{fmt_spread(eu)}** | **{in_force_count} of {total_countries} in force** |"
            ),
        ]
    )

    for c in sorted_countries:
        slug = clean_text(str(c.get("slug") or ""))
        name = md_escape(str(c.get("name") or slug))
        country_link = f"[{name}]({TRACKER_URL}?country={slug})" if slug else name
        law_info = c.get("law") or laws.get(slug)
        lines.append(
            f"| {country_link} | {int(c.get('n') or 0):,} | {fmt_share_ci(c)} | "
            f"{fmt_range_pct(c)} | {fmt_spread(c)} | {md_escape(fmt_law_status(law_info))} |"
        )

    lines.append("")
    lines.extend(render_before_after_section(list(data.get("before_after") or [])))

    lines.extend(
        [
            "## Files in This Repository",
            "",
            "| File | Contents | Direct live URL |",
            "|---|---|---|",
            f"| [data/eu-pay-transparency.json](data/eu-pay-transparency.json) | Complete structured JSON payload (weekly series, 4-week pools by country/role/language, before/after tables, employer base, national laws, method log) | [{API_URL}]({API_URL}) |",
            f"| [data/eu-pay-transparency-tracker.csv](data/eu-pay-transparency-tracker.csv) | Master CSV combining weekly EU-27 totals, 4-week country, role, language, and before/after tables | [{BASE_URL}/data/eu-pay-transparency-tracker.csv]({BASE_URL}/data/eu-pay-transparency-tracker.csv) |",
            f"| [data/eu-pay-transparency-tracker-weekly.csv](data/eu-pay-transparency-tracker-weekly.csv) | Weekly time series by country and EU-27 with national law status and switch-on week flags | [{BASE_URL}/data/eu-pay-transparency-tracker-weekly.csv]({BASE_URL}/data/eu-pay-transparency-tracker-weekly.csv) |",
            f"| [data/eu-pay-transparency-tracker-employers.csv](data/eu-pay-transparency-tracker-employers.csv) | Fixed-panel employer counts, size proxy brackets, and NACE Rev. 2 sector shares by country | [{BASE_URL}/data/eu-pay-transparency-tracker-employers.csv]({BASE_URL}/data/eu-pay-transparency-tracker-employers.csv) |",
            f"| [data/eu-pay-transparency-tracker-national-laws.csv](data/eu-pay-transparency-tracker-national-laws.csv) | Primary-source legal tracker for all 27 member states (official gazette citations, status, in-force or proposed dates) | [{BASE_URL}/data/eu-pay-transparency-tracker-national-laws.csv]({BASE_URL}/data/eu-pay-transparency-tracker-national-laws.csv) |",
            f"| [charts/chart-eu-27.png](charts/chart-eu-27.png) | EU-27 weekly 3-panel chart (share stating pay, range share, median range width) | [{TRACKER_URL}/chart-eu-27.png]({TRACKER_URL}/chart-eu-27.png) |",
            f"| [charts/chart-spain.png](charts/chart-spain.png) | Spain weekly 3-panel chart with 19 Nov 2026 law marker | [{TRACKER_URL}/chart-spain.png]({TRACKER_URL}/chart-spain.png) |",
            "",
            "## Quick Usage",
            "",
            "### Download with curl",
            "",
            "```bash",
            f"curl -sSLO {RAW_BASE}/data/eu-pay-transparency-tracker.csv",
            f"curl -sSLO {RAW_BASE}/data/eu-pay-transparency-tracker-weekly.csv",
            f"curl -sSLO {RAW_BASE}/data/eu-pay-transparency-tracker-national-laws.csv",
            f"curl -sSLO {RAW_BASE}/data/eu-pay-transparency.json",
            "```",
            "",
            "### Load in Python (stdlib only)",
            "",
            "```python",
            "import csv, urllib.request",
            "",
            f'url = "{RAW_BASE}/data/eu-pay-transparency-tracker-weekly.csv"',
            'lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()',
            "rows = list(csv.DictReader(lines))",
            'spain = [r for r in rows if r["slug"] == "spain"]',
            "for r in spain:",
            '    print(r["week"], r["n"], f"{r[\'share_pay\']}%", r["law_status"])',
            "```",
            "",
            "## Methodology Summary",
            "",
            (
                f"- **Fixed employer panel ({panel_id}):** Restricted to employer ATS career sites registered on "
                f"RoleFinder before **{panel_before}** so weekly movements reflect employer behavior rather than "
                "new board additions. New ads are ads first seen in that ISO week (posted within 14 days when "
                "the board reports a posting date)."
            ),
            (
                f"- **Frozen multilingual parser:** PTD parser v{parser_ver} (frozen {parser_frozen}, "
                f"code hash `{parser_sha}`) reads each ad's own title and body text across all 24 official EU "
                "languages. Readings are stored permanently in a non-purged ledger when first seen; the weekly "
                "build refuses to run if parser code changes under the same version."
            ),
            (
                "- **Uncertainty & suppression:** Shares carry 95% Wilson intervals; median range widths carry "
                "order-statistic 95% intervals. Cells under 100 ads (50 for weekly points) are suppressed; "
                "range shares require at least 30 pay ads and range widths require at least 20 valid ranges "
                "with upper/lower ratios between 1.01 and 4.0."
            ),
            (
                "- **National laws & employer composition:** Transposition dates and citations come from primary "
                "official gazettes, parliaments, and ministries for all 27 member states. Employer size uses "
                "open roles on RoleFinder as a labelled proxy, and NACE Rev. 2 sections are classified per employer."
            ),
            (
                "- **Update cadence:** RoleFinder rebuilds the tracker every Monday at 05:00 UTC after the "
                "completed ISO week closes; this repository automatically syncs every Monday at 07:00 UTC."
            ),
            "",
            "## Citation & License",
            "",
            (
                f"This dataset and charts are published under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE)** "
                f"({CC_BY_URL}). You are free to share, republish, and adapt the data and charts for journalism, research, "
                f"and commercial analysis with attribution linking to [{TRACKER_URL}]({TRACKER_URL})."
            ),
            "",
            "### Suggested Citation",
            "",
            "Plain text:",
            "",
            "```text",
            f"RoleFinder (jobsdato.com). EU Pay Transparency Tracker: Pay in New EU-27 Job Ads by Week (Method v{parser_ver}, build {week}). Available at: {TRACKER_URL} (CC BY 4.0).",
            "```",
            "",
            "BibTeX:",
            "",
            "```bibtex",
            "@dataset{rolefinder_eu_pay_transparency_2026,",
            "  author       = {{RoleFinder (jobsdato.com)}},",
            "  title        = {{EU Pay Transparency Tracker: Pay in New EU-27 Job Ads by Week}},",
            "  year         = {2026},",
            f"  version      = {{v{parser_ver} ({week})}},",
            f"  url          = {{{TRACKER_URL}}},",
            "  license      = {CC-BY-4.0}",
            "}",
            "```",
            "",
        ]
    )

    output = "\n".join(lines)
    # Guarantee no em dashes or en dashes appear anywhere in generated output
    output = output.replace("\u2014", " - ").replace("\u2013", "-")
    return output


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    raw_json = http_get(API_URL, "application/json")
    try:
        data = json.loads(raw_json.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(f"Error: invalid JSON from {API_URL}: {exc}", file=sys.stderr)
        return 1

    if not isinstance(data, dict) or not (data.get("pool") or {}).get("eu"):
        print("Error: JSON payload missing pool.eu; refusing to overwrite.", file=sys.stderr)
        return 1

    json_path = DATA_DIR / "eu-pay-transparency.json"
    json_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    for filename, url in CSV_SOURCES:
        body = http_get(url, "text/csv,text/plain")
        text = body.decode("utf-8")
        if len(text.splitlines()) < 2:
            print(f"Error: CSV {filename} from {url} had fewer than 2 lines.", file=sys.stderr)
            return 1
        (DATA_DIR / filename).write_text(text.rstrip("\n") + "\n", encoding="utf-8")

    for filename, url in CHART_SOURCES:
        png = http_get(url, "image/png")
        if not png.startswith(PNG_MAGIC):
            print(f"Error: {filename} from {url} is not a valid PNG.", file=sys.stderr)
            return 1
        (CHARTS_DIR / filename).write_bytes(png)

    readme = render_readme(data)
    README_PATH.write_text(readme, encoding="utf-8")

    eu = data["pool"]["eu"]
    print(
        f"Updated EU Pay Transparency dataset ({data.get('week')}, "
        f"n={eu.get('n')}, share_pay={eu.get('share_pay')}%)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
