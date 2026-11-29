#!/usr/bin/env python3
"""Write the test-account CSV for the performance tests.

Each row is one account: registered by the setUp Thread Group, then used by the
measured workflow (forgot password -> reset to new_password -> login).
Rows must be well above the largest thread count (see workflow.md §4), so that
two threads never hold the same account at the same time.

Usage: python3 scripts/make-users-csv.py [rows] [output]   (default 1000 data/users.csv)
"""
import csv
import sys

rows = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
out = sys.argv[2] if len(sys.argv) > 2 else "data/users.csv"

with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["name", "email", "password", "new_password"])
    for i in range(1, rows + 1):
        w.writerow([f"Perf User {i:04d}", f"w6.user{i:04d}@perf.test", f"Start#{i:04d}", f"Reset#{i:04d}"])
print(f"{rows} accounts -> {out}")
