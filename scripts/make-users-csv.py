#!/usr/bin/env python3
"""Write the test-account CSV for the performance tests.

Each row is one account = one virtual user. The setUp Thread Group registers every
row; in the measured workflow each thread takes its own row with
${__CSVRead(../data/users.csv,<column>)} and keeps it for the whole run
(forgot password -> reset to new_password -> login), so the number of rows must be
at least the total number of threads of the largest plan (workflow.md §4).

No header line: __CSVRead would hand the header to the first thread as an account.
Columns: 0 name, 1 email, 2 password (used only to register), 3 new_password.

Usage: python3 scripts/make-users-csv.py [rows] [output]   (default 100 data/users.csv)
"""
import csv
import sys

rows = int(sys.argv[1]) if len(sys.argv) > 1 else 100
out = sys.argv[2] if len(sys.argv) > 2 else "data/users.csv"

with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    for i in range(1, rows + 1):
        w.writerow([f"Perf User {i:03d}", f"w6.user{i:03d}@perf.test", f"Start#{i:03d}", f"Reset#{i:03d}"])
print(f"{rows} accounts -> {out}")
