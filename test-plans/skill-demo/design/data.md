# Read-heavy workflow (skill demo) – test data

<!-- What this file is: the CSV test data of the skill demo's read-heavy workflow (workflow.md in this folder) and why it looks this way. Shared by the Load, Stress and Spike plans of test-plans/skill-demo/. The Task 1 file data/products.csv is not used and not changed. -->

**Status:** the student approved the data on 01/12/2026: the equal share of the products (an assumption) and the three `Pro` rows are kept.

## 1. Files

| File | Used by | Columns | Rows |
| --- | --- | --- | --- |
| `data/skill-demo/search.csv` | step 1 (search keyword) and step 2 (expected product) | `keyword`, `expected_id`, `expected_name` (header row) | 15 |
| Accounts file | – | – | **N/A**: no step logs in or uses a token (`workflow.md` §2.1, §3), so there is no account and no "one account per thread" rule |

Every product name and id comes from the seed in `eshop-sut/backend/database.js:98–102` (ids 1–5 in insert order). No person's data is involved: the file holds only catalogue names and search words.

## 2. How each column feeds an assertion

| Column | Step | What the plan does with it | Wrong answer it catches |
| --- | --- | --- | --- |
| `keyword` | 1. Search | Query parameter `search`, URL-encoded (spaces and Vietnamese letters) | – |
| `expected_id` | 1. Search | The search list must contain a product with this id; the id is then extracted from the response for step 2 | `200 []` (no match) or a list without the expected product |
| `expected_id` | 2. Detail | The body's `id` must equal it | `200 {}` for an unknown id (`server.js:161`) |
| `expected_name` | 2. Detail | The body's `name` must equal it | A different product returned for the id |

## 3. Why these rows

| Row type | Rows | Why |
| --- | --- | --- |
| A word of the name, as written | `iPhone`, `Samsung`, `MacBook`, `AirPods`, `Keychron` | The usual search; returns exactly one product |
| Lower case and two words | `iphone 15`, `galaxy s24`, `pro m3` | `LIKE` ignores the case of ASCII letters, and a space must reach the server URL-encoded |
| Vietnamese words | `Tai nghe`, `Bàn phím` | Non-ASCII letters must be URL-encoded and read as UTF-8. They are written **with the case of the product name**: SQLite's `LIKE` ignores case for ASCII letters only (measured 01/12/2026 with SQLite 3.46.1: `'Bàn phím cơ…' LIKE '%BÀN PHÍM%'` = 0, `LIKE '%KEYCHRON%'` = 1) |
| One keyword, several products | `Pro` three times, expecting ids 1, 3 and 4 | `Pro` returns ids 1, 3, 4: the assertion has to find the expected product anywhere in the list, not at a fixed position (`workflow.md` §6) |
| A second unique word | `Ultra`, `Keychron Q1` | Gives products 2 and 5 three rows each, like the others |

**One search label for two answer sizes.** The search label mixes two kinds of response: one product for 12 of the 15 rows, three products for the 3 `Pro` rows. If the `Pro` answer were much larger, its response time could differ, and the label's percentiles would mix two populations. Check in the plan review (student, 01/12/2026): during the smoke run, record the response size (bytes, `.jtl` column `bytes`) of `Pro` against the keywords that return one product. If the difference is not significant, keep one search label; otherwise give the `Pro` searches their own label. The student decides on the measured sizes. **Result (review, 01/12/2026, `load.md` §4.1):** `Pro` 827 bytes against 450–480 bytes; over 300 iterations `Pro` p95 2 ms (n = 60) against 3 ms (n = 239) for one-product keywords, so the larger answer is not slower. **Decision (student, 01/12/2026): one search label is kept.**

**Mix of requests.** The file is read in order and recycled, so each product gets the same share of the searches (3 rows of 15), and `Pro` is a fifth of the searches. EShop has no usage data that would give the real mix (ISTQB CT-PT §4.2.3: the mix comes from stakeholders or usage data), so the equal share is an **assumption**, stated in the report's limitations (`HW05_Report.md` §10, "Agent Skill demo – limitations"; student, 01/12/2026).

**Row count.** 15 rows = 5 products × 3 keywords, chosen for coverage (table above), not for the load. It does not have to match the number of threads: the rows are shared by all threads and hold no per-user state (`workflow.md` §3). To be confirmed in each scenario's parameters.

## 4. How the plan reads the file

CSV Data Set Config with the header row, *Sharing mode* = all threads, *Recycle on EOF* = true, *Stop thread on EOF* = false, *File encoding* = UTF-8: each iteration takes the next row; nothing needs one row per thread. The path is relative to the `.jmx` folder (`../../data/skill-demo/search.csv` from `test-plans/skill-demo/`).

## 5. Wrong inputs kept out of the file (for the plan review)

These inputs are used only in the review checks ("Assertions fail on wrong answers") on a scratch copy of the plan, never in the data file:

| Input | Answer on a fresh backend (01/12/2026) | Assertion it must fail |
| --- | --- | --- |
| Keyword `zzzz` | `200 []` | Search: expected product in the list |
| Product id `9999` | `200 {}` | Detail: `id` and `name` |
| Keyword `iPhone'` | `500` with an HTML body `<h1>Database Error</h1>…` (`server.js:144–149`) | Search (and the plan-wide status check) |

## 6. Check run

On a freshly started backend (PID checked by its working folder, stopped afterwards), 01/12/2026:

```bash
python3 -I scripts/check-search-csv.py data/skill-demo/search.csv
```

Result: all 15 rows OK (search 200 with the expected id in the list; detail 200 with the expected id and name); the three wrong inputs answered as in §5. This check uses Python, not JMeter; that JMeter sends the keywords correctly encoded is checked in the plan review (smoke run).
