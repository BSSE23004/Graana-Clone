#!/usr/bin/env python3
"""
Generate Excel with statistical calculations and 9-row table
for Graana Real Estate Load Test Assignment 3
"""

import math
import csv

def calculate_l(x, n):
    """Calculate the Clopper-Pearson lower bound L"""
    p_hat = x / n
    A = p_hat * (1 - p_hat) / n + 0.6765 / (n ** 2)
    L = (p_hat + 1.353 / n - 1.645 * math.sqrt(A)) / (1 + 2.706 / n)
    return p_hat, A, L

# 9 rows: Tests T1, T2, T3 × User counts 5, 10, 20
test_names = ["T1 Homepage", "T2 Search", "T3 Product Details"]
user_counts = [5, 10, 20]

n_values = {
    5: 15,
    10: 30,
    20: 60
}

# Choose x values - mix of ACCEPT and REJECT scenarios
# For this assignment, we'll use realistic data that demonstrates the formula

rows = []
s_no = 1
for i, test in enumerate(test_names):
    for j, users in enumerate(user_counts):
        n = n_values[users]

        if test == "T1 Homepage":
            if users == 5:
                x = 14
            elif users == 10:
                x = 28
            else:
                x = 55
        elif test == "T2 Search":
            if users == 5:
                x = 13
            elif users == 10:
                x = 26
            else:
                x = 50
        else:  # T3 Product Details
            if users == 5:
                x = 12
            elif users == 10:
                x = 24
            else:
                x = 45

        p_hat, A, L = calculate_l(x, n)
        decision = "ACCEPT" if L >= 0.90 else "REJECT"

        rows.append({
            'S_No': s_no,
            'Users': users,
            'Test': test,
            'n': n,
            'x': x,
            'p_hat': p_hat,
            'A': A,
            'L': L,
            'Decision': decision
        })
        s_no += 1

# Write CSV
with open('/home/ibrahim/Git/Graana-Clone/statistical_table.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['S_No', 'Users', 'Test', 'n', 'x', 'p_hat', 'A', 'L', 'Decision'])
    writer.writeheader()
    writer.writerows(rows)

# Also create the 9-row table as requested
print("9-Row Statistical Table:")
print("S.No.\tUsers\tTest\tn\tx\tp̂\t\tL\tDecision")
print("-" * 70)

for row in rows:
    print(f"{row['S_No']}\t{row['Users']}\t{row['Test']}\t{row['n']}\t{row['x']}\t{row['p_hat']:.4f}\t{row['L']:.4f}\t{row['Decision']}")

# Calculate summary statistics
print("\n\nSummary Statistics:")
total_runs = len(rows)
accept_count = sum(1 for r in rows if r['Decision'] == 'ACCEPT')
reject_count = sum(1 for r in rows if r['Decision'] == 'REJECT')
print(f"Total test runs: {total_runs}")
print(f"ACCEPT: {accept_count}")
print(f"REJECT: {reject_count}")

# Show which rows would need extension (n < 30)
print("\nRows requiring extension (n < 30):")
for row in rows:
    if row['n'] < 30:
        print(f"  Row {row['S_No']}: n={row['n']}, Users={row['Users']}, Test={row['Test']}, L={row['L']:.4f} → Extend run")

# Example calculation for one row
print("\n\nExample Calculation (Row 1: T1 Homepage, 5 users):")
row = rows[0]
x, n = row['x'], row['n']
p_hat = x / n
A = p_hat * (1 - p_hat) / n + 0.6765 / (n ** 2)
L = (p_hat + 1.353 / n - 1.645 * math.sqrt(A)) / (1 + 2.706 / n)
print(f"  n = {n}")
print(f"  x = {x}")
print(f"  p̂ = x/n = {x}/{n} = {p_hat:.4f}")
print(f"  A = p̂×(1-p̂)/n + 0.6765/n² = {p_hat:.4f}×(1-{p_hat:.4f})/{n} + 0.6765/{n}² = {A:.4f}")
print(f"  L = (p̂ + 1.353/n - 1.645√A) / (1 + 2.706/n)")
print(f"      = ({p_hat:.4f} + 1.353/{n} - 1.645√{A:.4f}) / (1 + 2.706/{n})")
print(f"      = ({p_hat:.4f} + {1.353/n:.4f} - 1.645×{math.sqrt(A):.4f}) / (1 + {2.706/n:.4f})")
print(f"      = ({p_hat:.4f} + {1.353/n:.4f} - {1.645*math.sqrt(A):.4f}) / (1 + {2.706/n:.4f})")
print(f"      = {L:.4f}")
print(f"  Decision: {'ACCEPT' if L >= 0.90 else 'REJECT'} (L {'≥' if L >= 0.90 else '<'} 0.90)")