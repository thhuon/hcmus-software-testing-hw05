# HW05-AI – Performance Testing on EShop

| Student name | Student ID | Class | Exercise |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW05-AI |

**Method:** the 7-step performance-testing process of the lecture ([SLIDE] S11.2 p. 26–30): identify the test environment (§1) → determine the performance criteria (§2.2) → plan and design (§2–§3) → configure the test environment (§1, §4) → implement the test design (§3) → run the tests (§4–§6) → analyze and retest (§7–§8).

**AI declaration:** I use AI tools for the following tasks, as recorded in the AI Audit Report (§12, [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md)) and [prompt_log.md](prompt_log.md).

## Table of Contents

1. [Environment and hardware](#1-environment-and-hardware)
2. [Workflow and performance criteria](#2-workflow-and-performance-criteria)
3. [Test plans and review of the AI-generated plans](#3-test-plans-and-review-of-the-ai-generated-plans)
4. [Execution and evidence](#4-execution-and-evidence)
5. [Results](#5-results)
6. [Endurance threshold](#6-endurance-threshold)
7. [AI analysis and misinterpretation hunt (Task 2)](#7-ai-analysis-and-misinterpretation-hunt-task-2)
8. [Continuous performance-testing proposal (Task 3)](#8-continuous-performance-testing-proposal-task-3)
9. [Bugs and performance issues](#9-bugs-and-performance-issues)
10. [Demo videos and Agent Skills](#10-demo-videos-and-agent-skills)
11. [AI Critique](#11-ai-critique)
12. [Appendix – AI Audit Report](#12-appendix--ai-audit-report)

## 1. Environment and hardware

<!-- PLAN.md Giai đoạn 0 (environment). Hardware screenshot: evidence/hardware/. Hostname must match the earlier homeworks (brief §11). -->

Raw command output: [evidence/hardware/hardware_spec.txt](evidence/hardware/hardware_spec.txt) (29/11/2026). Screenshot: [evidence/hardware/fastfetch.png](evidence/hardware/fastfetch.png) (`fastfetch`, taken by the student on 29/11/2026, prompt `hg@hg`). The load generator (JMeter) and the SUT run on the same laptop, so they share CPU and memory.

| Item | Value |
| --- | --- |
| Hostname / user | `hg` / `hg` |
| Machine | ASUSTeK Vivobook M6500QC (laptop) |
| OS / kernel | Ubuntu 26.04.1 LTS, Linux 7.0.0-44-generic |
| CPU (model, cores / threads) | AMD Ryzen 5 5600H with Radeon Graphics, 6 cores / 12 threads, 4.28 GHz boost (`fastfetch`; `lscpu` max 3301 MHz) |
| GPU | NVIDIA GeForce RTX 3050 Mobile + AMD Radeon Vega (integrated) – not used by the tests |
| RAM | 14.5 GiB usable (`MemTotal` 15 229 752 kB); swap 4 GiB. At the time of the screenshot other apps already used 7.57 GiB RAM (52 %) and 2.96 GiB swap (74 %): close them before the runs, since this background load lowers the threshold found in §6 |
| Disk | NVMe SSD 476.9 GB (HFM512GD3JX013N), `/` 89 GiB ext4, `/home` 251 GiB ext4 |
| Java | OpenJDK 25.0.5.1 |
| JMeter | Apache JMeter 5.6.3 (`~/opt/apache-jmeter-5.6.3`, SHA-512 checked) |
| SUT | EShop @ upstream commit `85af3ba`, backend `http://localhost:3000` (Node.js v22.22.1 + SQLite) |
| Resource monitor | `htop -p <backend pid>` (live, in the video frame, every run) + `scripts/monitor-backend.sh` (`pidstat` CPU / RSS of the backend every second → CSV, soak run) |

## 2. Workflow and performance criteria

<!-- Workflow and judging approach from test-plans/design/workflow.md (high level); parameter values per scenario from load.md / stress.md / spike.md with sources from sources.md. -->

Workflow W6 "Quên mật khẩu rồi mua" (group allocation sheet; check against the brief: `test-plans/design/workflow.md` §3).

### 2.1 Endpoint groups and workflow

### 2.2 Performance criteria

<!-- Metrics ([SLIDE] p. 9–10) and pass criteria per scenario, set before the runs ([SLIDE] p. 27). -->

| Metric | Load | Stress | Spike |
| --- | --- | --- | --- |
| p95 response time (ms) | | | |
| Error rate (%) | | | |
| Throughput (req/s) | | | |
| CPU / memory of the backend `node` process | | | |

## 3. Test plans and review of the AI-generated plans

| Scenario | Test plan | Threads | Ramp-up | Duration / loops | Think-time | Report view |
| --- | --- | ---: | ---: | --- | --- | --- |
| Load | `23120046_Load_<YYYYMMDD>.jmx` | | | | | |
| Stress | `23120046_Stress_<YYYYMMDD>.jmx` | | | | | |
| Spike | `23120046_Spike_<YYYYMMDD>.jmx` | | | | | |

### 3.1 Load

<!-- From test-plans/design/load.md: parameters + justification, review table (what the AI got wrong / missed, why: prompt quality, model limitation, endpoint characteristic, fix). -->

### 3.2 Stress

### 3.3 Spike

### 3.4 Account-lockout handling

<!-- Backend restarted before every run; 403 count per run from the .jtl. Full reset steps + evidence/lockout/ only for a run that had 403 logins (workflow.md §5). -->

## 4. Execution and evidence

| Scenario | Run (start – end, ISO) | Command | `.jtl` | HTML report | Screenshot (JMeter + htop) |
| --- | --- | --- | --- | --- | --- |
| Load | | | `results/load/` | `reports/load/` | `evidence/load/` |
| Stress | | | `results/stress/` | `reports/stress/` | `evidence/stress/` |
| Spike | | | `results/spike/` | `reports/spike/` | `evidence/spike/` |
| Soak | | | `results/soak/` | `reports/soak/` | `evidence/soak/` |

## 5. Results

<!-- Values computed from the raw .jtl logs, per endpoint (label) and in total. -->

| Scenario | Label | Samples | Error % | Avg (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Avg latency (ms) | Throughput (req/s) | Received (KB/s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

## 6. Endurance threshold

<!-- Endurance test ([SLIDE] p. 19: the expected load over a long period). Soak 10–15 min at sustained load (PLAN.md "Soak / endurance"): max stable RPS, memory ceiling, CPU, when errors / latency start to rise. -->

| Metric | Value | Source |
| --- | --- | --- |
| Max stable throughput (req/s) | | |
| p95 at that load (ms) | | |
| Memory ceiling of the backend process (MB) | | |
| CPU of the backend process (%) | | |

## 7. AI analysis and misinterpretation hunt (Task 2)

<!-- From analysis/ai_analysis.md and analysis/ai_analysis_review.md. -->

### 7.1 Thresholds suggested by the AI

### 7.2 Misinterpretations (correct value from the `.jtl`)

| # | AI statement | Correct value (from `.jtl`) | Why the AI was wrong |
| --- | --- | --- | --- |

### 7.3 Proposed optimizations: feasible or hallucinated

| # | Optimization proposed by the AI | Verdict | Reasoning (backend code / SQLite / Node.js) |
| --- | --- | --- | --- |

## 8. Continuous performance-testing proposal (Task 3)

<!-- Watch the SUT's commits → decide whether to run → run → compare p95 with the baseline → flag regressions. Flow chart (Mermaid) + trade-offs (cost, false alarms). -->

## 9. Bugs and performance issues

<!-- Summary of bugs/BUG_REPORT.md. -->

## 10. Demo videos and Agent Skills

| Video | Link | Length | Content |
| --- | --- | --- | --- |
| Task 1 demo (JMeter + resource monitor, own Vietnamese narration) | | | |
| Agent Skill demo | | | |

## 11. AI Critique

See [AI_Critique.md](AI_Critique.md).

## 12. Appendix – AI Audit Report

See [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md), [AI-03_AI_Disclosure_Form.md](AI-03_AI_Disclosure_Form.md), [AI-05_AI_Privacy_Checklist.md](AI-05_AI_Privacy_Checklist.md) and [prompt_log.md](prompt_log.md).
