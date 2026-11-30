# AI analysis of the raw `.jtl` of the read-heavy Load run (skill demo)

<!-- Step "AI analysis" of skill analyzing-performance-results. The AI's output, verbatim. Corrections never go into §2: they go into ai_analysis_review.md (step "Misreading hunt") with the correct value from the `.jtl`. Not Task 1. -->

## 1. Input given to the AI

| Item | Value |
| --- | --- |
| Tool, model | Claude Code (`claude-opus-5-5`), a **general-purpose subagent** started by the agent (student's decision, 01/12/2026), with no access to this conversation: its whole prompt is the text below. It runs inside the student's Claude Code session, so the session's project instructions (`CLAUDE.md`, which holds no statistic of this run) may be part of its system context – a limitation against a fully separate session. Its report says it "stayed inside the folder and did not load any skill" (not verified from its transcript) |
| Prompt sent – output received | 04:33:22 – 04:37:33, 01/12/2026 (UTC+7); `output/ai_analysis.md` written at 04:37:11 |
| Prompt (verbatim) | the folder path line + [ai_session/PROMPT.md](ai_session/PROMPT.md): "The folder is /tmp/claude-1000/…/scratchpad/ai-analysis" followed by the file's text unchanged |
| Context file given | [ai_session/CONTEXT.md](ai_session/CONTEXT.md), facts only: system, the two labels and endpoints, the iteration and its pauses, load profile, timeouts, run time and command, file formats. No computed statistic and no conclusion |
| Raw files given (full files, nothing truncated) | `results/23120046_ReadHeavy_Load_20261201.jtl` (556 KB) and `resources/resources.csv`, byte-identical to `results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl` and `evidence/skill-demo/resources.csv` (`cmp`) |
| Other files given | `test-plans/23120046_ReadHeavy_Load_20261201.jmx`, `data/search.csv`, `backend/{server.js,database.js,package.json}`, `hardware_spec.txt` |
| Not given on purpose | the HTML report, `analysis/skill-demo/stats/` (the script output), the scenario design files (they hold the student's readings and the verdict), the skills |
| How the AI worked | It wrote and ran two Python scripts in its `output/` folder: [ai_session/output/analyse.py](ai_session/output/analyse.py) → [analyse_output.txt](ai_session/output/analyse_output.txt), [correlate.py](ai_session/output/correlate.py) → [correlate_output.txt](ai_session/output/correlate_output.txt) (copied unchanged) |
| Output | `output/ai_analysis.md` of the subagent's folder, copied below **byte for byte** (sha256 `e368f183d1d8284e…`, 136 lines). Its final chat report was a shorter summary of the same file |

## 2. AI output (verbatim)

Everything below this line, to the end of the file, is the AI's text unchanged.

---

# AI analysis – Load run `23120046_ReadHeavy_Load_20261201`

Inputs: `results/23120046_ReadHeavy_Load_20261201.jtl` (3,669 rows), `resources/resources.csv` (365 rows, 1 row/s), `backend/server.js`, `backend/database.js`, the test plan and `data/search.csv`.
Scripts (standard-library Python, re-runnable from the `ai-analysis` folder):

- `output/analyse.py` → `output/analyse_output.txt`: per-label statistics, 5 s windows, slowest samples, per-URL breakdown, CPU / RSS summary.
- `output/correlate.py` → `output/correlate_output.txt`: response time joined with backend CPU per second, reconnects against idle gap, phase table. Run it with `TZ=Asia/Ho_Chi_Minh`, because the per-second table prints local times.

## 0. Data checks before computing anything

| Check | Result |
|---|---|
| Labels present | Only `01 Search products` (1,844 rows) and `02 Product detail` (1,825 rows). No setUp / tearDown / transaction-controller rows, so no rows were dropped |
| Status codes | All 3,669 rows `200 OK`, `success=true`, empty `failureMessage` |
| Threads | 50 distinct thread names, 62–86 samples per thread |
| Run span | First sample start 04:05:58.326, last sample end 04:11:46.200 (UTC+7) = **347.874 s**, close to the planned 350 s |
| Full load reached | First sample with `allThreads = 50` at 04:06:45.194, 46.9 s after the first sample (ramp-up 50 s) |
| Resource log | One PID (3394733) for the whole log. It covers 04:05:54–04:11:59, so it brackets the run. Logger jitter: one second is duplicated or skipped around 04:07:15–04:07:22 |
| 01 vs 02 count | 1,844 − 1,825 = 19 searches without a following detail. These are iterations cut off when the 350 s duration ended: exactly 19 of the 50 threads end on a search, during the pause before `02`. They are not failures |

## 1. p95, error rate and throughput

### 1.1 Results

**Whole run.** For each label the span runs from that label's first sample start to its last sample end. For the total it runs from 04:05:58.326 to 04:11:46.200.

| Label | Samples | Errors | Error rate | Mean | p90 | **p95** | p99 | Max | Span | **Throughput** | Received |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 Search products | 1,844 | 0 | **0.00 %** | 2.99 ms | 7 ms | **10 ms** | 15 ms | 67 ms | 347.779 s | **5.30 req/s** | 2.78 KB/s |
| 02 Product detail | 1,825 | 0 | **0.00 %** | 2.72 ms | 7 ms | **9 ms** | 13 ms | 70 ms | 345.677 s | **5.28 req/s** | 2.38 KB/s |
| **Total** | 3,669 | 0 | **0.00 %** | 2.85 ms | 7 ms | **9 ms** | 14 ms | 70 ms | 347.874 s | **10.55 req/s** | 5.14 KB/s |

**Steady state only**, from the first sample with 50 active threads (04:06:45.194) to the last sample end (04:11:46.200), a span of 301.006 s:

| Label | Samples | Error rate | Mean | p95 | p99 | Throughput |
|---|---|---|---|---|---|---|
| 01 Search products | 1,708 | 0.00 % | 3.06 ms | 10 ms | 15 ms | 5.67 req/s |
| 02 Product detail | 1,710 | 0.00 % | 2.79 ms | 9 ms | 13 ms | 5.68 req/s |
| Total | 3,418 | 0.00 % | 2.92 ms | 9 ms | 14 ms | 11.36 req/s |

### 1.2 How each number was computed

- **Rows:** every row of the `.jtl`. Since only the two labels are present, nothing was excluded. "Total" uses all rows of both labels together. It is not an average of the two label values.
- **Response time:** the `elapsed` column in ms. For a JMeter HTTP sample this is the time from just before the connection is opened or reused until the last byte of the response arrives, so it includes `Connect`. It is never the `Latency` column. Here `elapsed − Latency` is at most 1 ms, because the bodies are only 448–827 bytes.
- **Percentile method:** the values are sorted ascending and the percentile is taken with the Apache Commons Math *LEGACY* estimator: position = p/100 × (n + 1), with linear interpolation between neighbours. This is the estimator behind the JMeter HTML dashboard when `statistic_window=-1`, which keeps all samples. As a cross-check, the nearest-rank method (the smallest value with ≥ p % of the samples at or below it) gives the same p95 and p99 for every row: 10 / 9 / 9 ms and 15 / 13 / 14 ms. The averages (2.85 ms total) are **not** p95.
- **Error rate:** rows with `success = false` divided by all rows of the label, × 100 %. `success` already includes the assertion results (JSR223 "status 200", "keyword finds its expected product", "detail name = expected name"), so a `200 {}` with the wrong body would have been counted as an error. There were 0.
- **Throughput:** sample count ÷ span in seconds. The span runs from the earliest `timeStamp` of the rows to the latest `timeStamp + elapsed` of the same rows. Using the common run span (347.874 s) for both labels instead changes the second decimal only: 01 = 5.30 req/s, 02 = 5.25 req/s. It is reported in requests per second, not per minute.
- **5 s windows** (section 2) group samples by `timeStamp` (sample start), aligned to the first sample, with p95 computed by the same LEGACY method inside each window.
- **CPU:** `cpu_percent` from pidstat is in % of **one** core. On this 12-logical-CPU laptop, 100 % means one core fully busy, not the whole machine.

### 1.3 Is the throughput what the plan should produce?

The plan is a closed model: 50 users with think time. Mean think time is 5 s before 01 (uniform 2–8 s) plus 3.75 s before 02 (uniform 1.5–6 s), so one iteration is about 8.75 s + about 0.006 s of response time for 2 requests. That gives 50 × 2 / 8.756 s ≈ **11.42 req/s** expected at full load. The steady state measured **11.36 req/s**, which is 99.4 % of the model. The throughput is therefore set by the think time, not limited by the server. This run does **not** measure the backend's capacity.

## 2. Bottlenecks and their evidence

Summary: at 50 users / ≈ 11.4 req/s, the backend is **not saturated**. Backend CPU averaged 3.06 % of one core (max 29 %), there were 0 errors, and p95 stayed ≤ 10 ms. The items below are what limits or disturbs the response time at this load. They are not a capacity limit.

### 2.1 Response-time episodes that follow CPU time per request, not load (most likely the test host)

The 5 s window series (`analyse_output.txt`) shows four regimes, while the request rate stays flat at 9.4–13.4 req/s throughout:

| Phase (s after start) | Requests | Rate | Mean elapsed | Backend CPU | CPU time per request |
|---|---|---|---|---|---|
| 50–75 | 292 | 11.68 req/s | 1.65 ms | 1.96 % | 1.68 ms |
| 75–115 | 445 | 11.12 req/s | 2.59 ms | 2.95 % | 2.65 ms |
| **115–130** | 168 | 11.20 req/s | **7.33 ms** | 7.40 % | **6.61 ms** |
| 130–195 | 753 | 11.58 req/s | 2.39 ms | 2.83 % | 2.44 ms |
| 195–305 | 1,228 | 11.16 req/s | **1.40 ms** | 1.83 % | 1.64 ms |
| **305–348** | 498 | 11.58 req/s | **7.11 ms** | 8.42 % | **7.27 ms** |

(CPU time per request = CPU % × 10 ms ÷ req/s. pidstat has a 1 % resolution, so these values are approximate.)

Evidence:

- The Pearson correlation of the per-second mean elapsed with backend CPU is **r = 0.75** (344 s). With requests per second it is **r = 0.03**. Response time rose when **each request cost more CPU time** (1.6 ms → 7.3 ms), not when more requests arrived.
- The code path and data are the same in every phase: the same 13 keywords, 5 products, and 448–827 byte responses. Every keyword and every product id is affected equally (per-URL means 2.56–3.46 ms, `analyse_output.txt`). The same work taking about 4.4× more CPU time points to a slower CPU (frequency scaling or CPU contention), or to extra work inside the process such as garbage collection. A query or algorithm problem would not behave this way.
- Supporting context: JMeter (Java) runs on the same laptop as the backend. `hardware_spec.txt` shows frequency boost disabled, scaling at 60 %, and 3.0 GiB of 4.0 GiB swap in use when it was collected. The resource logger itself skipped or duplicated seconds at 04:07:15–04:07:22, which is a sign of host scheduling delays.
- I cannot prove which of these causes it was, because only the backend process was logged. System-wide CPU, CPU frequency and JMeter's own CPU were not recorded.

### 2.2 One process-wide stall at 04:11:33 (335 s): the 67–70 ms maxima

Five requests that started within 250 ms of each other (04:11:33.503–04:11:33.736), from five different threads and both labels, took 43–70 ms. Their latency was the same as their elapsed time, and connect was 0–8 ms. Backend CPU was 29 % in the seconds 04:11:26 and 04:11:34, the highest values of the run. Unrelated requests (`/api/products/1`, `?search=Tai+nghe`, `?search=B%C3%A0n+ph%C3%ADm`, `?search=Ultra`, `?search=Pro`) were all delayed together, so the Node.js event loop or the whole process was blocked for roughly 40–60 ms. The likely causes are a GC pause or a host scheduling stall, not a slow query. This one burst is why the 335–340 s window has p95 = 63.1 ms and why the max values are 67 / 70 ms. It does not move the run's p95.

### 2.3 Keep-alive connections are closed by the server after 5 s, shorter than the users' think time

`correlate_output.txt`, share of samples with `Connect > 0 ms` by idle gap on the same thread:

| Idle gap before the sample | Samples with a new connection |
|---|---|
| 1–5 s | 1 of 2,274 (0.04 %) |
| 5–6 s | 395 of 720 (54.9 %) |
| 6–8 s | 352 of 624 (56.4 %) |

There is a cliff at exactly 5 s. That matches Node.js' default `server.keepAliveTimeout` of 5,000 ms: `server.js` calls `app.listen(PORT, …)` and never changes it. The remaining ~45 % above 5 s probably also reconnected, but their connect time rounded down to 0 ms. Overall, 777 of 3,669 samples (21.2 %) opened a new TCP connection: 552 of 1,844 searches (29.9 %), which follow a 2–8 s pause, and 225 of 1,825 details (12.3 %), which follow a 1.5–6 s pause. Samples with a new connection averaged 4.38 ms, against 2.44 ms for reused ones, and their mean connect time was 1.34 ms. This is a small cost on localhost and would be larger over a real network.

### 2.4 Cold start

The first request of the run (04:05:58.326, `?search=iPhone`) took 24 ms, of which 17 ms was connect. The next requests took 2–3 ms. This is the usual first-connection and JIT warm-up after the restart. It has no effect on p95.

### 2.5 Memory: no problem visible in this run

The backend RSS was 69.1 MiB before the run and 80.1 MiB at 04:06:54 (end of ramp-up). It then grew slowly to 84.5 MiB at the end, a slope of 0.67 MiB/min over the 301 s steady state. VSZ stayed flat at about 1,311 MiB. Most of the growth is warm-up (heap growth, JIT, SQLite page cache). A 5-minute run is too short to call the remaining slope a leak or to rule one out. That needs a soak test.

### 2.6 Search vs detail

Search is marginally slower than detail: mean 2.99 ms vs 2.72 ms, p95 10 ms vs 9 ms. That is consistent with the SQL string being built and compiled on every request plus a `LIKE '%…%'` scan (section 4), but the difference is 1 ms at p95 and inside the noise of section 2.1. It is not a bottleneck at this data size (5 products).

## 3. Proposed thresholds for this endpoint group (agent judgement)

There is no requirement document or baseline result in the folder, so every value below is **agent judgement**, derived from this run. Each one should be confirmed against the project's requirements or the single-user baseline before it is used as a pass/fail rule.

| Metric (steady state, 50 users, think time as planned) | Threshold | Reason |
|---|---|---|
| p95 per label (01, 02) and total | **≤ 50 ms** | Measured 9–10 ms. On this shared laptop, single 5 s windows reached p95 = 23 ms (115–130 s) and 63.1 ms (the stall at 335 s). 50 ms is about 5× the measured value: it tolerates host noise but still catches a real regression, such as a slow query, a growing table scanned by `LIKE '%…%'`, or a blocking call on the event loop. If the product has an end-user API budget (for example 200 ms), the stricter value applies |
| p99 per label | ≤ 100 ms (secondary) | Measured 13–15 ms. A guard against stalls like 2.2 becoming frequent. Max is not used as a threshold because a single sample (70 ms) decides it |
| Error rate per label and total | **≤ 0.1 %**, and every 5xx / timeout investigated | Measured 0.00 % of 3,669. The endpoints are read-only with no login and no shared state, so no error is expected. 0.1 % allows at most about 1–2 failures per label in a run of this size, so one transient failure does not fail the run but a systematic one does |
| Throughput, total | **≥ 10.8 req/s** (≈ 95 % of the 11.42 req/s the think-time model gives) | Measured 11.36 req/s. In a closed model, throughput below the model means the requests got slower or iterations were aborted. It checks that the planned load was delivered. It is not a capacity claim |
| Throughput per label | ≥ 5.4 req/s each, and count(02) ÷ count(01) ≥ 0.98 | Measured 5.67 / 5.68 req/s and 1,825 ÷ 1,844 = 0.99. A lower ratio means searches failed to yield a product id, which aborts the iteration |
| Backend resources (informational) | CPU < 50 % of one core on average, RSS without a sustained upward trend | Measured 3.06 % mean, 29 % max. RSS 84.5 MiB, slope 0.67 MiB/min. These are not pass/fail at this load, but they give the headroom context for Stress and Soak runs |

## 4. Proposed backend optimisations

None of these is needed to meet the thresholds at the tested load. The backend uses about 3 % of one core. They are ordered by expected value for this read-heavy endpoint group.

| # | Proposal | Evidence | Expected effect |
|---|---|---|---|
| 1 | **Set `server.keepAliveTimeout` above the users' think time** (for example `const server = app.listen(...); server.keepAliveTimeout = 65000; server.headersTimeout = 66000;`) | Code: `app.listen(PORT, …)` at the end of `server.js` keeps Node's 5 s default. Results: reconnects jump from 0.04 % to about 55 % at an idle gap of 5 s (2.3). 21.2 % of requests reconnect, averaging 4.38 ms vs 2.44 ms | Removes most reconnects for search, which follows a 2–8 s pause, and for detail. That saves about 1–2 ms per affected request on localhost and more over a real network. If a reverse proxy sits in front, set the proxy's upstream keep-alive below this value |
| 2 | **Parameterise the search query and reuse one prepared statement**: `const searchStmt = db.prepare("SELECT id, name, price, imageUrl, category_id FROM products WHERE name LIKE ?")`, then `searchStmt.all(['%' + q + '%'], …)` | Code: `` const query = `SELECT * FROM products WHERE name LIKE '%${searchQuery}%'` `` builds a new SQL text per keyword. SQLite must parse and plan it on every request, and it is an SQL-injection hole: a `'` in the keyword returns HTTP 500 with the SQL error text as HTML. Results: search is 0.27 ms slower on average and 1 ms at p95 than detail, which uses `?` | Small latency gain now. Fixes the security defect and makes error responses JSON instead of an HTML page with `err.message` |
| 3 | **Cache the product catalogue in memory (or per-id / per-keyword responses with a short TTL), invalidated by `POST/PUT/DELETE /api/products` and the import route** | Code: every GET goes to SQLite (`db.all` / `db.get`), although the same 5 rows (`database.js` seed) and the same 13 keywords are requested about 3,669 times. Results: 100 % of the load is reads. Each request costs about 1.6 ms of CPU even in the quiet phase (2.1) | Takes SQLite off the hot path for this group and lowers CPU per request. That matters for the Stress run, where CPU per request sets the ceiling |
| 4 | **Bound and index the search**: add `LIMIT`/pagination, return only the list columns, and move to SQLite FTS5 (or at least a prefix search that an index on `name` can serve) if the catalogue grows | Code: `LIKE '%…%'` with a leading wildcard cannot use an index, so it is a full scan of `products`. There is no `LIMIT` and `SELECT *` returns `description` too. Results: not visible yet, because with 5 rows the per-keyword means are 2.56–3.46 ms and the largest response (`Pro`, 3 rows) is only 827 B | Keeps search time flat as the table grows. Without it, search time and response size grow linearly with the catalogue |
| 5 | **Handle `err` in `GET /api/products/:id` and the unfiltered `GET /api/products`** (return 500 JSON on `err`, 404 on a missing row) | Code: `db.get(..., (err, row) => { if (!row) return res.status(200).json({}); ...})` ignores `err`, so a database error or an unknown id becomes `200 {}`. The unfiltered list also ignores `err`. Results: this run had none, because the JSON assertion on `name` would have caught them | Not a speed gain. It makes failures under load visible as errors. Without it, a status-only check would report a 0 % error rate while users got empty products. (Also: `row.price` becomes a string for even ids, an API inconsistency that clients must work around) |
| 6 | **Measure the test environment, and separate it if possible**: log system-wide CPU (`mpstat`), CPU frequency and the JMeter process next to the backend, set the CPU governor to `performance`, close other workloads, or run JMeter on another machine | Results: response time follows CPU time per request (r = 0.75) and not load (r = 0.03). Two episodes at 115–130 s and 305–348 s were about 4.4× slower per request. There was a process-wide 40–60 ms stall at 335 s, and the logger skipped seconds | Not a backend change, but needed before the Stress and Spike runs. Otherwise a host slowdown can be mistaken for the backend's limit |
| 7 | (Optional) **Turn on Node GC tracing for the next run** (`node --trace-gc server.js`) | Results: the 2.2 stall hit all in-flight requests at once while RSS rose from 83.4 to 84.5 MiB around the same seconds (04:11:25–04:11:33) | Confirms or rules out GC as the cause of the 43–70 ms outliers before anyone tunes the heap |

Not proposed: response compression (bodies are 448–827 B, smaller than one TCP segment), and SQLite WAL or connection pooling (this group is read-only, and SQLite was never the limiting resource at about 3 % CPU).
