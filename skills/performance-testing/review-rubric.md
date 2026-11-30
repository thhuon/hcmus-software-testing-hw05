# Review rubric – Performance testing

Scoring, gate and output as in [../review-rubric-shared.md](../review-rubric-shared.md); the process criteria there apply to every step.

**An endpoint group with no login and no writes** (SKILL.md, section of that name): the criteria about accounts, lockout and fresh state score **N/A** when the design file gives the reason and the code check behind it: "The lockout rule is taken from the code and the requirements" and the account principle of "The shared design principles are stated" (Workflow); "One fixed account per thread is designed" and "The account count is stated" (Test data); "Accounts ≥ the threads of the plan" (Parameters); "Fresh-state check in setUp" and "setUp samples can be filtered out" (Generate the plan); "Lockout and stale state were tested" (Review the plan); "Refused logins counted" (Official run). A missing reason scores 0.

## Workflow

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Every required endpoint group is covered | Coverage table: each group → its steps → why it belongs |
| 2 | M | Each step's input comes from the previous step | The flow names what is carried (code, token, id) |
| 3 | M | The lockout rule is taken from the code and the requirements | Both rules quoted with `file:line`; the differences named |
| 4 | M | No numbers in the workflow file | No user counts, durations, think-times, tolerances or row counts |
| 5 | S | How each scenario is judged is stated | One line per scenario; percentiles, not the mean |
| 6 | M | The shared design principles are stated | One workflow with several load profiles; one account per virtual user at a time; varied think-time; content checks, not only the status; a failed step ends the iteration; a timeout on every request; a fresh backend before every run; CLI runs only |

## Test data

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | One fixed account per thread is designed | The accounts file is read with `__CSVRead` (one row per thread, kept) or an equivalent, and has no header row; the N-thread check itself runs in "Review the plan" |
| 2 | M | The account count is stated | Row count in the data description, marked to be confirmed against the threads in each scenario's parameters |
| 3 | M | The data lets every assertion check the content | Each keyword / id / payload has a known expected answer |
| 4 | M | No real person's data | Reserved domains, invented names and addresses |

## Parameters

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Every number has a source or is marked assumption | Each Justification cell: a short name of the sources file, `file:line` or a measurement; otherwise **(assumption)** in the Final value |
| 2 | M | No design file is cited as a source | No "workflow.md §… (approved)" or similar as the reason for a number |
| 3 | M | The reasons do not contradict the design | E.g. the reason for the user count matches how the load is raised |
| 4 | M | Durations match the load profile | One thread group: duration = ramp-up + steady state; a staircase: each step's duration = test end − its startup delay, and every step ends at the same time; an Open Model Thread Group: the schedule's segments add up to the planned test length |
| 5 | M | Pass criteria are set before the official run | Each criterion has a value or is recorded-only, as the tester decided |
| 6 | S | The offered load is computed | Users × requests / (processing + think time), in req/s |
| 7 | M | Accounts ≥ the threads of the plan | Row count of the accounts file ≥ the threads of all main thread groups together (a staircase: all steps added up); with an Open Model Thread Group, shown by the "One account per thread" check |
| 8 | M | Every row of the design template is filled | Load profile, think-time and pacing, timeouts and other settings, pass criteria, baseline: each row has an AI proposal and a final value, or N/A with the reason |

## Generate the plan

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Parameters are properties with the final values as defaults | `${__P(name,default)}` for threads, ramp-up, duration, loops, think multiplier |
| 2 | M | The plan follows the workflow exactly | Sampler labels and order = the workflow steps; for a new scenario, the `sort -u` diff of element names against the reviewed plan differs only in the main thread groups and the listener, and each HTTP sampler appears once per main thread group |
| 3 | M | Content assertions on every measured sampler | No sampler checked only by its status |
| 4 | M | Named status failures survive in the CSV `.jtl` | The plan-wide status check skips samplers that check their own status |
| 5 | M | Fresh-state check in setUp | A request that fails on a used backend → Stop Test with a "restart" message |
| 6 | M | A failed step ends the iteration | *Start Next Thread Loop* on the main thread group |
| 7 | M | One listener of the scenario's report view | The view the project names for this scenario; if the project requires distinct views, a type no other scenario of the project uses |
| 8 | M | The commands in the plan comment equal those in the design file | Same text; no `-f` with an empty-file-name listener |
| 9 | M | The generated plan is committed before the review | Its own commit |
| 10 | M | Every request has a timeout | HTTP Request Defaults: connect and response timeouts set (as properties); no sampler overrides them with empty values |
| 11 | M | Each timer precedes its sampler | Every think-time timer is a child of the sampler that comes after the pause, computed from the multiplier property |
| 12 | M | setUp samples can be filtered out | Every setUp sampler label has the prefix that the report filter and the analysis drop (e.g. `00 `); no measured sampler has it |
| 13 | M | Several main thread groups run at the same time | A staircase (several main thread groups): `TestPlan.serialize_threadgroups` = false; one main thread group: N/A |

## Review the plan

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Every check of the skill's table was run or marked N/A with a reason | Check results in the design file with the commands used |
| 2 | M | Assertions were shown to fail on wrong answers | Every content assertion has at least one check run in which the system gave a wrong answer and the assertion failed with its message (e.g. an unknown id, a search term that returns another item, a character that breaks the query) |
| 3 | M | Lockout and stale state were tested | A locked account → named failure kept in the `.jtl`; a rerun without restart → the test stops |
| 4 | M | Every finding is in the review table | Columns "What the AI got wrong or missed", "Why", "Fix", "Decided by"; "Why" `(proposed)` until the tester decides |
| 5 | M | Only agreed fixes were applied, then re-checked | Each fix has its decision and its check run |

## Baseline

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Fresh backend, 1 thread, no think-time, the decided iterations | Command in the design file; samples per label = iterations |
| 2 | M | p95 from the analysis script, checked against the report | Values per label with the script command and the run's first / last sample time; the same as the report's *95th pct* |
| 3 | M | Result in the scenario design file | Not in the workflow file |

## Official run

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Fresh backend, empty result folders | Start time, PID found and checked; folders empty before the run |
| 2 | M | CLI run with the commands of the design file | Command in the design file; summary interval, dashboard granularity and `statistic_window=-1` set |
| 3 | M | Tool and resource monitor in one screenshot | File in the evidence folder |
| 4 | M | Refused logins counted | Count in the design file; reset documented if > 0 |
| 5 | M | Results are untouched | `.jtl` and report as JMeter wrote them; an aborted run deleted and run again |
