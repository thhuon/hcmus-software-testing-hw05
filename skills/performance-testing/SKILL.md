---
name: performance-testing
description: Use when the backend API of a system must be load, stress, spike or soak (endurance) tested with Apache JMeter (or k6) step by step with an AI and a human review — designing one end-to-end workflow that covers several endpoint groups (or the workflow of a single endpoint group, also one with no login and no writes), CSV test data and one test account per virtual user, choosing threads / ramp-up / think-time / duration / timeouts and where each value comes from, generating a .jmx test plan or adapting a reviewed plan to a new scenario, reviewing an AI-generated plan (status-only assertions, account lockout, a backend that was not restarted, unsourced parameters, a wrong run command), measuring a single-user baseline, or running the plan in CLI mode beside a resource monitor with screenshots.
---

# Performance Testing (JMeter, one scenario at a time)

**Topic:** Performance testing of a backend API. **Sources:** [SLIDE] 7-step process, [CT-PT], [JM], [K6], [MSPP], [SRE], [NNG], [NODE], [LITTLE], [CODE]; codes in `../SOURCES.md`.

## Overview

A test plan generated from one prompt runs and looks complete, but it usually has five kinds of defect. The review step checks each of them with a real run:

- **Unsourced numbers.** Users, ramp-up, think-time and timeouts are "plausible" values with a reason written after the choice. Sometimes that reason contradicts the design, for example "half of the thread cap, so that Stress can add threads" when the load is raised by shorter think-time.
- **Weak assertions.** The plan checks only the status code, although the system answers some wrong requests with a success code (`200 {}` for an unknown id). Or a content assertion exists but nobody checked that it really fails on a wrong answer.
- **Lockout handled inside one iteration only.** A locked account fails in every later iteration until the lock expires. And the named failure (`LOCKED`) disappears from the CSV results file when a plan-wide assertion fails first, because the `.jtl` keeps only the first failure message.
- **Stale state not detected.** A run on a backend that was not restarted (old accounts, old locks, duplicates) looks like a performance problem.
- **Wrong run command.** Examples: `-f` together with a listener whose file name is empty (JMeter stops: "Could not delete results file"); `summariser.interval` taken for the dashboard granularity; the same command written twice, in two different versions.

| Step | Writes | Who decides |
| --- | --- | --- |
| Workflow | workflow design file (flow, endpoint groups, principles, lockout handling, how results are judged; **no numbers**) | The tester approves the approach |
| Test data | CSV files + their description | The tester; the row counts are confirmed in each scenario's parameters |
| Parameters | scenario design file: parameters, pass criteria, baseline settings | The tester decides every value; a value without a source stays **assumption** |
| Generate the plan | `.jmx`, saved as generated, own commit | Nothing is fixed yet |
| Review the plan | check runs + "What the AI got wrong or missed" table, fixed `.jmx` | The tester decides every fix and every "why" |
| Baseline | `p95_base` per label in the scenario design file | Real run only |
| Official run | `.jtl`, HTML report, screenshot, lockout count | Real run only; nothing is edited |

Then: **REQUIRED NEXT SKILL:** analyzing-performance-results (statistics from the `.jtl`, the AI analysis and its review).

**Core rules:**

- One step per prompt. Each step starts from the committed output of the previous step.
- Every number is justified by a short name from the project's sources file (a verbatim quote is kept there), by the code (`file:line`), or by a measurement. If none of these exists, it is written **assumption**. A design file is never the source of a number, even after the tester has approved it.
- Load, Stress, Spike and Soak run **the same workflow**. A new scenario changes only the load profile and the report view.
- Results come from real runs on the tester's machine. `.jtl` files and HTML reports are never edited. An aborted run is deleted and run again, never patched.

## Project context (read first)

Take these from the project's instructions (CLAUDE.md or the assignment):

- System under test: base URL, how to start and stop the backend, how to get a fresh state (restart, re-seed), the endpoints and their groups, the code paths.
- Required scenarios, the plan file naming, the report view of each scenario (distinct types if required).
- Tool and version, the data folder, the results / reports / evidence folders, the design file of each scenario, the sources file.
- The machine: whether the load generator and the backend share it; the resource monitor (e.g. `htop -p <pid>`, a CSV logger).
- Rules for commits, the AI-use log, recording.

If a value is missing, ask once and propose adding it to CLAUDE.md. Copy [templates/scenario-design.md](templates/scenario-design.md) to the project's design folder as `<scenario>.md`.

## Workflow

One iteration of one virtual user, in order. Each step uses what the previous one returned (code → token → order). Then:

- a coverage table: endpoint group → steps → why it belongs to the group;
- the design principles shared by all plans: one workflow, several load profiles; one account per virtual user at a time; varied think-time; check the content, not only the status; a failed step ends the iteration; every request has a timeout; a fresh backend before every run; CLI runs only;
- the account lockout: the rule in the requirements **and** in the code (they often differ), when the workflow can trigger it, and how it is prevented (a failed step ends the iteration), made visible (a named failure, counted after every run) and reset (restart; document the reset only when the count is above 0, or as the project says);
- how each scenario is judged, without numbers: Load (no errors, latency close to a single-user baseline); Stress (saturation point, breaking point, maximum stable load); Spike (errors during and after the burst, recovery); Soak (endurance threshold in numbers: maximum stable request rate, memory ceiling and trend, CPU). Latency is judged on percentiles [SRE].

### An endpoint group with no login and no writes

Some groups need no account and change nothing (e.g. public search and product detail). First check this in the code: no `INSERT` / `UPDATE` / `DELETE` on the path, and no server-side state that grows with requests. Then the workflow is that group alone, and these items are **N/A, each with its reason written in the design file**:

- the accounts and the accounts file (Test data), and "Accounts ≥ the threads" (Parameters);
- the lockout: rule, named failure, refused-login count after the run, reset steps;
- the fresh-state check in setUp, and the checks "One account per thread", "Lockout" and "Stale state" of the review.

Everything else stays: content assertions shown to fail on wrong answers, think-time, timeouts, the report view, the baseline, and a restarted backend before the baseline and the official run (the same starting conditions for both, not a stale-state guard). Without setUp samplers, the analysis runs without `--exclude` and the report needs no `sample_filter`.

## Test data

- **Accounts ≥ the highest thread count of all plans.** Two threads on one account overwrite each other's state (reset code, cart, session). Check this in the code.
- **One fixed account per thread:** `${__CSVRead(<file>,<col>)}` gives each thread its own row the first time it reads the file, and keeps that row ([JM] Functions). The file has no header row: the function has no header option, so the first thread would get the header as its account. A CSV Data Set Config would give a new row in every iteration.
- **Accounts are created by a setUp Thread Group** (CSV Data Set Config, *Stop thread on EOF*). It is not part of the measured workflow, and its sampler labels get a prefix (e.g. `00 `) so that they can be filtered out of the report.
- **Data files without accounts** (search keywords, product ids): a CSV Data Set Config with a header row, *Recycle on EOF* on, shared by all threads; nothing needs one row per thread.
- **The data lets the assertions check the content:** each search keyword returns a known id, each product id exists, each order payload gives a computable total.
- Only invented data (reserved domains such as `.test`). Paths are relative to the `.jmx` folder.

## Parameters

Fill the tables of the scenario design file: `Parameter | AI proposal | Final value | Justification`. A value without a source is marked **(assumption)** in the Final value cell and listed in the report's limitations. Values to cover: users, accounts, ramp-up, steady state, duration, loops, think-time per step and its distribution, the think-time multiplier, pacing, timeouts, the action after a sampler error, the report view, the dashboard granularity; the pass criteria with their tolerances; the baseline settings.

| Parameter | What the sources give |
| --- | --- |
| Users | Taken from usage data [CT-PT §4.2.3; K6 average-load]. Without such data → **assumption**. Also state the load as req/s, because users alone are not the load [CT-PT §4.2.5] |
| Offered load (computed) | users × requests per iteration / (processing time + think time per iteration) [CT-PT §4.2.5; LITTLE] |
| Ramp-up | Start with ramp-up = number of threads, in seconds [JM §3.1]; 5–15 % of the total duration [K6 average-load] |
| Steady state | ≥ 5 × the ramp-up [K6 average-load]. The JMeter thread-group duration **includes** the ramp-up |
| Think-time | Time the steps yourself, take the typical value t, use the range t / 2 – 2 t [MSPP]; uniform or normal distribution [MSPP]. Estimated ranges → **assumption** |
| Stress | Above the average load, in steps, with "no fixed percentage", and only after the average-load test [K6 stress; CT-PT §4.2.4] |
| Spike | A sudden rise with no or a very brief plateau [K6 spike], then the return to a steady state [CT-PT §1.2] |
| Soak | Typically hours [K6 soak]. A shorter duration set by the assignment is a limitation |
| Timeouts | No source gives them → **assumption**. Responses longer than 10 s (the attention limit, [NNG]) can be counted separately in the analysis |
| CPU of a Node.js backend | About one core is the ceiling of the JavaScript work [NODE]. Record it; it is judged only if the tester decides so |
| Baseline | 1 thread, no think-time. Iterations: with 20, p95 rests on 1–2 samples per label; 100 take a few seconds → **assumption**, the tester decides |

Tolerances (e.g. p95 ≤ k × `p95_base`) are assumptions; the analysis compares them with the thresholds the AI proposes (analyzing-performance-results). Ask the tester which measurements are only recorded and which are judged.

## Generate the plan

Build the `.jmx` with these elements (they answer the defects of the Overview):

- Every parameter is a property `${__P(name,default)}` whose default is the final value, so the baseline and the official run change only `-J…`. Think-times = Uniform (or Gaussian) Random Timers computed from a multiplier property. Each timer is a child of the sampler it **precedes** (Timers run before the Sampler, [JM §3.9]).
- HTTP Request Defaults: host and port as properties, connect and response timeouts.
- **setUp Thread Group:** first a fresh-state check in a Once Only Controller — a request whose answer differs on a used backend (e.g. the first test account must not exist yet → 404). Any other answer → *Stop Test*, with the failure message `DATABASE NOT FRESH … restart the backend`. Then the account registration.
- Main Thread Group: *Action after a sampler error* = **Start Next Thread Loop**. Scheduler on; with one main Thread Group, duration = ramp-up + steady state (a staircase or an open model: see "New scenario of an existing workflow" below).
- Extractors with the default `NOT_FOUND`. Assertions on the **content**, one per sampler (an assertion under a request applies to that request, [JM §3.10]). JSON assertion with regex = full match.
- **Status check:** a plan-wide JSR223 assertion that checks 200 on every sampler **except** the ones that check their own status (e.g. login: 200 / 401 `WRONG PASSWORD` / 403 `LOCKED`). This way their named message is the first failure and stays in the CSV `.jtl`.
- One listener of the scenario's report view. In CLI mode it writes nothing (empty file name); the `.jtl` is loaded into it afterwards in the GUI. Because of the empty file name, the run command **never uses `-f`**.
- The plan comment holds the exact baseline and official commands, the same text as in the design file.

Save the plan exactly as generated, commit it, then review.

**New scenario of an existing workflow:** copy the reviewed plan and change only the load profile (the main thread group's settings, the number of main thread groups or their type), the think-time multiplier, the durations and the listener. The samplers, extractors, assertions and timers stay exactly those of the reviewed plan. Load profiles without plugins:

- **One Thread Group** with other threads / ramp-up / duration (e.g. Soak), or a short ramp-up for a burst (Spike).
- **Steps (a staircase):** several copies of the main Thread Group, each with the whole reviewed subtree. Each copy gets its *Startup delay* (scheduler) and runs until the end of the test, so its duration = test end − its startup delay. The copies keep the same sampler labels, so the statistics merge per label; the steps are told apart in the per-window table (column `threads`) of analyzing-performance-results. `__CSVRead` gives every thread of every thread group its own row ("each thread will access a different row from all other threads", [JM] Functions), so the accounts must be ≥ the threads of all steps together. The steps must overlap: set the Test Plan's *Run Thread Groups consecutively* (`TestPlan.serialize_threadgroups`) to **false**. A copied plan may have it on, and then the steps run one after another, so the load never rises above one step (the setUp Thread Group still runs first either way).
- **Open Model Thread Group** (built into JMeter ≥ 5.5, marked *experimental* in [JM] Component reference): the load is a schedule of arrival rates (`rate(…/sec) random_arrivals(… sec) rate(…/sec)`), not a thread count. Use it only after the "One account per thread" check passes with it, because the threads are created by the schedule; the offered load is then the rate itself.

In the review, check that the copied parts did not change. The set of element names must equal the reviewed plan's, except the names of the main thread groups and the listener; and each HTTP sampler must appear once per main thread group (setUp samplers once):

```bash
diff <(grep -o 'testname="[^"]*"' test-plans/<reviewed>.jmx | sort -u) <(grep -o 'testname="[^"]*"' test-plans/<new>.jmx | sort -u)
grep -o '<HTTPSamplerProxy [^>]*testname="[^"]*"' test-plans/<new>.jmx | sort | uniq -c
```

## Review the plan

Each check below runs on a scratch copy of the plan, on a freshly started backend. In the copy, the data paths are made absolute: `sed "s#\.\./data/#$PWD/data/#g"`. None of these runs is an official run, and none is committed.

| Check | How | Expected |
| --- | --- | --- |
| Smoke | 3 threads, multiplier 0, 2 iterations | 0 errors, every setUp row registered |
| One account per thread | N threads; XML output with `-Jjmeter.save.saveservice.output_format=xml -Jjmeter.save.saveservice.samplerData=true`; read the request bodies (`queryString`) per thread | N different accounts, the same account in every step of a thread |
| Think-time | multiplier 0 → no gaps; multiplier 1 → the gap before each sampler lies within its range | timers placed before their sampler |
| Assertions fail on wrong answers | for each content assertion, a bad CSV row or request that makes the system answer wrongly (e.g. an unknown id, a search term that returns another item, a character that breaks the query); disable an upstream assertion to reach a downstream one | every content assertion fails on its wrong answer, with its message |
| Lockout | lock an account beforehand (wrong logins), then run | the named failure; the same message as the first failure in the CSV `.jtl`; note that the lock repeats in every iteration until it expires |
| Stale state | run again without restarting | the test stops at the fresh-state check |
| Run command | run the command exactly as written, twice | it works; on the second run, the old results must be deleted first (no `-f`) |
| Numbers | each value against the sources file; every command that is written twice | sourced or **assumption**; identical texts |
| Same workflow (new scenario only) | the two commands of "New scenario of an existing workflow" against the reviewed plan; a first plan of a workflow: N/A | element names differ only in the main thread groups and the listener; each HTTP sampler once per main thread group, setUp samplers once |
| Report view | open the plan in the GUI and load a check-run `.jtl` into the scenario's listener (*Browse…*, the plan not saved), **before the official run** | the view shows the measured labels only (no setUp prefix) with the settings of the design file; a wrong setting is fixed now, because a plan is not changed after its run |
| Base alone (a burst over a base load only) | the full-length plan with the burst thread group at 0 threads | errors and per-window p95 of the base stay at their pre-burst level until the end; otherwise a slower system after the burst cannot be put down to the burst, so change the base or the lengths before the official run |
| Load level (soak only) | the plan at its defaults for several times the window the level was measured on (e.g. 5 min when it came from a 60 s hold), with the resource monitor of the official run | errors and per-window p95 stay within the soak criterion after that window, and the analysis script reads the resource log; otherwise the soak's result is known in advance, so the tester decides before the official run whether to keep the level (the soak then measures the time to the drop and the level kept after it) or lower it |

Write each finding into `What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by`. The "Why" is `(proposed)` until the tester decides. Apply only the fixes the tester agreed to, then repeat the checks they affect.

## Baseline

Restart the backend. Run the plan with 1 thread, no think-time and the decided number of iterations, into a new, empty scratch folder, with the HTML report (`-e -o`). For each label, record `p95_base` from the script of analyzing-performance-results (`jtl_stats.py` on the baseline `.jtl`, with the project's label filter; write the command), plus the time of the first and the last sample. Cross-check: the report's *Statistics* table, column *95th pct*, shows the same values; a difference means a wrong filter or file, so find it before going on. The baseline changes the state (e.g. passwords), so restart the backend before the official run.

## Official run

1. Close heavy applications. Start the backend as a simple command after `cd`, so that `$!` is its PID. If `$!` is empty, find the PID by the listening port (`ss -ltnp | grep ':<port> '`) and check its working folder (`readlink /proc/<pid>/cwd`). Never kill by name pattern.
2. Check that the results and reports folders of the scenario are empty.
3. Put the resource monitor beside the terminal (`htop -p <pid>`); start the CSV logger if the project asks for it.
4. Run:

   ```bash
   jmeter -n -t <plan>.jmx -l <results>/<plan>.jtl -e -o <reports>/<scenario> \
     -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 \
     -Jjmeter.reportgenerator.statistic_window=-1 \
     -Jjmeter.reportgenerator.sample_filter="<labels of the measured samplers>"
   ```

   `statistic_window=-1` makes the dashboard compute percentiles from all samples of a label instead of the last 20 000 (the default, [JM] properties reference; `-1` = all, [CMATH]), so the report and the analysis script give the same p90 / p95 / p99 in long runs. `sample_filter` must keep exactly the labels that the analysis keeps (all labels except the setUp prefix that `jtl_stats.py --exclude` drops); otherwise the report's Total row and the script's differ. Let JMeter finish: the report is generated after the test. Take the screenshot of the tool and the monitor in one frame.
5. Count the refused logins (403) with the analysis script. Document the lockout reset when the count is above 0 (or as the project says).
6. If the run is aborted or invalid: delete its `.jtl` and report, restart the backend, run again.
7. Stop the backend. Commit the `.jtl`, the report and the screenshots together.

## Every reply has exactly this shape

1. Step name, one line (by name, never a code).
2. The step's output: tables, plan changes, check results with the commands that were run.
3. **AI self-review:** score the process criteria of [../review-rubric-shared.md](../review-rubric-shared.md) and the step's table in [review-rubric.md](review-rubric.md) as `Criterion | Score (2/1/0/N/A) | Evidence | Action`, criteria named by their text, and end with `Gate: passed` or `Gate: blocked by <criterion name>`.
4. **Decisions needed** (issue, why the tester decides, options, recommendation) and **Next step**. Then stop.

## Red flags – stop and correct

| Thought | Reality |
| --- | --- |
| "The design file says 50 users, so the source is the design file" | A design file records a decision. Cite an external source, the code or a measurement, or write **assumption** |
| "Status 200 is checked, that is enough" | Check the content, and prove that the check fails on a wrong answer |
| "Add `-f` to be safe" | With an empty-file-name listener it stops the run. Delete the old results instead |
| "Run it again quickly, no need to restart" | A stale backend gives functional errors that look like performance errors; the fresh-state check must stop the run |
| "The baseline result goes into the workflow file" | Results go into the scenario design file; the workflow file has no numbers |
| "The run was cut short; trim the `.jtl`" | Never edit results; delete them and run again |

## Commits and AI-use log

Follow the project's commit convention (one commit per step; the plan as generated is committed before the review; the official run's `.jtl`, report and screenshots in one commit). If the project keeps an AI-use log, add or update its entry in the same turn.
