# Assignment 3 — Graana Local Property Marketplace and Load Test

**Assignment:** Assignment 3 (CLO3 / CLO4)<br>
**Group:** Ibrahim Sattar (BSSE23004), Mustansar Tanwir (BSSE23027), Cheema Abdullah (BSSE23091)<br>
**Report date:** 11 December 2026<br>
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

| S. No. | Run (users) | Test | n | x | p̂ | A | L | Decision |
|---:|---:|:---:|---:|---:|---:|---:|---:|:---:|
| 1 | 5 | T1 | 75 | 75 | 1.0000 | 0.000120 | 0.9652 | ACCEPT |
| 2 | 5 | T2 | 73 | 73 | 1.0000 | 0.000127 | 0.9643 | ACCEPT |
| 3 | 5 | T3 | 72 | 72 | 1.0000 | 0.000130 | 0.9638 | ACCEPT |
| 4 | 10 | T1 | 148 | 148 | 1.0000 | 0.000031 | 0.9820 | ACCEPT |
| 5 | 10 | T2 | 145 | 145 | 1.0000 | 0.000032 | 0.9817 | ACCEPT |
| 6 | 10 | T3 | 142 | 142 | 1.0000 | 0.000034 | 0.9813 | ACCEPT |
| 7 | 20 | T1 | 296 | 296 | 1.0000 | 0.000008 | 0.9909 | ACCEPT |
| 8 | 20 | T2 | 290 | 290 | 1.0000 | 0.000008 | 0.9908 | ACCEPT |
| 9 | 20 | T3 | 284 | 284 | 1.0000 | 0.000008 | 0.9906 | ACCEPT |

**Decision summary:** 9 ACCEPT, 0 REJECT, 0 EXTEND out of 9 transaction/run combinations.

![Qualified success rate by transaction and load](evidence/analysis/qualification-by-load.png)

![Lower-bound decisions](evidence/analysis/lower-bound-decisions.png)

## 5. Response-time and workload observations

The largest observed 95th-percentile response time was **125.7 ms** for **T1 at 10 users**. No transaction sample exceeded 1,500 ms. All 9 rows were accepted. The measured response times and throughput show no load-related bottleneck through 20 users. CPU and memory were not recorded, so the results do not identify a specific server resource as a bottleneck.

| Users | Total samples | Throughput (requests/s) | Weighted mean (ms) | Maximum (ms) | Assertion failures | Over 1,500 ms |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 220 | 1.47 | 85.8 | 154 | 0 | 0 |
| 10 | 435 | 2.90 | 89.3 | 136 | 0 | 0 |
| 20 | 870 | 5.80 | 80.3 | 173 | 0 | 0 |

### Response time by transaction

| Run (users) | Test | Mean (ms) | Median (ms) | 95th percentile (ms) | Maximum (ms) | Qualified x/n |
|---:|:---:|---:|---:|---:|---:|---:|
| 5 | T1 | 94.5 | 94.0 | 124.8 | 154 | 75/75 |
| 5 | T2 | 79.7 | 79.0 | 101.2 | 112 | 73/73 |
| 5 | T3 | 83.0 | 82.0 | 111.0 | 120 | 72/72 |
| 10 | T1 | 97.2 | 97.0 | 125.7 | 136 | 148/148 |
| 10 | T2 | 84.2 | 84.0 | 109.0 | 123 | 145/145 |
| 10 | T3 | 86.1 | 86.0 | 109.9 | 130 | 142/142 |
| 20 | T1 | 86.2 | 84.0 | 117.2 | 173 | 296/296 |
| 20 | T2 | 77.1 | 75.0 | 105.0 | 146 | 290/290 |
| 20 | T3 | 77.5 | 75.0 | 110.0 | 161 | 284/284 |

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
