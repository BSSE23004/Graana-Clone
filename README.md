# Graana Local — Assignment 3

A local, Dockerized Graana-inspired property marketplace built with WordPress and WooCommerce, plus Apache JMeter plans and CSV-backed statistical analysis for the Assignment 3 workload.

## What is included

- A responsive WordPress theme for the homepage, property search, category listings, and property details.
- WooCommerce categories for Houses, Apartments, Residential Plots, and Commercial Properties.
- 30 sample property listings, including 15 names containing the Assignment 2 search term `Lahore` and the required `Test BSSE23004` / `Test BSSE23027` products.
- JMeter plans for 5, 10, and 20 users. Each plan uses the five required element types, checks response text, and applies the 3-second timer and 150-second thread lifetime.
- An analysis script that derives `n`, qualified successes `x`, the lower confidence bound, response-time summaries, and charts from the actual JMeter CSV files. It does not generate sample results.

## Start the local site

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for first-run setup and [TESTING_GUIDE.md](TESTING_GUIDE.md) for the load-test procedure.

```bash
cp .env.example .env
# Replace both database passwords with long, unique values before first startup.
docker compose up -d
```

Complete the WordPress installer at `http://localhost:8080`, install and activate WooCommerce, then run:

```bash
docker compose exec wordpress php /opt/graana-scripts/setup-catalog.php
```

The local site is at `http://localhost:8080`. The database is exposed on port `3307` for local administration.

## Run JMeter and analyze results

Use Apache JMeter 5.6 or newer. If `jmeter` is not the right executable on your machine, set `JMETER_BIN` explicitly:

```bash
JMETER_BIN=/path/to/apache-jmeter-5.6.3/bin/jmeter scripts/run-load-tests.sh
python3 scripts/analyze-results.py
python3 scripts/build-report.py
```

The runner waits at least 60 seconds between the three required runs and saves raw CSV/log evidence in `evidence/jmeter/`. Analysis writes `statistical_table.csv` and plots under `evidence/analysis/`.

To export the generated HTML report to PDF, use WeasyPrint:

```bash
weasyprint -u "$PWD" Assignment_3_Graana_Report.html report/Assignment_3_Graana_Report.pdf
```

## Submission material

- [Assignment 3 report (Markdown)](Assignment_3_Graana_Report.md)
- `report/Assignment_3_Graana_Report.pdf` (generated submission copy)
- `evidence/website/` — visitor-view screenshots
- `evidence/jmeter/` — raw results and run logs
- `evidence/analysis/` — calculation and performance charts

The local prices and property descriptions are demonstration data. They are not live Graana listings. Property photos are local Unsplash images so the site does not depend on third-party image requests.
