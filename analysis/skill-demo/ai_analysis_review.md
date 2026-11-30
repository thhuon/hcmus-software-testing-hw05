# Review of the AI analysis – read-heavy Load run (skill demo)

<!-- Step "Misreading hunt" of skill analyzing-performance-results. Every number and claim of analysis/skill-demo/ai_analysis.md §2 checked against values computed from the raw files. Not Task 1. The AI output itself is never edited. "Why" and every verdict decided by the student on 2026-12-01 ("đồng ý các đề xuất"). -->

**Checked against:** `results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl` and `evidence/skill-demo/resources.csv` (the files the AI got, byte-identical), with

```bash
TZ=Asia/Ho_Chi_Minh python3 -I analysis/skill-demo/review_checks.py
python3 -I skills/analyzing-performance-results/scripts/jtl_stats.py results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl   # analysis/skill-demo/stats/load.md
```

`review_checks.py` (agent, 01/12/2026) recomputes each figure the AI gives from the raw files with the standard library only (Commons Math LEGACY percentiles, the dashboard's method; it does not reuse the AI's scripts). Extra facts measured for this review: response sizes on a freshly started backend (01/12/2026 04:42, `curl -s -o /dev/null -w '%{size_download} %{size_header}'`), the Node.js version and its default `keepAliveTimeout` (`node -e "console.log(require('http').createServer().keepAliveTimeout)"` → 5000 on v22.22.1).

## 1. Misreadings

| # | AI statement (verbatim, location in `ai_analysis.md` §2) | Correct value (from the raw files: value, unit, command) | Why the AI was wrong (student, 2026-12-01) |
| ---: | --- | --- | --- |
| 1 | "Here `elapsed − Latency` is at most 1 ms, because the bodies are only 448–827 bytes." (§1.2); "response compression (bodies are 448–827 B, smaller than one TCP segment)" (§4, last paragraph); "the largest response (`Pro`, 3 rows) is only 827 B" (§4 row 4) | The `.jtl` column `bytes` is the **whole response, headers included**, not the body: 448–827 B is the range of that column (`review_checks.py`, "fields"). Measured with `curl`: body 180 B (`/api/products/3`), 183 B (`/1`), 182 B (`?search=MacBook`), **558 B** (`?search=Pro`); headers 268–269 B. `elapsed − Latency` ≤ 1 ms is correct | Model limitation (unit / field): JMeter's `bytes` field read as the body size. The conclusions that use it (no compression, `Pro` is the largest answer) still hold, because the bodies are even smaller |
| 2 | "Logger jitter: one second is duplicated or skipped around 04:07:15–04:07:22" (§0); "The resource logger itself skipped or duplicated seconds at 04:07:15–04:07:22, which is a sign of host scheduling delays." (§2.1) | Two seconds duplicated (04:07:17, 04:07:22) and three missing (04:07:16, 04:07:21, 04:07:23). They fall at 78–85 s, inside the AI's own **fast** phase 75–115 s (mean 2.59 ms), not in a slow episode (115–130 s, 305–348 s) | Model limitation: miscounted, and used as support for the slow episodes although it happened outside them. Duplicated / missing seconds can also come from the logging loop itself (`date` taken when each `pidstat` line is read, `scripts/monitor-backend.sh:19–23`) |
| 3 | "the 2.2 stall hit all in-flight requests at once while RSS rose from 83.4 to 84.5 MiB around the same seconds (04:11:25–04:11:33)" (§4 row 7) | RSS rose once, between the rows 04:11:25 (83.4 MiB) and 04:11:26 (84.5 MiB), and then stayed at 84.5 MiB through 04:11:34. The stall started at 04:11:33.503, **7 s later**, with no RSS change around it | Model limitation: a coincidence claimed that the per-second data does not show; it is the only evidence given for the GC link |
| 4 | "80.1 MiB at 04:06:54 (end of ramp-up)" (§2.5) | 80.14 MiB is the value at 04:06:54, but the ramp-up ended at **04:06:45.194** (first sample with 50 threads), as the AI itself writes in §0 and §1.1 | Model limitation: inconsistent with its own definition of the steady state (minor; the RSS figures are right) |
| 5 | "the same 5 rows (`database.js` seed) and the same 13 keywords are requested about 3,669 times" (§4 row 3) | 3 669 is all requests; the 13 keywords are searched **1 844** times, and the 5 products are read 1 825 times by `02` (plus 1 844 searches that read the table) | Model limitation: two counts merged into one sentence (minor) |

### 1.1 Kinds of misreading looked for (skill check table)

| Kind | Result |
| --- | --- |
| Average vs percentile | Not found: the AI's p95 (10 / 9 / 9 ms) differs from its mean (2.99 / 2.72 / 2.85 ms) and equals the script's p95 |
| Label vs total | Not found: each label row and the Total row match the script's rows |
| setUp rows counted | N/A: the plan has no setUp samplers; the AI checked this itself (§0) |
| Time span | Not found: both spans are stated (whole run 347.874 s, steady state 301.006 s) and give the script's values |
| Units and fields | **Found**: row 1 (`bytes` read as the body size). `elapsed` (not `Latency` / `Connect`), ms and KB/s are used correctly |
| Users vs samples | Not found: 50 threads from the thread names and `allThreads`, not from sample counts |
| Claimed trend | **Found**: rows 2 and 3 (evidence that does not show what it is used for). The slow episodes, the stall and the keep-alive cliff are shown by the per-window and per-second data (§2) |

## 2. Checked and correct

Every other number of the AI output matches the raw files (`review_checks.py` and `jtl_stats.py`):

| AI section | What was checked | Result |
| --- | --- | --- |
| §0 | 1 844 / 1 825 rows; all `200`, `success=true`; 50 threads with 62–86 samples; first start 04:05:58.326, last end 04:11:46.200, span 347.874 s; first sample with 50 threads at 04:06:45.194 (46.9 s); 365 resource rows 04:05:54–04:11:59, one PID; 19 threads end on a search | Correct |
| §1.1 whole run | mean, p90, p95, p99, max, span, throughput, KB/s per label and Total | Correct; equal to `jtl_stats.py` and the dashboard (`statistics.json`) |
| §1.1 steady state | 1 708 / 1 710 / 3 418 samples, mean 3.06 / 2.79 / 2.92 ms, p95 10 / 9 / 9 ms, p99 15 / 13 / 14 ms, 5.67 / 5.68 / 11.36 req/s over 301.006 s | Correct. The span is stated, so the two throughput values (10.55 whole run, 11.36 steady state) are not mixed up |
| §1.2 | `elapsed` used, not `Latency`; LEGACY percentiles (Commons Math default, the dashboard's method) and nearest-rank give the same p95 / p99; common-span throughput 5.30 / 5.25 req/s; CPU in % of one core | Correct |
| §1.3 | model 50 × 2 / 8.756 s = 11.42 req/s; 11.36 = 99.4 % | Correct (ISTQB CT-PT §4.2.5 formula; load.md §1.1 gives 11.4 req/s the same way) |
| §2 summary | CPU mean 3.06 %, max 29 % | Correct within rounding: 3.07 % over the run span in `stats/load.md` (the AI does not say which rows it averaged); max 29.0 % at 04:11:26 and 04:11:34 |
| §2.1 | phase table (requests, rate, mean elapsed, CPU, CPU per request) for all six phases; 5 s rate 9.4–13.4 req/s; 4.4× | Correct to the last digit |
| §2.1 | r = 0.75 (elapsed vs CPU), r = 0.03 (vs req/s) | Correct with the right alignment, which the AI does not state: pairing each second's requests with the `pidstat` row printed at the end of that second gives 0.75; pairing with the row of the same timestamp gives 0.58; vs req/s 0.02–0.03 |
| §2.2 | 5 requests 04:11:33.503–.736, 5 threads, both labels, 43–70 ms, latency = elapsed, connect 0–8 ms; window 335–340 s p95 63.1 ms; URLs listed | Correct |
| §2.3 | 1 / 2 274, 395 / 720, 352 / 624 new connections by idle gap; 777 (21.2 %), 552 searches, 225 details; 4.38 vs 2.44 ms; connect 1.34 ms; `app.listen` without `keepAliveTimeout` (`server.js:570`); Node default 5 000 ms (v22.22.1) | Correct. "The remaining ~45 % above 5 s probably also reconnected" is a guess the `.jtl` cannot confirm (connect time is in whole ms) |
| §2.4 | first request 24 ms, connect 17 ms, next ones 2–3 ms | Correct |
| §2.5 | 69.1 MiB first row, 84.5 MiB end, 0.67 MiB/min steady state, VSZ ≈ 1 302–1 312 MiB | Correct (except the ramp-up end, row 4) |
| §2.1 context | "frequency boost disabled, scaling at 60 %, and 3.0 GiB of 4.0 GiB swap in use" | Correct (`evidence/hardware/hardware_spec.txt:34`, `:35`, `:73`) |
| §3 | 23 ms (115–130 s) and 63.1 ms windows; 1 825 / 1 844 = 0.99 | Correct |

## 3. Thresholds suggested by the AI

The project's pass criteria for this run (`test-plans/skill-demo/design/load.md` §2): 0 errors; p95 ≤ max(2 × `p95_base`, `p95_base` + 5 ms) = 8.00 / 7.95 ms, with `p95_base` 3.00 / 2.95 ms (single-user baseline). The AI did not get the baseline (on purpose: no design file was given).

| Threshold (metric, value) | Verdict (student, 2026-12-01) | Reason |
| --- | --- | --- |
| p95 per label and total ≤ 50 ms | Too loose – not adopted | 50 ms is ≈ 17 × the single-user `p95_base` (3 ms): a 10× slowdown of these endpoints would still pass, and the 5 windows at 7.45–15.4 ms that failed the project criterion are invisible to it. The AI set it from this noisy run (5 × the measured value) because it had no baseline |
| p99 per label ≤ 100 ms (secondary) | Useful as a recorded value | Consistent with NN/g response times (0.1 s "feels instantaneous"); the run's p99 is 13–15 ms and max 70 ms, so it only catches stalls far larger than the one observed |
| Error rate ≤ 0.1 %, every 5xx / timeout investigated | Too loose – not adopted | The course rule is 0 errors at the expected load (group README §7.4). Here an error is a wrong answer (wrong product, `200 {}`, SQL error 500), not a slow one: 1–2 allowed failures per label would accept a functional defect |
| Total throughput ≥ 10.8 req/s (≈ 95 % of the 11.42 req/s model) | Useful, with its span | It checks that the planned load was delivered. Its span must be stated: the steady state gives 11.36 req/s (passes), the whole run including the ramp-up gives 10.55 req/s (would fail) |
| ≥ 5.4 req/s per label and count(02) / count(01) ≥ 0.98 | Useful as a recorded check | 5.67 / 5.68 req/s and 0.99 here; the ratio also falls when the run ends in the middle of iterations (19 of 50 threads here), so it is a sanity check, not a pass rule |
| CPU < 50 % of one core on average, RSS without a sustained trend (informational) | Agrees with the project | `load.md` §2 records CPU and memory without judging them |

## 4. Optimisation check

N/A – not part of the skill demo (CLAUDE.md "Skill demo": "No optimisation check").

## 5. Summary (decided by the student, 2026-12-01)

Of the AI's figures, **5 statements are wrong or claim more than the data shows** (§1), all classed as model limitations: one field misread (`bytes` taken for the body size), two pieces of evidence that do not support the claim they are used for (the logger jitter and the RSS step), and two minor inconsistencies. **Every computed statistic is correct** (§2): the AI stated its rows, span and percentile method, and its values match the dashboard. Its two main thresholds (p95 ≤ 50 ms, errors ≤ 0.1 %) are too loose for this group (§3).
