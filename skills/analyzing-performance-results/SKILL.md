---
name: analyzing-performance-results
description: Use when the raw results of load, stress, spike or soak runs (JMeter .jtl files, a k6 summary, CPU / memory logs) must be analysed with an AI and checked by a human — computing per-label p90 / p95 / p99, error rate, error breakdown by status code and throughput per time window the same way as the JMeter dashboard, asking an AI to analyse the files and propose thresholds, finding where the AI misread the numbers (average taken for p95, setUp samples counted, wrong time span, ms vs s), checking the AI's optimisation proposals against the system's code, or stating an endurance threshold (maximum stable request rate, memory ceiling and trend) from the logs.
---

# Analyzing Performance Results (AI analysis checked against the raw logs)

**Topic:** Analysis of performance-test results. **Sources:** [SLIDE] metrics and step "analyse and retest", [JM] ch. 14 (dashboard), [CMATH], [SRE], [NNG], [NODE], [CODE]; codes in `../SOURCES.md`.

## Overview

An AI that reads a results file writes a fluent analysis, but its numbers are often wrong in a few typical ways:

- **Wrong statistic:** the average reported as the p95; the p95 of all labels reported as the p95 of one label; a percentile method that differs from the report the tester shows.
- **Wrong rows:** setUp samples (registration, fresh-state check) counted in the error rate and the throughput; failed samples kept in or dropped from the latency without saying which. The JMeter dashboard and the script keep them (a failed request that answers fast lowers the percentiles), so a value computed on successful samples only must say so.
- **Wrong span:** throughput computed over the whole run including the ramp-up, or over the steady state only, without saying which.
- **Wrong unit or field:** ms read as s, bytes read as KB; `Latency` or `Connect` taken for the response time (`elapsed`); samples counted as users.
- **Invented causes and fixes:** a bottleneck that the data does not show; an optimisation that the system cannot use (a connection pool for a single-file database, an index on a column that does not exist).

This skill keeps the AI's analysis **verbatim** and checks every number against values computed from the raw file by [scripts/jtl_stats.py](scripts/jtl_stats.py). The script uses the same percentile method and throughput span as the JMeter dashboard, and was checked against the dashboard's `statistics.json` (0 differences on a run with fewer than 20 000 samples per label).

**Percentile window.** The dashboard computes the percentiles of each label from its last `jmeter.reportgenerator.statistic_window` samples only (default 20 000, [JM] properties reference; `-1` = all samples, [CMATH] `DescriptiveStatistics`); the script always uses every sample. For a label or a Total row above 20 000 samples (long stress or soak runs) the two agree only if the report was generated with `-Jjmeter.reportgenerator.statistic_window=-1`. The script prints a warning naming those labels; then check the report command, and regenerate the report from the `.jtl` with that option (`jmeter -g <jtl> -o <new empty folder> -Jjmeter.reportgenerator.statistic_window=-1`) instead of quoting a mismatch.

| Step | Writes | Who decides |
| --- | --- | --- |
| Statistics | one statistics file per run (Markdown output of the script) | Nobody: computed |
| AI analysis | the AI's output, verbatim, with tool, model, time and prompt | The tester runs or approves the prompt |
| Misreading hunt | table: AI statement → correct value → why the AI was wrong; the AI's thresholds with a verdict | The tester decides every verdict and "why" |
| Optimisation check | table: proposal → feasible / not applicable / hallucinated → evidence in the code | The tester decides every classification |

**Core rules:**

- Numbers come from the raw results file, through the script, with the exact command. Never take them from the AI's text, from a screenshot or from memory.
- The AI analysis is saved exactly as produced. Corrections go to the review file, never into the AI output.
- Verdicts, thresholds and "why the AI was wrong" are the tester's. The agent's proposals are marked `(proposed)`.

## Project context (read first)

Take these from the project's instructions: the results files per scenario, the label filter of the measured samplers (e.g. drop `^00 ` setUp samples), the resource logs, the pass criteria and baselines of each scenario (scenario design files), the analysis and review files, the AI tool to use for the analysis, the backend code paths, the rules for commits and the AI-use log. If a value is missing, ask once and propose adding it to CLAUDE.md.

## Statistics

Run for each results file:

```bash
python3 <skill>/scripts/jtl_stats.py <results>/<plan>.jtl --exclude '<setUp label regex>' > <analysis>/stats/<scenario>.md
python3 <skill>/scripts/jtl_stats.py <results>/<plan>.jtl --exclude '<setUp label regex>' --window 5      # stress, spike: per window
python3 <skill>/scripts/jtl_stats.py <results>/<plan>.jtl --exclude '<setUp label regex>' --from <s> --to <s>   # one stress step or one spike phase: per label
python3 <skill>/scripts/jtl_stats.py <results>/<plan>.jtl --exclude '<setUp label regex>' --window 60 --resources <evidence>/resources.csv   # soak
```

Output: one table per label (samples, errors, error %, avg, min, max, median, p90, p95, p99, throughput, KB/s, threads), the run's first start and last end, errors by label × status code × message (e.g. the count of refused logins), and, with the options, the per-window throughput / errors / p95 and the resources (CPU average / maximum, RSS first / last / maximum, RSS trend in MB per minute by least squares). The resource figures use only the log rows inside the kept samples' time span (the run, or the `--from` / `--to` range); `rows_outside_run` counts the rows left out, so a logger started before the run or stopped long after it does not change the figures.

In the per-window table, a window in which no sample started is still listed (`no sample started`, 0 req/s, p95 `–`): it is a period when the system stopped answering, not a gap in the table. The last window is shorter (`partial window`) and its req/s is divided by its real length, so a lower rate there is not a drop.

Read from it, per scenario:

| Scenario | Read |
| --- | --- |
| Load | errors; p95 per label against the pass criterion (e.g. ≤ k × `p95_base`) |
| Stress | per step, the per-label table of its time range (`--from` / `--to`, seconds on the same axis as the `--window` table, which starts at the first measured sample); the first window or step where the errors start (breaking point), where the request rate stops rising with the threads (saturation), and the last step that still behaves like the Load run (maximum stable load) |
| Spike | errors and p95 during the burst; the recovery time: from the end of the burst until the errors stop and the per-window p95 is back within the tolerance of its pre-burst level. The tolerance is set by the tester before the analysis (an **assumption** unless a source gives it) and written with the result. The limit is never tighter than the pre-burst windows themselves: use max(k × the pre-burst p95, the highest pre-burst window p95), otherwise one slow window of the base reads as "not recovered" |
| Soak | errors; maximum stable request rate; memory ceiling (RSS maximum) and trend; CPU against one core for a Node.js backend [NODE]. If the run leaves the stable range, give three results instead of one rate: the time to the drop (from the 5 s windows, not the 60 s ones), the level before it and the level kept after it (`--from` / `--to`, req/s, p95, errors). The rate before the drop alone is not an endurance threshold |

A plan with no setUp samplers (e.g. a read-only endpoint group) runs without `--exclude`. Write the values with their unit, the label filter and the command. The `--exclude` / `--include` filter keeps the same labels as the report's `jmeter.reportgenerator.sample_filter`; if the two keep different labels, the Total rows differ, so name the difference instead of comparing them. A pass / fail line is only `(proposed)`.

## AI analysis

Give the AI **the raw results files themselves**, not the script output: the point of the next step is to test the AI's own reading. Use a fresh session that has not seen the script output. The prompt asks for:

1. per label, per scenario: p95, error rate, throughput;
2. the bottlenecks and their evidence;
3. thresholds it would set (p95, error rate, throughput) and why;
4. optimisations for the backend.

Who sends it: the agent writes the prompt (the four points and the file paths) and the tester sends it in the AI tool the project names, with the files attached; or, if the project allows, the agent starts a subagent whose prompt is only that text and the file paths. If a file is larger than the tool accepts, write down the limit and exactly what was given (e.g. which rows) next to the saved output; never give a summary instead.

Save the output verbatim, together with the tool, the model, the time sent / received and the prompt.

## Misreading hunt

Compare **every number and every claim** of the AI output with the statistics. The table:

`# | AI statement (verbatim, with its location) | Correct value (from the .jtl: value, unit, command) | Why the AI was wrong (prompt quality / model limitation / data characteristic, proposed)`

The three causes are the same kind as in the plan review of performance-testing (there the third one is "endpoint characteristic"), so an AI critique can count both reviews together.

| Check | How to tell |
| --- | --- |
| Average vs percentile | the AI's "p95" equals the script's `avg_ms` |
| Label vs total | the value matches the Total row, not the label |
| setUp rows counted | the AI's samples / errors match the script run **without** the label filter |
| Time span | throughput = samples / the whole run vs the steady-state window; the AI does not say which |
| Units and fields | a factor of 1000 (ms / s); `Latency` or `Connect` used instead of `elapsed`; bytes vs KB |
| Users vs samples | thread counts from `max_threads`, not from the sample counts |
| Claimed trend | the per-window table shows it, or it does not |

Then the AI's **thresholds**: `Threshold (metric, value) | Verdict (proposed) | Reason`. Compare each one with the measured values and the project's pass criteria. A threshold that the measured baseline already breaks, or that no run comes near, says nothing.

## Optimisation check

For each optimisation the AI proposed: `Optimisation | Feasible / not applicable / hallucinated (proposed) | Evidence`.

- **Evidence from the code** ([CODE] `file:line`): does the thing to optimise exist, and is it where the time goes? Examples: a query built by string concatenation, a missing index on the searched column, state kept in memory that grows, a synchronous call on the event loop.
- **Evidence from the results:** is the endpoint it would speed up actually the slow one (p95 per label), and does the CPU or memory data point the same way?
- **Hallucinated:** the system has no such component, or the proposal contradicts its architecture (e.g. a connection pool for a single-file embedded database, a cache for data that changes in every request).

## Every reply has exactly this shape

1. Step name, one line (by name, never a code).
2. The step's output (statistics with commands, the saved AI output, the review tables).
3. **AI self-review:** score the process criteria of [../review-rubric-shared.md](../review-rubric-shared.md) and the step's table in [review-rubric.md](review-rubric.md) as `Criterion | Score (2/1/0/N/A) | Evidence | Action`, criteria named by their text, and end with `Gate: passed` or `Gate: blocked by <criterion name>`.
4. **Decisions needed** (issue, why the tester decides, options, recommendation) and **Next step**. Then stop.

## Red flags – stop and correct

| Thought | Reality |
| --- | --- |
| "The AI's numbers look right" | Check each one against the script. A fluent analysis is not a correct one |
| "Fix the wrong number in the AI output" | The output stays verbatim; the correction goes into the review table |
| "Give the AI the script table to save time" | Then its own reading is never tested; give it the raw files |
| "The report screenshot shows p95, use that" | Use the script on the raw file, with the command; the screenshot is only evidence |
| "This optimisation is standard, so it is feasible" | Feasible only with evidence in this system's code and results |

## Commits and AI-use log

Follow the project's commit convention: the statistics, the verbatim AI output, the misreading review and the optimisation check are separate commits. If the project keeps an AI-use log, add or update its entry in the same turn.
