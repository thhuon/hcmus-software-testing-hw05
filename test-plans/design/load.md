# Load test – design and review

<!-- Load testing ([SLIDE] p. 18): performance under the anticipated user load, to find bottlenecks before release. Test plan: test-plans/23120046_Load_20261129.jmx. Workflow: workflow.md. -->

## 1. Parameters

Proposed by the agent in the step "AI generates the Load plan" (29/11/2026); the student fills **Final value** in the Load review. No document gives an expected user count or a load target for EShop: the brief §6 Task 1 only asks for "realistic parameters", the SRS (`eshop-sut/README.md`) has no non-functional requirement, and the lecture defines load testing as the "anticipated user load" without a number ([SLIDE] p. 18). Every number below therefore comes from the approved workflow design (`workflow.md`), from the code, or is marked **agent judgement**.

Every parameter is a JMeter property, so the same plan runs the baseline and the official run without editing the file (`-Jthreads`, `-Jrampup`, `-Jduration`, `-Jloops`, `-Jthink_scale`).

| Parameter | AI proposal (proposed) | Final value | Justification (reason · source) |
| --- | --- | --- | --- |
| Threads (virtual users) | **50** | | Reason: the Load test has to stay below the load used by Stress and Spike, which share the same 100 accounts. 50 is half of the approved cap of 100 threads per plan, so Stress and Spike can go above it in threads and in think-time. · Source: the 100-thread cap in `workflow.md` §4 (approved); the choice of half is **agent judgement** |
| Ramp-up | **60 s** (one new user every 1.2 s) | | Reason: the users then start at different points of the workflow, not all with forgot-password in the same second, and the start does not create a burst that Load is not meant to measure. 60 s is about 2.5 times the mean think-time of one iteration (24.5 s). · Source: the JMeter User's Manual, Thread Group: the ramp-up should be "long enough to avoid too large a work-load at the start of a test"; 24.5 s is computed from `workflow.md` §2; the value 60 s is **agent judgement** |
| Duration | **360 s** = 60 s ramp-up + **300 s** steady load; loops unlimited until the end | | Reason: 300 s at about 14 req/s gives about 4 300 requests, or about 600 per request label, which is enough for p95 / p99 per label (p99 of 600 = the 6 slowest). The run is kept shorter than the soak, which is the separate 10–15 min endurance test. · Source: brief §6 Task 1 (soak "around 10–15 minutes"); the sample count is computed from the rows above; 300 s is **agent judgement** |
| Think-time | **`think_scale` = 1**: the base values of `workflow.md` §2 (3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s; Uniform Random Timer), 16–33 s per iteration, mean 24.5 s | | Reason: Load simulates real users at the expected load, so they keep the full think-time; Stress and Spike lower `think_scale` to raise the load without changing the workflow. · Source: `workflow.md` §2 (approved by the student 29/11/2026) |
| Pause between iterations (pacing) | **none** (after checkout the user starts again at forgot-password) | | Reason: every step already has its own think-time. Without an extra pause, the offered load can be computed from `workflow.md` §2 alone. · Source: **agent judgement** (`workflow.md` §2 leaves the pacing to each scenario) |
| Offered load (computed, not chosen) | **≈ 14 req/s** = 50 threads × 7 requests / 24.5 s | | Reason: the Throughput criterion compares this value with the measured load (≥ 95 %, so ≥ about 13.6 req/s). It is about 1 % of the ≈ 1 950 req/s the backend answered in the 4-thread probe, so the expected load should stay far from saturation. · Source: the formula in `workflow.md` §5 (approved); the probe in `workflow.md` §4 |
| Timeouts | connect **5 s**, response **30 s** | | Reason: a hung backend then gives an error, not a stuck thread. · Source: `workflow.md` §2 (approved) |
| Action after a sampler error | **Start Next Thread Loop** | | Reason: a missing code or token does not reach the next step, so one error does not turn into a chain of 401 / 403 errors. · Source: `workflow.md` §2–§3 (approved) |
| Accounts | rows 1–50 of `users.csv` (one fixed row per thread, `__CSVRead`); the setUp group registers all 100 rows | | Reason: rows = threads is enough (`workflow.md` §4). Registering all 100 keeps one setUp for the three plans and is not measured (label `00 setUp register`, filtered out of the HTML report). · Source: `workflow.md` §4 (approved) |
| Report view (listener) | **Summary Report** | | Reason: one row per request label with samples, average, min / max, error %, throughput and KB/s, which are the overall metrics of [SLIDE] p. 9–10 for the expected load. p95 / p99 come from the HTML dashboard (Statistics table). Aggregate Report (per-label percentiles) is kept for Stress and a time-based view for Spike, so no type is repeated. · Source: brief §6 Task 1 (three distinct report views); PLAN.md "AI generates the Load plan"; assigning the views to scenarios is **agent judgement** |
| Baseline (for the Performance criteria) | `-Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=20` | | Reason: this gives `p95_base` per label for the p95 criterion. It is run in the Load review, not as an official run. · Source: `workflow.md` §5 (approved: 1 thread, no think-time, 20 iterations) |

**Check of the generated plan (29/11/2026, not an official run, not committed):** on a freshly started backend, `-Jthreads=3 -Jrampup=0 -Jthink_scale=0 -Jloops=2` gave 142 samples and 0 errors: 100 accounts registered, and 6 iterations of the 7 steps all passed their assertions. The backend was stopped afterwards.

Commands of the official run (PLAN.md "Official Load run"): restart the backend, then

```bash
jmeter -n -t test-plans/23120046_Load_20261129.jmx \
  -l results/load/23120046_Load_20261129.jtl -e -o reports/load \
  -Jsummariser.interval=5 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```

## 2. Review of the AI-generated plan

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |

## 3. Run

| Item | Value |
| --- | --- |
| Start – end (ISO) | |
| Command | |
| `.jtl` | `results/load/` |
| HTML report | `reports/load/` |
| Screenshots | `evidence/load/` |
| Lockout reset | |
