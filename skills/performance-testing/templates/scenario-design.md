# <Scenario> test – design and review

<!-- <Scenario> testing (<lecture reference>): <one-line definition>. Test plan: <plan file>. Method: <workflow file> (design principles, account lockout, how the results are judged). Every number is justified with a short name from <sources file>, with the code (file:line), with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value in the generated plan. *Final value* = the tester's decision in the review; a value without a source is marked **(assumption)**. All values are JMeter properties, so the plan file does not change between the baseline and the official run.

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Virtual users (threads) | | | |
| Test accounts | | | |
| Ramp-up | | | |
| Steady state | | | |
| Duration (`-Jduration`, includes the ramp-up) | | | |
| Loops | | | |
| Offered load (computed, not chosen) | | – | |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| <step 2> | | | |
| Sum per iteration | | – | computed |
| Distribution | | | |
| Think-time multiplier | | | |
| Pause between iterations | | | |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | | | |
| Response timeout | | | |
| Action after a sampler error | | | |
| Report view (listener) | | | |
| Console summary, dashboard granularity, report folder | | | |

## 2. Pass criteria

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |

Recorded, not judged: <as the tester decides>.

## 3. Baseline

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Threads | 1 | | |
| Think-time | none | | |
| Iterations | | | |
| Command | | | |

**Result** – run on <date, first – last sample>, <iterations>, <errors>; values from `jtl_stats.py` (command: …), checked against the HTML report, *Statistics*, *95th pct*:

| Label | Samples | p95_base (ms) | Max (ms) |
| --- | ---: | ---: | ---: |

## 4. Review of the AI-generated plan

### 4.1 Check runs

Every check of the skill's "Review the plan" table, run or marked N/A with the reason. Result = the command, what happened, and the run's time.

| Check | Result |
| --- | --- |
| Smoke | |
| One account per thread | |
| Think-time | |
| Assertions fail on wrong answers | |
| Lockout | |
| Stale state | |
| Run command | |
| Numbers | |
| Same workflow (new scenario only) | |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |

## 5. Official run

| Item | Value |
| --- | --- |
| Start – end (ISO) | |
| Before the run | backend restarted at …; results and reports folders empty |
| Command | |
| `.jtl` | |
| HTML report | |
| Screenshots | |
| Refused logins (403) | count; reset documented only if > 0 |
