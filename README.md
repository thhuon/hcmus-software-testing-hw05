# HW05-AI – Performance Testing on EShop

| Student name | Student ID | Class | Exercise | Submission file |
| --- | --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW05-AI | `23120046_HW05_AI_Performance_100_part1.zip` + `_part2.zip` (`results/`, `evidence/`) |

**AI declaration:** I use AI tools for the following tasks, as recorded in [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md) and [prompt_log.md](prompt_log.md).

**Public repository:** <https://github.com/thhuon/hcmus-software-testing-hw05> (test plans, data files, raw logs, HTML reports)

## 1. Endpoint groups and workflow

Workflow **W6 "Quên mật khẩu rồi mua"** (chosen in the group allocation sheet, not shared with another member; brief §5). The Load, Stress, Spike and Soak plans run the same iteration (brief §6 Task 1): forgot password → reset password → log in with the new password → search → product detail → add to cart → checkout.

| Group | Endpoints | Step in the workflow | CSV data |
| --- | --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password`, `POST /api/reset-password`, `POST /api/login` | 1–3 | e-mail, new password (an account is used by one thread at a time) |
| Read-heavy | `GET /api/products?search=`, `GET /api/products/:id` | 4–5 | search keyword, product id |
| Transactional | `POST /api/cart`, `POST /api/checkout` | 6–7 | product id / quantity, shipping address, total |

Details: [test-plans/design/workflow.md](test-plans/design/workflow.md).

## 2. Test summary report

<!-- Numbers from the raw .jtl logs (results/) — must match reports/ and HW05_Report.md. -->

| Scenario | Test plan | Report view | Threads / ramp-up / duration | Samples | Error % | Avg (ms) | p95 (ms) | Throughput (req/s) |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Load | [`23120046_Load_20261129.jmx`](test-plans/23120046_Load_20261129.jmx) | Summary Report | 50 / 50 s / 350 s, `think_scale` 1 | 4 655 | 0 | 2.4 | 5 | 13.3 |
| Stress | [`23120046_Stress_20261130.jmx`](test-plans/23120046_Stress_20261130.jmx) | Aggregate Report | 5 steps × 20 → 100 / 20 s per step / 400 s, `think_scale` 0.02 | 67 250 | 0 | 273.2 | 1 243 | 168.1 |
| Spike | [`23120046_Spike_20261130.jmx`](test-plans/23120046_Spike_20261130.jmx) | Response Time Graph | 5 base + 95 burst (60–90 s) / 5 s, 0 s / 270 s, `think_scale` 0.02 | 33 036 | 0 | 59.2 | 180 | 122.4 |
| Soak (endurance) | [`23120046_Soak_20261130.jmx`](test-plans/23120046_Soak_20261130.jmx) | Aggregate Graph | 20 / 20 s / 900 s, `think_scale` 0.02 | 128 554 | 0 | 68.7 | 243 | 142.8 |

Whole run, setUp samples excluded, computed from the raw `.jtl` with `jtl_stats.py --exclude '^00 '` (the same values as the HTML reports in [reports/](reports/)); per label: [HW05_Report.md §5](HW05_Report.md#5-results).

- Scenarios run: Load, Stress, Spike and Soak, one official run each on 30/11/2026, 0 failed samples and 0 refused logins in all four. **Load passes**; **Stress**: no breaking point up to 100 threads, saturation at 40 threads (≈ 146 req/s), maximum stable load 20 threads (266 req/s, p95 9 ms); **Spike**: 0 errors, but not recovered to the pre-burst level within 180 s (p95 5 → 30 ms); **Soak** fails the stable-window criterion (verdicts: the student, 30/11/2026)
- Endpoint groups covered: auth-heavy, read-heavy, transactional
- **Endurance threshold** (this machine, `hostname` = `hg`): 275 req/s with p95 7 ms holds only **75 s**; then the backend **sustains 134 req/s with 0 errors at p95 249 ms** for the rest of the 15 min; memory ceiling **108.6 MB** RSS (+0.55 MB/min); CPU **13 %** of one core after the drop (max 38 %). Cause: the synchronous SQLite write path (a WAL check removes the drop) (details: [HW05_Report.md §6](HW05_Report.md#6-endurance-threshold))
- Hardware: [HW05_Report.md §1](HW05_Report.md#1-environment-and-hardware) · screenshots [evidence/hardware/](evidence/hardware/)
- Bugs / performance issues: 1 performance issue, SQLite write path ([#119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119)); HW05 evidence added to the existing cart issue ([#14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14#issuecomment-7284794199)) ([bugs/BUG_REPORT.md](bugs/BUG_REPORT.md) · [GitHub Issues, label hw: HW05](https://github.com/angquoc/software-testing-2026-HW02-group/issues?q=label%3A%22hw%3A+HW05%22))
- Demo video (Task 1): https://youtu.be/XS2KQJ63i1o (27:36, unlisted, own Vietnamese voice; one video with the three official runs, timeline in [HW05_Report.md §10](HW05_Report.md#10-demo-videos-and-agent-skills))
- Main report: [HW05_Report.md](HW05_Report.md) · PDF: [pdf/](pdf/)

## 3. Agent Skills

**Skill demo video:** https://youtu.be/q6rgMV8Yvl0 (20:34, unlisted, Vietnamese subtitles; the read-heavy group of W6 from Workflow to Misreading hunt, timeline in [HW05_Report.md §10](HW05_Report.md#10-demo-videos-and-agent-skills))

The skills are generic (one per testing topic): the HW05 values they use are in [CLAUDE.md](CLAUDE.md). Overview: [skills/README.md](skills/README.md).

| Skill | Topic | Used for in HW05 |
| --- | --- | --- |
| [performance-testing](skills/performance-testing/SKILL.md) | Performance testing: workflow, CSV data, sourced parameters, plan, plan review by check runs, baseline, CLI run | Task 1 Stress, Spike and Soak plans generated from the reviewed Load plan; skill video on the read-heavy group of W6 |
| [analyzing-performance-results](skills/analyzing-performance-results/SKILL.md) | Performance log analysis: statistics with the dashboard's method (`scripts/jtl_stats.py`), AI analysis, misreading hunt, optimisation check | Task 2; skill video |
| [recording-test-demo-videos](skills/recording-test-demo-videos/SKILL.md) | Demo video | Task 1 demo video and the skill video |
| [git-commit-conventions](skills/git-commit-conventions/SKILL.md) | Version control | One commit per step (brief §12) |

## 4. Self-assessment

| No. | Criteria | Grade | Self-Assessed Grade |
| ---: | --- | ---: | ---: |
| 1 | Task 1 — Load testing | 30 | 30 |
| 2 | Task 1 — Stress testing | 20 | 20 |
| 3 | Task 1 — Spike testing | 20 | 20 |
| 4 | Task 2 — AI analysis + misinterpretation hunt (with correct values from raw logs) | 10 | 10 |
| 5 | Task 3 — Continuous Performance Testing proposal (G9.6) | 10 | 10 |
| 6 | Agent Skills | 10 | 10 |
| | **Total** | **100** | **100** |

## 5. Contents of this submission

| File / folder | Content |
| --- | --- |
| `HW05_Report.md` + `pdf/HW05_Report.pdf` | Main report: hardware, workflow, the 3 scenarios, endurance threshold, AI analysis review, continuous performance-testing proposal |
| `test-plans/` | JMeter test plans `23120046_{Load,Stress,Spike,Soak}_<YYYYMMDD>.jmx` |
| `test-plans/design/` | Workflow, parameters and review of the AI-generated plans per scenario |
| `data/` | CSV input data |
| `results/<scenario>/` | Raw `.jtl` logs (full); `results/checks/`: the check-run logs the Task 2 review uses |
| `reports/<scenario>/` | JMeter HTML report folders |
| `evidence/` | Hardware report, JMeter + resource-monitor screenshots per run, lockout reset steps (if a run had 403 logins), soak resource CSV |
| `analysis/` | Statistics of the four runs, the AI analysis of the `.jtl` logs (verbatim) with its session files, and its review (correct values, threshold verdicts, feasible / hallucinated optimizations) with its check script |
| `bugs/BUG_REPORT.md` + `bugs/screenshots/` | Bug / performance issue report + screenshots of the GitHub Issues page |
| `AI-02_AI_Audit_Report.md` (+ PDF), `AI_Critique.md` (+ PDF) | AI Audit Report, AI Critique (200–300 words) |
| `AI-03_AI_Disclosure_Form.md`, `AI-05_AI_Privacy_Checklist.md` | AI templates |
| `prompt_log.md` | Full AI interaction log |
| `skills/` + `CLAUDE.md` | Agent Skills + the HW05 project profile they read |
| `git_log.txt` | Git commit log |
| `pdf/` | PDF copies (with page numbers) of the report, README, AI Critique, AI-02, AI-03, AI-05, bug report, AI analysis and its review, prompt log |
| `…/skill-demo/` (`test-plans/`, `data/`, `results/`, `reports/`, `evidence/`, `analysis/`) | Agent Skill demo on the read-heavy group (not Task 1 results) |
