#!/usr/bin/env python3
"""Check every row of a search CSV (keyword,expected_id,expected_name) against a running backend.

Usage: python3 -I scripts/check-search-csv.py data/skill-demo/search.csv
For each row: search returns 200 and its list contains expected_id; detail of expected_id returns 200 with
that id and expected_name. Then prints the answers to three wrong inputs used in the plan review."""
import csv, json, sys, urllib.error, urllib.parse, urllib.request
base = "http://localhost:3000"
def get(path):
    with urllib.request.urlopen(base + path, timeout=5) as r:
        return r.status, json.loads(r.read().decode())
ok = True
with open(sys.argv[1], encoding="utf-8") as f:
    for row in csv.DictReader(f):
        st, lst = get("/api/products?search=" + urllib.parse.quote(row["keyword"]))
        ids = [p["id"] for p in lst]
        eid = int(row["expected_id"])
        st2, d = get(f"/api/products/{eid}")
        good = st == 200 and eid in ids and st2 == 200 and d.get("id") == eid and d.get("name") == row["expected_name"]
        ok &= good
        print(f'{row["keyword"]!r:15} search {st} ids={ids} | detail {st2} id={d.get("id")} name_ok={d.get("name")==row["expected_name"]} -> {"OK" if good else "FAIL"}')
for label, path in [("unknown id 9999", "/api/products/9999"), ("no-match zzzz", "/api/products?search=zzzz")]:
    print(label, get(path))
try:
    get("/api/products?search=" + urllib.parse.quote("iPhone'"))
except urllib.error.HTTPError as e:
    print("quote keyword:", e.code, e.read()[:60])
print("ALL OK" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
