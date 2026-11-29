# Load test – design and review

<!-- Load testing ([SLIDE] p. 18): performance under the anticipated user load, to find bottlenecks before release. Test plan: test-plans/23120046_Load_20261129.jmx. Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value the AI put in the generated plan (step "AI generates the Load plan", 29/11/2026). *Final value* = the student's decision in the Load review. Where a source supports a value, the agent pre-fills it as **(proposed)**; where only an assumption exists, the cell says **student decides**. All values are JMeter properties (`-Jthreads`, `-Jrampup`, `-Jduration`, `-Jloops`, `-Jthink_scale`), so the plan file does not change between the baseline and the official run.

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Virtual users (threads) | 50 | **student decides** | **Assumption.** The number of users comes from usage data (ISTQB CT-PT §4.2.3; k6 load), and EShop has none: the brief, the SRS and the group README give no user count. The resulting load is stated in req/s (see "Offered load") |
| Test accounts | ≥ threads; `users.csv` has 100 rows, the threads use rows 1–50 | (proposed) ≥ threads, the 100 rows are enough | **SUT code:** `POST /api/forgot-password` keeps one reset code per account (`UPDATE users SET reset_token = ? WHERE id = ?`, `server.js` l. 74), so two threads on one account overwrite each other's code. **Measurement:** check run 50 threads → 50 different accounts (§4.1). Method: workflow.md §4 |
| Ramp-up | 60 s | (proposed) **50 s** | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 50 s. k6 load: 5–15 % of the total duration → 50 / 350 = 14.3 %. The AI's 60 s is 16.7 %, slightly above the k6 range |
| Steady state | 300 s | (proposed) 300 s | k6 load: "at least five times longer than the ramp-up" → ≥ 250 s with 50 s. 300 s gives ≈ 4 300 requests, ≈ 600 per label (computed from the offered load) |
| Duration (`-Jduration`) | 360 s | (proposed) **350 s** | Computed: the JMeter thread-group duration includes the ramp-up, so 50 s + 300 s |
| Loops | unlimited until the duration ends | (proposed) unlimited | Follows from a time-based steady state (k6 load) |
| Offered load (computed, not chosen) | ≈ 14.3 req/s | – | ISTQB CT-PT §4.2.5, "System throughput = [number of virtual users] / ([processing time] + [think time])"; Little's law. 50 users × 7 requests / (≈ 0.05 s + 24.5 s). Processing time from the check run (§4.1). Mean think-time from §1.2 |

### 1.2 Think-time and pacing

Think-time is applied before the request it belongs to (JMeter manual §3.9: Timers run before the Sampler; checked in §4.1). Method: workflow.md §4 "Realistic pace".

| Pause before | AI proposal (Uniform Random Timer) | Final value | Justification |
| --- | --- | --- | --- |
| 02 Reset password (user opens the reset code) | 3–6 s | **student decides** | **Assumption:** these are the agent's estimates. To source them (MS p&p ch. 13): time the step on the web UI 2–3 times and take the typical value t. The range is then t / 2 – 2 t. The AI ranges are only 2× wide (min – 2 × min), narrower than MS p&p's 4× (t / 2 – 2 t) |
| 03 Login | 1–3 s | **student decides** | Same as above |
| 04 Search products | 2–4 s | **student decides** | Same as above |
| 05 Product detail (user reads the result list) | 3–6 s | **student decides** | Same as above |
| 06 Add to cart (user reads the detail) | 3–6 s | **student decides** | Same as above |
| 07 Checkout (opens the cart, types the address) | 4–8 s | **student decides** | Same as above |
| Sum per iteration | 16–33 s, mean 24.5 s | – | Computed from the rows above |
| Distribution | uniform | (proposed) uniform | MS p&p ch. 13: uniform is one of the accepted models. Normal is "most accurate" without data (JMeter has a Gaussian Random Timer), but it is not required |
| `think_scale` (multiplier) | 1 | (proposed) 1 | ISTQB CT-PT §4.2.2: think time reflects "the timing of a real user", and Load is the average-load test (k6 load). Stress and Spike lower it |
| Pause between iterations (pacing) | none | **student decides** | **Assumption.** No source covers it. Without pacing, the offered load follows from the think-times alone |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | **student decides** | **Assumption:** the backend is local, so a connection takes milliseconds |
| Response timeout | 30 s | **student decides** | **Assumption:** a technical cut-off, so a hung request does not block a thread. NN/g response times: 10 s is the limit of the user's attention, so 10 s is the alternative. Either way, responses > 10 s are reported as user-visible failures in the analysis |
| Action after a sampler error | Start Next Thread Loop | (proposed) as is | Method: workflow.md §4 ("A failed step ends the iteration"), §5 |
| Report view (listener) | Summary Report | (proposed) as is | Brief §6 Task 1 (three distinct report views, Aggregate Report kept for Stress, a time-based view for Spike). JMeter best practices §16.7 (CLI run, CSV `.jtl`, listener loaded afterwards) |
| Report granularity, report folder | `-Jsummariser.interval=5`; empty `reports/load/` | (proposed) as is | JMeter dashboard §14.2.2 (granularity > 1 s), §14.3 (the folder "must be empty", or `-f`, JMeter CLI help) |

## 2. Pass criteria of the Load run

Method: workflow.md §6 (Load row). They are set before the official run.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Errors (failed assertions, all labels `01`–`07`) | 0 | (proposed) 0 | Course rule: group README §7.4 rates any error at the expected load `severity: high` |
| Refused logins (`03 Login` with 403) | 0 | (proposed) 0 | Part of the errors above. Method: workflow.md §5 point 2 |
| p95 per label | ≤ 2 × `p95_base` (§3) | **student decides** | p95 as the figure: Google SRE ch. 4 (percentiles, not the mean). With ≈ 600 samples per label, p99 rests on 6 values, so p95 is used. **The factor 2 is an assumption** (sources.md §3: no source). It is compared with the AI's thresholds in Task 2 |
| Throughput reached / offered | ≥ 95 % | **student decides** | Offered load: ISTQB CT-PT §4.2.5 (§1.1). **95 % is an assumption** |
| Backend CPU (`node`) | below 100 % of one core on average | (proposed) as is | Node.js event loop: JavaScript runs on one event-loop thread. SQLite I/O may use the worker pool, so the value can be slightly above 100 % |

## 3. Baseline (single user, measured before the official run)

Method: workflow.md §6 (Load row: "a single-user baseline measured on this machine"). It is a dry run: not an official run, not committed.

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Threads | 1 | (proposed) 1 | Definition of a single-user baseline (workflow.md §6) |
| Think-time | none (`-Jthink_scale=0`) | (proposed) none | Measures only the server time. Check run: 450 samples in 1 s with `think_scale=0` (§4.1) |
| Iterations | 20 | **student decides** | **Assumption.** With 20 samples per label, p95 is the 19th value, so it rests on 1–2 values. 100 iterations (≈ 700 requests, a few seconds) would give a steadier p95 |
| Command | `jmeter -n -t test-plans/23120046_Load_20261129.jmx -l <scratch>.jtl -Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=<iterations>` | | On a freshly started backend (workflow.md §4) |

**Result** (filled in after the baseline; values from the `.jtl`, labels `01`–`07`):

| Label | Samples | p95_base (ms) | Max (ms) |
| --- | ---: | ---: | ---: |
| 01 Forgot password | | | |
| 02 Reset password | | | |
| 03 Login | | | |
| 04 Search products | | | |
| 05 Product detail | | | |
| 06 Add to cart | | | |
| 07 Checkout | | | |

Run on: · backend started at: · command:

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

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| 1 | A locked account fails in every iteration until the lock expires (180 s in the code): one lockout becomes ≈ 7 failed iterations with real think-time, which inflates the error rate | (proposed) Endpoint characteristic: the lock outlives the iteration, and a password reset does not unlock it. The AI handled the lockout inside one iteration only | (proposed) If Controller after `03 Login`: on `LOCKED`, the thread waits until the lock has expired, then starts the next iteration | pending (student) |
| 2 | The `LOCKED` / `WRONG PASSWORD` names are hidden in the `.jtl`: the plan-wide "status 200" assertion runs first, and the CSV `.jtl` keeps only the first failure message | (proposed) Model limitation: the AI did not account for how JMeter stores assertion messages in CSV output | (proposed) Exclude `03 Login` from the plan-wide status assertion; its own assertion already checks 200 / 401 / 403 | pending (student) |
| 3 | Nothing detects a forgotten backend restart: duplicate registrations succeed (group issue #48) and old locks stay, so functional leftovers would look like performance errors | (proposed) Prompt quality: the restart was given as a manual step, not as something the plan must check | (proposed) setUp check: log in as `w6.user001` with its initial password. On a fresh database it succeeds; otherwise the test stops with "restart the backend" | pending (student) |
| 4 | Ramp-up 60 s is 16.7 % of the run, above the 5–15 % of k6 load; the JMeter manual's starting value is 50 s | (proposed) Prompt quality: the prompt asked for reasons, not for external sources | (proposed) 50 s, duration 350 s (§1.1) | pending (student) |

## 5. Official run

| Item | Value |
| --- | --- |
| Start – end (ISO) | |
| Command | `jmeter -n -t test-plans/23120046_Load_20261129.jmx -l results/load/23120046_Load_20261129.jtl -e -o reports/load -Jsummariser.interval=5 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` (+ the final `-J` values of §1) |
| `.jtl` | `results/load/` |
| HTML report | `reports/load/` |
| Screenshots | `evidence/load/` |
| Refused logins (403) | count; reset steps in `evidence/lockout/` only if > 0 (workflow.md §5) |
