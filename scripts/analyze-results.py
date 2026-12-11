#!/usr/bin/env python3
"""Calculate Assignment 3's nine decisions from JMeter CSV files."""

from __future__ import annotations

import csv
import math
import statistics
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = ROOT / "evidence" / "jmeter"
OUTPUT_DIR = ROOT / "evidence" / "analysis"
USERS = (5, 10, 20)
TRANSACTIONS = ("T1", "T2", "T3")
RESPONSE_LIMIT_MS = 1500
ACCEPTANCE_TARGET = 0.90
Z_95_ONE_SIDED = 1.645


def lower_bound(successes: int, trials: int) -> tuple[float, float, float]:
    if trials <= 0:
        raise ValueError("A transaction must have at least one observation.")
    p_hat = successes / trials
    a_value = p_hat * (1 - p_hat) / trials + 0.6765 / (trials**2)
    lower = (p_hat + 1.353 / trials - Z_95_ONE_SIDED * math.sqrt(a_value)) / (1 + 2.706 / trials)
    return p_hat, a_value, lower


def percentile(values: list[float], percent: float) -> float:
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    position = (len(ordered) - 1) * percent / 100
    lower_index = math.floor(position)
    upper_index = math.ceil(position)
    if lower_index == upper_index:
        return ordered[lower_index]
    fraction = position - lower_index
    return ordered[lower_index] * (1 - fraction) + ordered[upper_index] * fraction


def read_run(users: int) -> list[dict[str, str]]:
    path = RUN_DIR / f"run{users}.csv"
    if not path.is_file():
        raise FileNotFoundError(f"Missing JMeter result file: {path}")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        required = {"elapsed", "label", "success"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name} is missing CSV columns: {', '.join(sorted(missing))}")
        return list(reader)


def build_rows() -> list[dict[str, object]]:
    output: list[dict[str, object]] = []
    row_number = 1
    for users in USERS:
        samples = read_run(users)
        run_duration = 150.0
        for transaction in TRANSACTIONS:
            transaction_samples = [sample for sample in samples if sample["label"].strip() == transaction]
            if not transaction_samples:
                raise ValueError(f"run{users}.csv has no samples for {transaction}.")
            elapsed = [float(sample["elapsed"]) for sample in transaction_samples]
            assertions_passed = [sample for sample in transaction_samples if sample["success"].strip().lower() == "true"]
            qualified = [sample for sample in assertions_passed if float(sample["elapsed"]) <= RESPONSE_LIMIT_MS]
            n = len(transaction_samples)
            x = len(qualified)
            p_hat, a_value, lower = lower_bound(x, n)
            if n < 30:
                decision = "EXTEND"
            else:
                decision = "ACCEPT" if lower >= ACCEPTANCE_TARGET else "REJECT"

            output.append({
                "S_No": row_number,
                "Users": users,
                "Test": transaction,
                "n": n,
                "x": x,
                "p_hat": p_hat,
                "A": a_value,
                "L": lower,
                "Decision": decision,
                "Assertion_Passes": len(assertions_passed),
                "Assertion_Failures": n - len(assertions_passed),
                "Over_1500ms": sum(value > RESPONSE_LIMIT_MS for value in elapsed),
                "Mean_ms": statistics.fmean(elapsed),
                "Median_ms": percentile(elapsed, 50),
                "P95_ms": percentile(elapsed, 95),
                "Max_ms": max(elapsed),
                "Run_Throughput_req_s": len(samples) / run_duration,
            })
            row_number += 1
    return output


def write_csv(rows: list[dict[str, object]]) -> None:
    path = ROOT / "statistical_table.csv"
    fields = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_charts(rows: list[dict[str, object]]) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    colors = {5: "#8db7cb", 10: "#ef977e", 20: "#e84b52"}

    fig, ax = plt.subplots(figsize=(10, 5.2), constrained_layout=True)
    positions = np.arange(len(TRANSACTIONS))
    bar_width = 0.23
    for offset, users in enumerate(USERS):
        run_rows = [row for row in rows if row["Users"] == users]
        rates = [float(row["p_hat"]) for row in run_rows]
        bars = ax.bar(positions + (offset - 1) * bar_width, rates, bar_width, label=f"{users} users", color=colors[users], zorder=3)
        ax.bar_label(bars, labels=[f"{value:.1%}" for value in rates], padding=3, fontsize=8)
    ax.axhline(ACCEPTANCE_TARGET, color="#273847", linestyle="--", linewidth=1.4, label="90% target")
    ax.set_xticks(positions, TRANSACTIONS)
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Qualified success rate (x / n)")
    ax.set_title("Transactions meeting the text check and 1,500 ms limit")
    ax.grid(axis="y", alpha=.2, zorder=0)
    ax.legend(frameon=False, ncols=4, loc="upper center")
    fig.savefig(OUTPUT_DIR / "qualification-by-load.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5.2), constrained_layout=True)
    labels = [f"{row['Test']} · {row['Users']} users" for row in rows]
    lower = [float(row["L"]) for row in rows]
    bar_colors = ["#398367" if row["Decision"] == "ACCEPT" else ("#d8a83d" if row["Decision"] == "EXTEND" else "#dc6b67") for row in rows]
    x_min = max(0.0, min(lower) - 0.035)
    bars = ax.barh(labels, [value - x_min for value in lower], left=x_min, color=bar_colors, zorder=3)
    ax.bar_label(bars, labels=[f"{value:.3f}" for value in lower], padding=4, fontsize=8)
    ax.axvline(ACCEPTANCE_TARGET, color="#273847", linestyle="--", linewidth=1.5)
    ax.set_xlim(min(x_min, ACCEPTANCE_TARGET) - 0.01, 1.02)
    ax.set_xlabel("95% one-sided lower bound (L); accept at or to the right of 0.90")
    ax.set_title("Statistical decisions by run and transaction")
    ax.grid(axis="x", alpha=.2, zorder=0)
    ax.invert_yaxis()
    fig.savefig(OUTPUT_DIR / "lower-bound-decisions.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
    positions = np.arange(len(TRANSACTIONS))
    for offset, users in enumerate(USERS):
        run_rows = [row for row in rows if row["Users"] == users]
        p95 = [float(row["P95_ms"]) for row in run_rows]
        bars = ax.bar(positions + (offset - 1) * bar_width, p95, bar_width, label=f"{users} users", color=colors[users], zorder=3)
        ax.bar_label(bars, labels=[f"{value:.0f}" for value in p95], padding=2, fontsize=8)
    ax.set_xticks(positions, TRANSACTIONS)
    ax.set_ylabel("95th percentile response time (ms)")
    max_p95 = max(float(row["P95_ms"]) for row in rows)
    ax.set_ylim(0, max(160, max_p95 * 1.35))
    ax.set_title("95th percentile response time · all samples under 1,500 ms")
    ax.grid(axis="y", alpha=.2, zorder=0)
    ax.legend(frameon=False, ncols=3, loc="upper center", bbox_to_anchor=(.5, 1.02))
    fig.savefig(OUTPUT_DIR / "response-time-p95.png", dpi=180)
    plt.close(fig)


def print_summary(rows: list[dict[str, object]]) -> None:
    print("S.No.  Users  Test  n  x  p̂  L  Decision")
    for row in rows:
        print(f"{row['S_No']:>4}  {row['Users']:>5}  {row['Test']}  {row['n']:>4}  {row['x']:>4}  {float(row['p_hat']):.4f}  {float(row['L']):.4f}  {row['Decision']}")
    print(f"\nACCEPT: {sum(row['Decision'] == 'ACCEPT' for row in rows)} | REJECT: {sum(row['Decision'] == 'REJECT' for row in rows)} | EXTEND: {sum(row['Decision'] == 'EXTEND' for row in rows)}")
    print(f"CSV: {ROOT / 'statistical_table.csv'}")
    print(f"Charts: {OUTPUT_DIR}")


def main() -> int:
    try:
        rows = build_rows()
        write_csv(rows)
        write_charts(rows)
        print_summary(rows)
    except (FileNotFoundError, ValueError) as error:
        print(f"Analysis could not be completed: {error}", file=sys.stderr)
        print("Run all three JMeter plans first. No results are simulated.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
