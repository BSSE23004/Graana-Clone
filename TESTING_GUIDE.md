# Testing and Results Guide

## Assignment transactions

The three transactions use only the five allowed JMeter element types: **Thread Group**, **HTTP Request**, **HTTP Header Manager**, **Response Assertion**, and **Constant Timer**. The header and timer, and all three requests, are children of the Thread Group.

| ID | Visitor action | Request | Response-body check |
|---|---|---|---|
| T1 | Open the homepage | `GET /` | `Graana.com` |
| T2 | Search for the Assignment 2 keyword | `GET /?s=Lahore&post_type=product` | `Lahore` |
| T3 | Open a required test product | `GET /product/test-bsse23004/` | `Test BSSE23004` |

Each plan sends `X-Student-ID: BSSE23004`, uses a **3,000 ms Constant Timer**, and configures the Thread Group for a **30-second ramp-up**, **Infinite** loop count, and **150-second thread lifetime**. The response assertion checks the response body for the expected text; a `200` status by itself does not pass the text check.

## Execute the three runs

The repository in this environment has Apache JMeter 5.6.3 at `/home/ibrahim/Git/apache-jmeter-5.6.3/bin/jmeter`. On another machine, set `JMETER_BIN` to the Apache JMeter 5.6+ executable.

```bash
JMETER_BIN=/path/to/apache-jmeter-5.6.3/bin/jmeter scripts/run-load-tests.sh
```

The runner generates `test-plan-run5.jmx`, `test-plan-run10.jmx`, and `test-plan-run20.jmx`; executes them in order; and waits 60 seconds between runs. It writes the JMeter CSV and execution log to `evidence/jmeter/run{5,10,20}.{csv,log}`. Do not edit the plans or restart the Docker services while a run is in progress.

## Statistical rule

For each transaction in each run:

- `n` is **every execution** of that transaction in that run.
- `x` counts an execution only when JMeter's text Response Assertion passed **and** `elapsed <= 1500 ms`.
- `p̂ = x / n`.
- `A = p̂(1 − p̂) / n + 0.6765 / n²`.
- `L = (p̂ + 1.353 / n − 1.645√A) / (1 + 2.706 / n)`.
- **ACCEPT** when `L ≥ 0.90`; otherwise **REJECT**. If `n < 30`, the assignment says extend and repeat that run; the analysis labels that row **EXTEND**.

Run the analysis only after all three JMeter CSV files exist:

```bash
python3 scripts/analyze-results.py
```

It writes the 9-row `statistical_table.csv`, response-time summaries, and charts in `evidence/analysis/`. Every value is calculated from the CSV files; if a run file or required column is missing, analysis stops without creating simulated results.

## What to review and include in the report

- `qualification-by-load.png`: qualified success rates against the 90% target.
- `lower-bound-decisions.png`: calculated lower bounds and ACCEPT/REJECT/EXTEND results.
- `response-time-p95.png`: 95th percentile response time across the three load levels.
- Raw JMeter CSVs and logs: sample-level evidence for `n`, `x`, elapsed time, response code, assertion result, and transaction label.
- Visitor screenshots: homepage, Lahore search results, product detail for `Test BSSE23004`, and property categories.

Explain the largest observed response-time increase and whether it also reduces the qualified success rate. Do not report expected or fabricated values as execution results. If any `n` is below 30, run an extension and retain the original run files as well.
