# Load test – design and review

<!-- Load testing ([SLIDE] p. 18): performance under the anticipated user load, to find bottlenecks before release. Test plan: test-plans/23120046_Load_20261129.jmx. Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value the AI put in the generated plan (step "AI generates the Load plan", 29/11/2026). *Final value* = the value decided in the Load review (student, 30/11/2026). A value without an external source is marked **(assumption)** and is listed in the report's limitations. All values are JMeter properties (`-Jthreads`, `-Jrampup`, `-Jduration`, `-Jloops`, `-Jthink_scale`), so the plan file does not change between the baseline and the official run.

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Virtual users (threads) | 50 | **50 (assumption)** | **Assumption.** The number of users comes from usage data (ISTQB CT-PT §4.2.3; k6 load), and EShop has none: the brief, the SRS and the group README give no user count. The resulting load is stated in req/s (see "Offered load") |
| Test accounts | ≥ threads; `users.csv` has 100 rows, the threads use rows 1–50 | ≥ threads: the 100 rows are enough | **SUT code:** `POST /api/forgot-password` keeps one reset code per account (`UPDATE users SET reset_token = ? WHERE id = ?`, `server.js` l. 74), so two threads on one account overwrite each other's code. **Measurement:** check run 50 threads → 50 different accounts (§4.1). Method: workflow.md §4 |
| Ramp-up | 60 s | **50 s** | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 50 s. k6 load: 5–15 % of the total duration → 50 / 350 = 14.3 %. The AI's 60 s is 16.7 %, slightly above the k6 range |
| Steady state | 300 s | 300 s | k6 load: "at least five times longer than the ramp-up" → ≥ 250 s with 50 s. 300 s gives ≈ 4 300 requests, ≈ 600 per label (computed from the offered load) |
| Duration (`-Jduration`) | 360 s | **350 s** | Computed: the JMeter thread-group duration includes the ramp-up, so 50 s + 300 s |
| Loops | unlimited until the duration ends | unlimited | Follows from a time-based steady state (k6 load) |
| Offered load (computed, not chosen) | ≈ 14.3 req/s | – | ISTQB CT-PT §4.2.5, "System throughput = [number of virtual users] / ([processing time] + [think time])"; Little's law. 50 users × 7 requests / (≈ 0.05 s + 24.5 s). Processing time from the check run (§4.1). Mean think-time from §1.2 |

### 1.2 Think-time and pacing

Think-time is applied before the request it belongs to (JMeter manual §3.9: Timers run before the Sampler; checked in §4.1). Method: workflow.md §4 "Realistic pace".

| Pause before | AI proposal (Uniform Random Timer) | Final value | Justification |
| --- | --- | --- | --- |
| 02 Reset password (user opens the reset code) | 3–6 s | **3–6 s (assumption)** | **Assumption:** these are the agent's estimates, kept as proposed (student, 30/11/2026). To source them (MS p&p ch. 13): time the step on the web UI 2–3 times and take the typical value t. The range is then t / 2 – 2 t. The AI ranges are only 2× wide (min – 2 × min), narrower than MS p&p's 4× (t / 2 – 2 t) |
| 03 Login | 1–3 s | **1–3 s (assumption)** | Same as above |
| 04 Search products | 2–4 s | **2–4 s (assumption)** | Same as above |
| 05 Product detail (user reads the result list) | 3–6 s | **3–6 s (assumption)** | Same as above |
| 06 Add to cart (user reads the detail) | 3–6 s | **3–6 s (assumption)** | Same as above |
| 07 Checkout (opens the cart, types the address) | 4–8 s | **4–8 s (assumption)** | Same as above |
| Sum per iteration | 16–33 s, mean 24.5 s | – | Computed from the rows above |
| Distribution | uniform | uniform | MS p&p ch. 13: uniform is one of the accepted models. Normal is "most accurate" without data (JMeter has a Gaussian Random Timer), but it is not required |
| `think_scale` (multiplier) | 1 | 1 | ISTQB CT-PT §4.2.2: think time reflects "the timing of a real user", and Load is the average-load test (k6 load). Stress and Spike lower it |
| Pause between iterations (pacing) | none | **none** | Every step already has its own think-time (student, 30/11/2026). Without pacing, the offered load follows from the think-times alone |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | **5 s (assumption)** | **Assumption:** the backend is local, so a connection takes milliseconds |
| Response timeout | 30 s | **30 s (assumption)** | **Assumption:** a technical cut-off, so a hung request does not block a thread. Special response times are counted separately in the analysis when needed (student, 30/11/2026), e.g. responses > 10 s, the limit of the user's attention (NN/g response times) |
| Action after a sampler error | Start Next Thread Loop | as is | Method: workflow.md §4 ("A failed step ends the iteration"), §5 |
| Report view (listener) | Summary Report | as is | Brief §6 Task 1 (three distinct report views, Aggregate Report kept for Stress, a time-based view for Spike). JMeter best practices §16.7 (CLI run, CSV `.jtl`, listener loaded afterwards) |
| Console summary, report granularity, report folder | `-Jsummariser.interval=5`; dashboard granularity and `-f` missing (§4.2 row 7) | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`; no `-f`: `results/load/` and `reports/load/` are checked empty before the run | JMeter dashboard §14.2.2: the default granularity is 60 000 ms, which gives only ≈ 6 points over a 350 s run, and it "must be higher than 1 second". 5 s gives ≈ 70 points and matches the console summary (the value 5 s is an **assumption**). JMeter dashboard §14.3: the report folder "must be empty". `-f` (JMeter CLI help) would empty it, but it fails with this plan's listener (§4.1), so it is not used (student, 30/11/2026) |

## 2. Pass criteria of the Load run

Method: workflow.md §6 (Load row). They are set before the official run. The offered load (§1.1), the throughput reached and the backend CPU / memory are **recorded, not judged** (student, 30/11/2026): CPU is read against one core (Node.js event loop: JavaScript runs on one event-loop thread; SQLite I/O may use the worker pool, so the value can be slightly above 100 %).

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Errors (failed assertions, all labels `01`–`07`) | 0 | 0 | Course rule: group README §7.4 rates any error at the expected load `severity: high` |
| Refused logins (`03 Login` with 403) | 0 | 0, counted after every run | Part of the errors above. Method: workflow.md §5 point 2; the plan does not wait out a lock, it only counts the 403 logins (§4.2 row 1) |
| p95 per label | ≤ 2 × `p95_base` (§3) | **≤ 2 × `p95_base` (assumption)** | p95 as the figure: Google SRE ch. 4 (percentiles, not the mean). With ≈ 600 samples per label, p99 rests on 6 values, so p95 is used. **The factor 2 is an assumption** (sources.md §3: no source). It is compared with the AI's thresholds in Task 2 |

## 3. Baseline (single user, measured before the official run)

Method: workflow.md §6 (Load row: "a single-user baseline measured on this machine"). It is a dry run: not an official run, not committed.

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Threads | 1 | 1 | Definition of a single-user baseline (workflow.md §6) |
| Think-time | none (`-Jthink_scale=0`) | none | Measures only the server time. Check run: 450 samples in 1 s with `think_scale=0` (§4.1) |
| Iterations | 20 | **100 (assumption)** | **Assumption** (student, 30/11/2026): with 20 iterations p95 rests on only 1–2 samples per label; 100 iterations are steadier and take only a few seconds |
| Command | `-Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=20` (in the plan comment); `… -Jloops=<iterations>` here (§4.2 row 8) | `jmeter -n -t test-plans/23120046_Load_20261129.jmx -l <scratch>/load-baseline.jtl -e -o <scratch>/load-baseline-report -Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=100 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` | Same text in the plan comment (§4.2 row 8). On a freshly started backend (workflow.md §4). The HTML report gives p95 with the same method as the official run |

**Result** – baseline run by the student on **30/11/2026, 01:35:30 – 01:35:33 (+07)** (first and last sample in the `.jtl`), 1 thread, 100 iterations (§3), 0 errors. Values copied from the HTML report `scratch/baseline_load_report/index.html`, table *Statistics*, column *95th pct* (dry run, local only: `scratch/` is git-ignored):

| Label | Samples | p95_base (ms) | Max (ms) |
| --- | ---: | ---: | ---: |
| 01 Forgot password | 100 | 5.00 | 7 |
| 02 Reset password | 100 | 4.95 | 6 |
| 03 Login | 100 | 2.00 | 4 |
| 04 Search products | 100 | 2.00 | 3 |
| 05 Product detail | 100 | 2.00 | 2 |
| 06 Add to cart | 100 | 2.00 | 4 |
| 07 Checkout | 100 | 5.95 | 39 |
| Total | 700 | 4.00 | 39 |

The setUp check and the 100 registrations (labels `00 …`) are not in the table. This run replaces the agent's earlier dry run (30/11/2026 00:32, p95 3–7 ms per label).

## 4. Review of the AI-generated plan

### 4.1 Check runs (29/11/2026, scratch copies of the plan, fresh backend, not committed)

| Check | Result |
| --- | --- |
| Generated plan, 3 threads × 2 iterations, `think_scale=0` | 142 samples, 0 errors; 100 accounts registered |
| 50 threads, 1 iteration: one account per thread | 50 different e-mails (rows 1–50). Steps 1–3 use the same e-mail, and the reset password = the login password. 450 samples in 1 s, average 63 ms |
| `think_scale=1`: timer before its request | pause 3.5 s before `02` (range 3–6 s), 2.3 s before `03` (range 1–3 s) |
| Keyword with `'` (SQL error 500) | failed (status, content type, product id) |
| Keyword that returns another product | failed (`$[*].id` expected 2, found [1]) |
| Unknown product id (`200 {}`) | failed (`No results for path: $['id']`) |
| Reset-code regex `[0-9]{4}` | full match: JMeter uses `Matcher.matches()` (read from the 5.6.3 class), so 5 digits would fail |
| Locked account (2 wrong logins with `curl` beforehand) | failed and named `LOCKED (403)`, but see rows 1–2 of §4.2 |
| Re-run without restarting the backend | setUp registered 100 duplicate accounts without any error; the old lock was still active (see row 3 of §4.2) |
| **After the fixes (30/11/2026):** fresh backend, 3 threads × 2 iterations | 143 samples, 0 errors; `00 setUp check fresh database` answered 404 and passed |
| After the fixes: same backend again (not restarted) | the test stopped after 1 sample: `DATABASE NOT FRESH: the first test account already exists – restart the backend before the run`; the measured group did not start |
| `-f` with this plan (30/11/2026) | fails before the test starts: `Could not delete results file /…/week05`. `-f` deletes the file of **every** listener in the plan, and the Summary Report listener has an empty file name, which JMeter resolves to the working folder. With the listener disabled (scratch copy), `-f` works: the old `.jtl` and report folder were replaced |
| After the fixes: locked account (fresh-database check disabled in a scratch copy) | the `.jtl` row of `03 Login` keeps `LOCKED (403): account locked by the FR-02 lockout` as its failure message |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| 1 | A locked account fails in every iteration until the lock expires (180 s in the code): one lockout becomes ≈ 7 failed iterations with real think-time, which inflates the error rate | Endpoint characteristic: the lock outlives the iteration, and a password reset does not unlock it. The AI handled the lockout inside one iteration only | No change to the plan: count the `03 Login` rows with 403 after every run and report the count (§2); no wait for the lock to expire | Student, 30/11/2026 |
| 2 | The `LOCKED` / `WRONG PASSWORD` names are hidden in the `.jtl`: the plan-wide "status 200" assertion runs first, and the CSV `.jtl` keeps only the first failure message | Model limitation: the AI did not account for how JMeter stores assertion messages in CSV output | The plan-wide Response Assertion is replaced by a JSR223 assertion that checks status 200 on every step except `03 Login`, whose own assertion checks 200 / 401 / 403. Verified in §4.1 | Student, 30/11/2026 |
| 3 | Nothing detects a forgotten backend restart: duplicate registrations succeed (group issue #48) and old locks stay, so functional leftovers would look like performance errors | Prompt quality: the restart was given as a manual step, not as something the plan must check | setUp check before the registrations (Once Only Controller, label `00 setUp check fresh database`): forgot-password for the first test account must answer 404 (account not there yet). Any other answer stops the test with "DATABASE NOT FRESH … restart the backend". This replaces the proposed login check: it runs before the accounts exist and adds no wrong-password attempt. Verified in §4.1 | Student, 30/11/2026 (check agreed; mechanism by the agent) |
| 4 | Ramp-up 60 s is 16.7 % of the run, above the 5–15 % of k6 load; the JMeter manual's starting value is 50 s | Prompt quality: the prompt asked for reasons, not for external sources | Ramp-up 50 s, duration 350 s (plan defaults changed) | Student, 30/11/2026 |
| 5 | The think-time ranges have no source, and they are narrower than the MS p&p method: each range is min – 2 × min, while MS p&p takes t / 2 – 2 t around a typical value t measured on the site | Prompt quality: the prompt asked for reasons, not for sources. Model limitation: the AI wrote plausible ranges without measuring the steps | Ranges kept as proposed and marked **(assumption)** in §1.2, with the MS p&p method to source them | Student, 30/11/2026; cause: student, 01/12/2026 |
| 6 | The reason for 50 users contradicts the design: the AI chose half of the thread cap so that Stress and Spike could "go above it in threads", but the load is raised mainly with `think_scale`, not with more threads | Model limitation: the AI justified the number after choosing it and did not check the reason against the rest of the design | The headroom reason is dropped; 50 users is stated as an **assumption** (ISTQB CT-PT §4.2.3, k6 load: the number comes from usage data, which EShop has not) in §1.1 | Student, 30/11/2026; cause: student, 01/12/2026 |
| 7 | The run command misses `-f` (a second run fails because the `.jtl` and `reports/load/` already exist) and the dashboard granularity (default 60 s → ≈ 6 points per graph); the AI took `-Jsummariser.interval=5` for the report granularity, but it only sets the console summary | Model limitation: two similar JMeter settings confused; the AI did not run the command twice | `-Jjmeter.reportgenerator.overall_granularity=5000` added to the official command (§1.3, §5, plan comment). `-f` was added, then dropped: it fails with the plan's Summary Report listener (§4.1). Instead, `results/load/` and `reports/load/` are checked empty before the official run (it runs once) | Student, 30/11/2026; cause: student, 01/12/2026 |
| 8 | The baseline command in the plan comment (`-Jthreads=1 -Jthink_scale=0 -Jloops=20 -Jduration=3600`) differs from the one in `load.md` (`-Jrampup=0`, no `-Jduration`) | Model limitation: the AI wrote the same command twice in two files without checking them against each other | One command, the same text in the plan comment and in §3 (100 iterations, `-f`, HTML report for p95) | Student, 30/11/2026; cause: student, 01/12/2026 |

## 5. Official run

Run by the student, recorded for the demo video (brief §6 Task 1). It replaces a first official run at 02:06 the same night, discarded and deleted by the student because `htop` had been started on a stale PID and showed no backend process.

| Item | Value |
| --- | --- |
| Start – end (ISO) | 2026-11-30T02:49:10+07:00 – 2026-11-30T02:55:00+07:00 (first and last sample in the `.jtl`; JMeter "Starting standalone test @ 2026 Nov 30 02:49:09") |
| Before the run | Backend freshly started (PID 836074); `results/load/` and `reports/load/` empty (no `-f`, §4.2 row 7); `00 setUp check fresh database` answered 404 and passed |
| Command | `jmeter -n -t test-plans/23120046_Load_20261129.jmx -l results/load/23120046_Load_20261129.jtl -e -o reports/load -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` (the final values of §1 are the plan defaults; same text in the plan comment) |
| `.jtl` | `results/load/23120046_Load_20261129.jtl`: 4 756 rows (1 setUp check + 100 registrations + 4 655 measured), at most 50 active threads |
| HTML report | `reports/load/` (generated at the end of the run, measured labels `01`–`07` only) |
| Screenshots | `evidence/load/official_run_jmeter_htop.png` (JMeter CLI + `htop` on the backend `node server.js`, 02:49:46, ramp-up at 30 threads) · `evidence/load/summary_report.png` (the `.jtl` loaded into the Summary Report listener, the Load report view: 4 756 samples, Error 0.00 %, 13.6/sec incl. setUp) · `evidence/load/baseline_report_statistics.png` (HTML report of the baseline, §3) |
| Refused logins (403) | **0** (`03 Login` rows with response code 403 in the `.jtl`); no reset steps needed (workflow.md §5) |

**Result** against the criteria of §2 – values from `reports/load/statistics.json` (the HTML report, *Statistics* table):

| Label | Samples | Errors | p95 (ms) | Limit 2 × `p95_base` (ms) | Max (ms) | Throughput (req/s) | Met |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 01 Forgot password | 689 | 0 | 5 | 10.0 | 16 | 1.97 | yes |
| 02 Reset password | 679 | 0 | 5 | 9.9 | 15 | 1.96 | yes |
| 03 Login | 672 | 0 | 2 | 4.0 | 7 | 1.95 | yes |
| 04 Search products | 665 | 0 | 2 | 4.0 | 11 | 1.95 | yes |
| 05 Product detail | 659 | 0 | 2 | 4.0 | 5 | 1.96 | yes |
| 06 Add to cart | 652 | 0 | 2 | 4.0 | 11 | 1.96 | yes |
| 07 Checkout | 639 | 0 | 6 | 11.9 | 34 | 1.95 | yes |
| Total | 4 655 | 0 | 5 | – | 34 | 13.30 | – |

- **Errors 0, refused logins 0, every p95 within 2 × `p95_base`: the Load run passes** (student, 30/11/2026: "tôi đồng ý với các đề xuất của bạn").
- Recorded, not judged (§2): throughput reached 13.30 req/s against the ≈ 14.3 req/s offered load of §1.1 (the ramp-up and the end of the run lower the average); backend `node` process in `htop` at 02:49:46 (30 threads): CPU 1.3 %, RES ≈ 69 MB.
