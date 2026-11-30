# Review rubric – Analyzing performance results

Scoring, gate and output as in [../review-rubric-shared.md](../review-rubric-shared.md); the process criteria there apply to every step.

## Statistics

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Computed from the raw results file with the script | The command (file, label filter, options) is written above each table |
| 2 | M | setUp samples are filtered out | The label filter of the project is used; the Total row has no setUp samples |
| 3 | M | Every value has its unit | ms, req/s, KB/s, %, MB, MB/min |
| 4 | M | The scenario-specific reading is given | Stress: breaking / saturation / maximum stable load; Spike: recovery time with the tolerance used; Soak: endurance threshold with numbers |
| 5 | M | Pass / fail only as a proposal | `(proposed)` on every verdict |
| 6 | M | Report percentiles are comparable with the script's | No percentile-window warning from the script; or the report was generated with `statistic_window=-1` (command shown); otherwise no percentile is quoted from the report |
| 7 | M | Empty and partial windows are read correctly | Every `no sample started` window is named as a period without answers; a `partial window` is not read as a throughput drop |

## AI analysis

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | The AI got the raw files, in a session that has not seen the script output | The prompt and the attached files; the session is new (or a subagent whose prompt holds no statistics) |
| 2 | M | The output is saved verbatim | No edits; tool, model, time and prompt recorded |
| 3 | S | The prompt asks for statistics, bottlenecks, thresholds and optimisations | The four points are in the prompt |

## Misreading hunt

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Every number and every claim in the AI output was checked | Each number either matches the statistics or has a row in the table; each claim (a trend, a bottleneck, a cause) is shown by the statistics, the per-window table, the resource log or the code, or has a row in the table |
| 2 | M | Each correct value cites the raw file | Value, unit and the command that gives it |
| 3 | M | The AI's thresholds have a verdict | `(proposed)` verdicts compared with the measured values and the project's criteria |
| 4 | M | "Why the AI was wrong" is left to the tester | `(proposed)` until the tester decides |
| 5 | S | Every kind of misreading was looked for | Each row of the skill's check table (average vs percentile, label vs total, setUp rows counted, time span, units and fields, users vs samples, claimed trend) has a result: found (its row number) or not found |

## Optimisation check

| # | M/S | Criterion | How to check |
| ---: | --- | --- | --- |
| 1 | M | Every proposal is classified | Feasible / not applicable / hallucinated, `(proposed)` |
| 2 | M | Each classification has evidence | `file:line` in the code, and / or the per-label results |
| 3 | S | The expected effect is tied to the slow endpoint | The proposal targets a label whose p95 or errors are the problem |
