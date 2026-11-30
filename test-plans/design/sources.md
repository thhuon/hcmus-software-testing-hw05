# External sources for the performance-test parameters

<!-- Why this file: the design files (workflow.md, load.md, stress.md, spike.md) record decisions; they are not evidence. Every parameter is checked here against an external, citable source (tool documentation, ISTQB syllabus, vendor test guides, books), against the SUT code, or against a measurement. Where no source gives the value, the row says so and the value stays an assumption. Quotes are verbatim and short; pages were read on 29/11/2026. -->

## 1. Sources

| Short name used below | Source | Link |
| --- | --- | --- |
| ISTQB CT-PT | ISTQB, *Certified Tester Foundation Level Syllabus – Performance Testing*, version 2018 (9 Dec 2018) | <https://www.istqb.org/wp-content/uploads/2024/11/ISTQB-CT-PT_Syllabus_v1.0_2018.pdf> |
| JMeter manual §3 | Apache JMeter User's Manual, ch. 3 "Elements of a Test Plan" (§3.1 Thread Group, §3.9 Execution order, §3.10 Scoping Rules) | <https://jmeter.apache.org/usermanual/test_plan.html> |
| JMeter best practices | Apache JMeter User's Manual, ch. 16 "Best Practices" (§16.2, §16.7) | <https://jmeter.apache.org/usermanual/best-practices.html> |
| JMeter dashboard | Apache JMeter User's Manual, ch. 14 "Generating Report Dashboard" (§14.2.2, §14.3) | <https://jmeter.apache.org/usermanual/generating-dashboard.html> |
| JMeter CLI help | `jmeter -?` of JMeter 5.6.3 on the test machine | local |
| k6 load | Grafana k6 docs, "Average-load testing" | <https://grafana.com/docs/k6/latest/testing-guides/test-types/load-testing/> |
| k6 stress | Grafana k6 docs, "Stress testing" | <https://grafana.com/docs/k6/latest/testing-guides/test-types/stress-testing/> |
| k6 spike | Grafana k6 docs, "Spike testing" | <https://grafana.com/docs/k6/latest/testing-guides/test-types/spike-testing/> |
| k6 soak | Grafana k6 docs, "Soak testing" | <https://grafana.com/docs/k6/latest/testing-guides/test-types/soak-testing/> |
| MS p&p ch. 13 | Microsoft patterns & practices, *Performance Testing Guidance for Web Applications* (2007), ch. 13 "Determining Individual User Data and Variances" | <https://learn.microsoft.com/en-us/previous-versions/msp-n-p/bb924368(v=pandp.10)> |
| Google SRE ch. 4 | Beyer et al., *Site Reliability Engineering* (O'Reilly / Google), ch. 4 "Service Level Objectives" | <https://sre.google/sre-book/service-level-objectives/> |
| NN/g response times | Nielsen, "Response Times: The 3 Important Limits", Nielsen Norman Group | <https://www.nngroup.com/articles/response-times-3-important-limits/> |
| Node.js event loop | Node.js docs, "Don't Block the Event Loop (or the Worker Pool)" | <https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop> |
| Little's law | "Little's law", Wikipedia (L = λW) | <https://en.wikipedia.org/wiki/Little%27s_law> |

## 2. What the sources say

| Topic | Source | Verbatim (short) |
| --- | --- | --- |
| Number of users comes from usage data | ISTQB CT-PT §4.2.3 (p. 40) | "Estimated numbers of users for each role/task per unit of time over a given time period." – gathered from stakeholders, specifications, usage data of similar applications, monitoring of users |
| Number of users | k6 load | "Know the specific number of users and the typical throughput per process in the system." – "look through APMs or analytic tools" |
| Users alone are not the load | ISTQB CT-PT §4.2.5 (p. 44) | "the number of users is not a good measure of load" (without operational profiles) |
| Throughput formula | ISTQB CT-PT §4.2.5 (p. 44) | "System throughput = [number of virtual users] / ([processing time] + [think time])" |
| Same relation | Little's law | L = λW: average number in the system = arrival rate × time in the system |
| Think time | ISTQB CT-PT §4.2.2 (p. 39) | "Simulated transactions can include think time to better reflect the timing of a real user taking an action" |
| Think time without production data | MS p&p ch. 13, "Step 1 – Determine User Delays" | "Time yourself using the site, or by performing similar actions on a similar site." (biased, "a reasonable place to start") |
| Think-time range | MS p&p ch. 13, "Step 2 – Apply Delay Ranges" | minimum "Half of the value that you determined was “typical.”", maximum "Double the value that you determined was “typical.”" |
| Delays must vary | MS p&p ch. 13 | "every user spends exactly the same amount of time on each page is simply not realistic" |
| Distribution | MS p&p ch. 13 | uniform: "random numbers that are evenly distributed between the upper and lower bounds"; normal "generally considered to be the most accurate" |
| Ramp-up length | JMeter manual §3.1 | "Start with Ramp-up = number of threads and adjust up or down as needed." |
| Ramp-up share | k6 load | "This period usually lasts between 5% and 15% of the total test duration." |
| Steady-state length | k6 load | "Aim for an average duration at least five times longer than the ramp-up" |
| Load profile shapes | ISTQB CT-PT §4.2.4 (p. 42) | ramp-ups ("add one virtual user per minute"), ramp-downs, steps ("add 100 virtual users every five minutes") |
| Stress level | k6 stress | "Load should be higher than what the system experiences on average." – "there's no fixed percentage"; "Only run stress tests after running average-load tests." |
| Spike shape | k6 spike | "increases to extremely high loads in a very short or non-existent ramp-up time"; "no plateau period or is very brief" |
| Spike recovery | ISTQB CT-PT §1.2 (p. 12) | spike testing checks the response to "sudden bursts of peak loads and return afterwards to a steady state" |
| Soak duration | k6 soak | "Some typical values are 3, 4, 8, 12, 24, and 48 to 72 hours." |
| Percentiles, not averages | Google SRE ch. 4 | "We generally prefer to work with percentiles rather than the mean"; "A simple average can obscure these tail latencies" |
| User-perceived limits | NN/g response times | 0.1 s instantaneous, 1 s flow of thought, "10 seconds is about the limit for keeping the user's attention focused" |
| Node.js threads | Node.js event loop | "Node.js runs JavaScript code in the Event Loop (initialization and callbacks), and offers a Worker Pool" |
| Run in CLI mode | JMeter best practices §16.7 | "Use CLI mode: jmeter -n -t test.jmx -l test.jtl"; "Use as few Listeners as possible"; "Use CSV output rather than XML" |
| Scoping | JMeter manual §3.10 | "If its parent is a request, then it is applied to that request." |
| Execution order | JMeter manual §3.9 | Configuration elements → Pre-Processors → Timers → Sampler → Post-Processors → Assertions → Listeners |
| Report granularity | JMeter dashboard §14.2.2 | default 60000 ms; "Granularity must be higher than 1 second (1000) otherwise throughput graphs will be incorrect" |
| Report folder | JMeter dashboard §14.3 | the output directory "must be empty"; `-f, --forceDeleteResultFile` in JMeter CLI help |

## 3. Load plan parameters checked against the sources

| Parameter (Load) | Value | External check | Verdict |
| --- | --- | --- | --- |
| Virtual users | 50 | ISTQB CT-PT §4.2.3 and k6 load: the number comes from stakeholders / usage data. EShop has none (brief, SRS and group README give no user count) | **Assumption** – no source can give it; state it as such in the report. Its effect is checked with the throughput formula below |
| Offered load | ≈ 14.3 req/s = 50 × 7 / (≈ 0.05 s + 24.5 s) | ISTQB CT-PT §4.2.5 formula; Little's law | **Supported** (formula); report the load as req/s, not only as users (ISTQB: users alone are not the load) |
| Ramp-up | 60 s | JMeter §3.1: start with ramp-up = threads → 50 s. k6 load: 5–15 % of the total → 60 / 360 = 16.7 %, slightly above | **Close to the sources**; 50 s would meet both (50 / 350 = 14.3 %) |
| Steady state | 300 s | k6 load: ≥ 5 × ramp-up → ≥ 300 s with a 60 s ramp-up (≥ 250 s with 50 s) | **Supported** (minimum) |
| Think-time ranges | 3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s (uniform) | MS p&p ch. 13: time yourself, then range = half to double the typical value; uniform is an accepted distribution | **Not sourced yet**: the values are the agent's estimates. To source them: time the W6 steps yourself on the web UI (2–3 times), take the typical value t per step, range t / 2 – 2 t |
| Uniform Random Timer | uniform | MS p&p ch. 13 (uniform is one of the four models; normal is "most accurate" when data is missing; JMeter also has a Gaussian Random Timer) | **Supported**; normal would be more realistic, not required |
| Response timeout | 30 s | NN/g: users lose attention after 10 s. No source gives 30 s | **Assumption** (technical cut-off so a hung request does not block a thread). Responses > 10 s can be reported as user-visible failures in the analysis |
| Connect timeout | 5 s | none | **Assumption** (local backend, a connection takes ms) |
| p95 as the main latency figure | p95 per label | Google SRE ch. 4 (percentiles, not the mean) | **Supported** (percentile); the choice of 95 over 99 is a judgement: with ≈ 600 samples per label, p99 rests on 6 values |
| CPU limit = one core | 100 % of one core | Node.js event loop: JavaScript runs on the event loop, expensive I/O on a worker pool | **Supported** for the JavaScript work (SQLite I/O may use the worker pool, so CPU can slightly exceed 100 %) |
| CLI run, CSV `.jtl`, listener loaded afterwards | – | JMeter best practices §16.7 | **Supported** |
| Assertion and timer placement | per sampler | JMeter manual §3.9, §3.10 | **Supported** (and checked by dry runs) |
| Granularity 5 s; empty report folder | – | JMeter dashboard §14.2.2 (> 1 s) / §14.3 (folder "must be empty"). `-f` (JMeter CLI help) is not used: it fails when a listener of the plan has an empty file name (load.md §4.1) | **Supported** (> 1 s; the value 5 s is a choice) |
| Tolerances × 2 (p95 vs baseline; spike recovery: p95 per 5 s window vs the pre-burst p95, spike.md decision 3, replacing the earlier × 1.2) | – | none | **Assumption** – reviewed against the AI's proposed thresholds in Task 2 |
| Test accounts | ≥ threads (one account per thread) | SUT code: `POST /api/forgot-password` keeps one reset code per account (`server.js` l. 74), so two threads on one account overwrite each other's code; measured: 50 threads → 50 different accounts (load.md §4.1) | **Supported** (code + measurement) |
| `think_scale` (Load) | 1 (full think-time) | ISTQB CT-PT §4.2.2 (think time reflects a real user); k6 load (average load) | **Supported** |
| Pause between iterations (Load) | none | none | **Assumption** |
| Baseline iterations | 20 | none; with 20 samples per label p95 rests on 1–2 values | **Assumption** – 100 iterations would give a steadier p95 |
| Soak 10–15 min | – | k6 soak: typical soaks last hours; the brief §6 Task 1 asks for "around 10–15 minutes" | **Set by the brief**; report the short duration as a limitation |
| 0 errors at the expected load | – | group README §7.4 (any error at the expected load is `severity: high`) | **Course rule**, not an external source |


### Stress plan parameters checked against the sources

| Parameter (Stress) | Value | External check | Verdict |
| --- | --- | --- | --- |
| Load profile | staircase of 5 core Thread Groups run in parallel (`serialize_threadgroups` = false) | ISTQB CT-PT §4.2.4 (steps); k6 stress (above the average load, only after average-load tests) | **Supported** (shape) |
| Threads per step × steps | 20 × 5 = 100 | none; the maximum is set by the 100 test accounts (SUT code `server.js` l. 74; JMeter Functions, `__CSVRead`: "each thread will access a different row from all other threads … [Unless there are more threads than there are rows in the array.]") | **Assumption** (20, 5); maximum **supported** (code + data) |
| `think_scale` | 0.02 | ISTQB CT-PT §4.2.5 formula, with the capacity measured by the probe (stress.md §1.0); k6 stress: "there's no fixed percentage" | **Computed from a measurement**; the value itself an assumption |
| Ramp-up per step | 20 s | JMeter manual §3.1 (ramp-up = threads) | **Supported** |
| Hold per step | 60 s | none (k6 load's ≥ 5 × ramp-up would give 100 s) | **Assumption** |
| Saturation threshold | throughput < 90 % of the offered load | none | **Assumption** |
| Maximum stable load floor | p95 ≤ max(2 × `p95_base`, 100 ms) | NN/g response times (0.1 s feels instantaneous); the factor 2 has no source | 100 ms **supported**; factor 2 **assumption** |
| Dashboard percentile window | `statistic_window=-1` | JMeter properties reference (default 20 000); Commons Math `DescriptiveStatistics` (-1 = all values) | **Supported** |

### Spike plan parameters checked against the sources

| Parameter (Spike) | Value | External check | Verdict |
| --- | --- | --- | --- |
| Load profile | two core Thread Groups in parallel: base for the whole test, burst with a startup delay (`serialize_threadgroups` = false) | k6 spike ("a very short or non-existent ramp-up time"; "no plateau period or is very brief"); ISTQB CT-PT §1.2 ("return afterwards to a steady state") | **Supported** (shape) |
| Base threads | 5 | none; chosen against the maximum stable load measured in the official Stress run (266 req/s at 20 threads, `results/stress/23120046_Stress_20261130.jtl`) | **Assumption** |
| Burst threads | 95 (peak 100) | the 100 test accounts (SUT code `server.js` l. 74; JMeter Functions, `__CSVRead`) | **Supported** (code + data) |
| Ramp-up of the base / of the burst | 5 s / 0 s | JMeter manual §3.1 (ramp-up = threads); k6 spike ("non-existent ramp-up time") | **Supported** |
| Pre-burst / burst / recovery | 60 s / 30 s / 180 s | k6 spike gives "very brief" for the burst, no number; none for the others | **Assumption** (all three values) |
| `think_scale` | 0.02 | as Stress: ISTQB CT-PT §4.2.5 with the measured capacity | **Computed from a measurement**; the value itself an assumption |
| Recovery tolerance | 3 consecutive 5 s windows with 0 errors and p95 ≤ 2 × the pre-burst p95 | none (× 2 as the Load criterion) | **Assumption** |
| Report view | Response Time Graph, mean per interval of 1 000 ms, labels `^0[1-7] .*` | JMeter component reference §18.3.13 (line chart of the response time during the test, per label; mean when several samples share a timestamp; label filter by regular expression) | **Supported** (listener); the interval an assumption |

### Soak plan parameters checked against the sources

| Parameter (Soak) | Value | External check | Verdict |
| --- | --- | --- | --- |
| Load profile | one core Thread Group, constant threads | k6 soak (an average load held for a long time) | **Supported** (shape) |
| Threads | 20 at `think_scale` 0.02 | none; the maximum stable load measured in the official Stress run (step 1: 266.1 req/s, p95 9 ms, 0 errors, `results/stress/23120046_Stress_20261130.jtl`) | **Measurement** |
| Ramp-up | 20 s | JMeter manual §3.1 (ramp-up = threads) | **Supported** |
| Duration | 900 s (15 min) | brief §6 ("around 10–15 minutes at sustained load"); k6 soak ("Some typical values are 3, 4, 8, 12, 24, and 48 to 72 hours.") | **Supported by the brief**; short against k6 → limitation |
| Stable window | 60 s, 0 errors, p95 Total ≤ 100 ms | NN/g response times (0.1 s); the window length has no source | 100 ms **supported**; 60 s **assumption** |
| Memory ceiling and trend | RSS maximum and MB per minute (least squares) | brief §6 ("memory ceiling"); `pidstat` (sysstat) RSS of the process | **Supported** (what is measured) |
| Report view | Aggregate Graph | JMeter component reference §18.3.12 ("similar to the aggregate report", bar graphs; "All this parameters aren't saved in JMeter JMX script") | **Supported** (the label filter is set in the GUI) |
| Dashboard percentile window | `statistic_window=-1` | JMeter properties reference (default 20 000); Commons Math `DescriptiveStatistics` (-1 = all values) | **Supported** (≈ 34 000 samples per label) |

## 4. How to use this file

- In `load.md`, `stress.md`, `spike.md` the "Justification" column cites the short name of a source here (for example "JMeter manual §3.1; k6 load") or "assumption"; a design file is never cited as the source of a number.
- A row marked **Assumption** stays in the report's limitations.
- New parameters (Stress steps, Spike burst, soak load) get a row in §3 when their plan is generated.
