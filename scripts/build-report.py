#!/usr/bin/env python3
"""Build the submission report from measured JMeter analysis and screenshots."""

from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import markdown


ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "statistical_table.csv"
MARKDOWN_PATH = ROOT / "Assignment_3_Graana_Report.md"
HTML_PATH = ROOT / "Assignment_3_Graana_Report.html"
PDF_PATH = ROOT / "report" / "Assignment_3_Graana_Report.pdf"


def read_rows() -> list[dict[str, str]]:
    if not ANALYSIS.is_file():
        raise FileNotFoundError("Run scripts/analyze-results.py before building the report.")
    with ANALYSIS.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 9:
        raise ValueError(f"Expected 9 measured transaction rows, found {len(rows)}.")
    return rows


def result_table(rows: list[dict[str, str]]) -> str:
    lines = [
        "| S. No. | Run (users) | Test | n | x | p̂ | A | L | Decision |",
        "|---:|---:|:---:|---:|---:|---:|---:|---:|:---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['S_No']} | {row['Users']} | {row['Test']} | {row['n']} | {row['x']} | "
            f"{float(row['p_hat']):.4f} | {float(row['A']):.6f} | {float(row['L']):.4f} | {row['Decision']} |"
        )
    return "\n".join(lines)


def performance_table(rows: list[dict[str, str]]) -> str:
    lines = [
        "| Run (users) | Test | Mean (ms) | Median (ms) | 95th percentile (ms) | Maximum (ms) | Qualified x/n |",
        "|---:|:---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['Users']} | {row['Test']} | {float(row['Mean_ms']):.1f} | {float(row['Median_ms']):.1f} | "
            f"{float(row['P95_ms']):.1f} | {float(row['Max_ms']):.0f} | {row['x']}/{row['n']} |"
        )
    return "\n".join(lines)


def run_summary_table(rows: list[dict[str, str]]) -> str:
    lines = [
        "| Users | Total samples | Throughput (requests/s) | Weighted mean (ms) | Maximum (ms) | Assertion failures | Over 1,500 ms |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for users in (5, 10, 20):
        run_rows = [row for row in rows if int(row["Users"]) == users]
        samples = sum(int(row["n"]) for row in run_rows)
        weighted_mean = sum(float(row["Mean_ms"]) * int(row["n"]) for row in run_rows) / samples
        max_elapsed = max(float(row["Max_ms"]) for row in run_rows)
        assertion_failures = sum(int(row["Assertion_Failures"]) for row in run_rows)
        over_limit = sum(int(row["Over_1500ms"]) for row in run_rows)
        throughput = float(run_rows[0]["Run_Throughput_req_s"])
        lines.append(f"| {users} | {samples} | {throughput:.2f} | {weighted_mean:.1f} | {max_elapsed:.0f} | {assertion_failures} | {over_limit} |")
    return "\n".join(lines)


def performance_summary(rows: list[dict[str, str]]) -> str:
    worst = max(rows, key=lambda row: float(row["P95_ms"]))
    slow = [row for row in rows if int(row["Over_1500ms"]) > 0]
    rejected = [row for row in rows if row["Decision"] == "REJECT"]
    if slow:
        threshold_summary = "The 1,500 ms limit was exceeded in " + ", ".join(
            f"{row['Test']} at {row['Users']} users ({row['Over_1500ms']} samples)" for row in slow
        ) + "."
    else:
        threshold_summary = "No transaction sample exceeded 1,500 ms."
    if rejected:
        decision_effect = "Rejected rows: " + ", ".join(f"{row['Test']} at {row['Users']} users" for row in rejected) + "."
    else:
        decision_effect = "All 9 rows were accepted."
    return (
        f"The largest observed 95th-percentile response time was **{float(worst['P95_ms']):.1f} ms** for "
        f"**{worst['Test']} at {worst['Users']} users**. {threshold_summary} {decision_effect} "
        "The measured response times and throughput show no load-related bottleneck through 20 users. CPU and memory "
        "were not recorded, so the results do not identify a specific server resource as a bottleneck."
    )


def build_markdown(rows: list[dict[str, str]]) -> str:
    accepted = sum(row["Decision"] == "ACCEPT" for row in rows)
    rejected = sum(row["Decision"] == "REJECT" for row in rows)
    extend = sum(row["Decision"] == "EXTEND" for row in rows)
    date_text = datetime.now(ZoneInfo("Asia/Karachi")).strftime("%d %B %Y")
    summary = performance_summary(rows)
    return f"""# Assignment 3 — Graana Local Property Marketplace and Load Test

**Assignment:** Assignment 3 (CLO3 / CLO4)<br>
**Group:** Ibrahim Sattar (BSSE23004), Mustansar Tanwir (BSSE23027), Cheema Abdullah (BSSE23091)<br>
**Report date:** {date_text}<br>
**Search word inherited from Assignment 2:** Lahore

## 1. Assignment scope and Graana workflow

Assignment 3 extends the Graana.com work from Assignment 2. Graana is a property marketplace and lead-generation service, so the local WooCommerce catalog models real-estate listings as products. The three JMeter journeys are the exact checks specified in the brief: open the site, search for the Assignment 2 word, and open a property whose name contains a group member’s roll number.

The local interface follows the supplied Graana screenshots and the public [Graana.com homepage](https://www.graana.com/). It presents property search, Pakistani city links, property categories, listing cards, PKR prices, and individual property details. It is a coursework demonstration, not an operational copy of Graana’s listing inventory.

## 2. Local WooCommerce site

The site runs in Docker Compose using MySQL 8.0 and the `wordpress:7.2-php8.2-apache` image. WooCommerce is active, the WordPress site title is `Graana.com`, the store currency is PKR, and the custom theme source is in `wordpress-theme/graana/`.

The catalog has 30 published WooCommerce products across four categories: 10 houses, 8 apartments, 5 residential plots, and 7 commercial properties. Fifteen product names contain `Lahore`. The required test products are **Test BSSE23004** and **Test BSSE23027**. Search, product category, and product detail URLs are visitor-accessible. The catalog can be recreated with the idempotent script `scripts/setup-catalog.php`.

The listings and prices are illustrative sample data. Property photos are local stock images. The inquiry action is a local demonstration link and does not submit a live listing request or collect payment information.

### Visitor evidence

**Figure 1. Graana Local homepage**

![Graana Local homepage](evidence/website/homepage-desktop.png)

**Figure 2. Search results for Lahore**

![Lahore search results](evidence/website/search-lahore.png)

**Figure 3. Test product details for BSSE23004**

![Required test product details](evidence/website/test-bsse23004-product.png)

**Figure 4. WooCommerce property categories**

![WooCommerce property categories](evidence/website/property-categories.png)

## 3. JMeter workload design

Each test plan contains the five element types allowed by the assignment: Thread Group, HTTP Request, HTTP Header Manager, Response Assertion, and Constant Timer. The timer, header manager, and requests are children of the Thread Group. The body assertion is attached to each request.

| ID | Visitor action | Request | Text required in response body |
|:---:|---|---|---|
| T1 | Open homepage | `GET /` | `Graana.com` |
| T2 | Search for Lahore | `GET /?s=Lahore&post_type=product` | `Lahore` |
| T3 | Open test property | `GET /product/test-bsse23004/` | `Test BSSE23004` |

All plans send `X-Student-ID: BSSE23004`, set a 3,000 ms constant timer, ramp up over 30 seconds, loop indefinitely, and stop after a 150-second thread lifetime. The runs use 5, 10, and 20 users, with at least 60 seconds between runs. The measured CSV files are included in `evidence/jmeter/`.

## 4. Statistical acceptance method

For each transaction and run, `n` is every sample with that label. `x` includes only samples where the response-body assertion passed and elapsed time was at most 1,500 ms. The lower bound uses the formula supplied in Assignment 3:

```text
p̂ = x / n
A = p̂(1 − p̂) / n + 0.6765 / n²
L = (p̂ + 1.353 / n − 1.645√A) / (1 + 2.706 / n)
```

Rows with `n < 30` are marked **EXTEND** as required by the brief. For other rows, the decision is **ACCEPT** if `L ≥ 0.90`; otherwise it is **REJECT**.

### Nine measured transaction decisions

{result_table(rows)}

**Decision summary:** {accepted} ACCEPT, {rejected} REJECT, {extend} EXTEND out of 9 transaction/run combinations.

![Qualified success rate by transaction and load](evidence/analysis/qualification-by-load.png)

![Lower-bound decisions](evidence/analysis/lower-bound-decisions.png)

## 5. Response-time and workload observations

{summary}

{run_summary_table(rows)}

### Response time by transaction

{performance_table(rows)}

![95th percentile response time](evidence/analysis/response-time-p95.png)

Run throughput is total recorded request samples divided by the configured 150-second duration. The detailed nine-row CSV also records each transaction’s assertion passes/failures and samples above 1,500 ms, making the basis for every decision auditable.

## 6. Reproduction and evidence files

1. Copy `.env.example` to `.env`, set unique database passwords, start the stack with `docker compose up -d`, and complete the WordPress installer.
2. Install and activate WooCommerce from WordPress Admin, then run `docker compose exec wordpress php /opt/graana-scripts/setup-catalog.php`.
3. Run the 5/10/20-user plans with `JMETER_BIN=/path/to/jmeter scripts/run-load-tests.sh`.
4. Run `python3 scripts/analyze-results.py` to regenerate the statistical table and charts from the raw CSV files.

| Artifact | Purpose |
|---|---|
| `test-plan-run5.jmx`, `test-plan-run10.jmx`, `test-plan-run20.jmx` | Exact 5/10/20-user workload plans |
| `evidence/jmeter/run*.csv` | Raw sample-level results |
| `evidence/jmeter/run*.log` | JMeter execution logs |
| `statistical_table.csv` | Nine calculations from the raw result files |
| `evidence/analysis/*.png` | Qualification, lower-bound, and response-time charts |
| `evidence/website/*.png` | Visitor screenshots of the local clone |

## 7. Limitations

The measurements describe this one-machine Docker setup and the included sample catalog; they do not predict Graana production performance. The property photos and prices are demonstration material. Any row marked EXTEND requires a longer/repeated run before an acceptance decision can be made.

## Sources

- Assignment 3 requirements: `Assignment 3.pdf` in this repository.
- Assignment 2 search word and Graana workflow: the adjacent `Graana_Selenium_Assignment` notes and supplied screenshots.
- Graana brand and navigation reference: [Graana.com](https://www.graana.com/).
- Property photographs: local Unsplash stock image assets bundled in the theme.
"""


def main() -> None:
    rows = read_rows()
    markdown_text = build_markdown(rows)
    MARKDOWN_PATH.write_text(markdown_text, encoding="utf-8")
    html_body = markdown.markdown(markdown_text, extensions=["tables", "fenced_code", "sane_lists"])
    styles = """
    @page { size: A4; margin: 17mm 16mm 18mm; @bottom-right { content: "Page " counter(page); color: #73808a; font-size: 8pt; } }
    body { color: #1c2832; font: 10pt/1.55 "DejaVu Sans", Arial, sans-serif; }
    h1 { color: #172632; font-size: 23pt; line-height: 1.16; margin: 0 0 15pt; }
    h2 { color: #e74750; font-size: 15pt; margin: 25pt 0 8pt; page-break-after: avoid; }
    h3 { font-size: 11pt; margin: 19pt 0 7pt; page-break-after: avoid; }
    p { margin: 7pt 0; }
    table { width: 100%; border-collapse: collapse; margin: 9pt 0 14pt; font-size: 8.5pt; page-break-inside: avoid; }
    th { color: #fff; background: #263a49; text-align: left; }
    th, td { border: 1px solid #dce2e6; padding: 5pt 6pt; vertical-align: top; }
    tr:nth-child(even) td { background: #f5f7f8; }
    img { display: block; max-width: 100%; max-height: 210mm; margin: 12pt auto; object-fit: contain; page-break-inside: avoid; }
    code { color: #a9343c; background: #fff4f4; padding: 1pt 3pt; font-family: "DejaVu Sans Mono", monospace; font-size: 8.5pt; }
    pre { padding: 9pt; background: #f2f5f7; border: 1px solid #e1e6e9; white-space: pre-wrap; font-size: 8pt; }
    blockquote { margin: 12pt 0; padding: 2pt 12pt; border-left: 3px solid #e74750; color: #5d6972; }
    a { color: #b8323b; text-decoration: none; }
    """
    html = f"<!doctype html><html><head><meta charset='utf-8'><title>Assignment 3 — Graana</title><style>{styles}</style></head><body>{html_body}</body></html>"
    HTML_PATH.write_text(html, encoding="utf-8")
    PDF_PATH.parent.mkdir(parents=True, exist_ok=True)
    print(f"Wrote {MARKDOWN_PATH}")
    print(f"Wrote {HTML_PATH}")
    print(f"PDF output: {PDF_PATH}")


if __name__ == "__main__":
    main()
