# HW05-AI – Performance Testing on EShop

| Student name | Student ID | Class | Exercise | Submission file |
| --- | --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW05-AI | `23120046_HW05_AI_Performance_<grade>.zip` |

**AI declaration:** I use AI tools for the following tasks, as recorded in [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md) and [prompt_log.md](prompt_log.md).

**Public repository:** <https://github.com/thhuon/hcmus-software-testing-hw05> (test plans, data files, raw logs, HTML reports)

## 1. Endpoint groups and workflow

Workflow **W6 "Quên mật khẩu rồi mua"** (chosen in the group allocation sheet, not shared with another member; brief §5). The Load, Stress and Spike plans run the same iteration (brief §6 Task 1): forgot password → reset password → log in with the new password → search → product detail → add to cart → checkout.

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
| Load | `test-plans/23120046_Load_<YYYYMMDD>.jmx` | | | | | | | |
| Stress | `test-plans/23120046_Stress_<YYYYMMDD>.jmx` | | | | | | | |
| Spike | `test-plans/23120046_Spike_<YYYYMMDD>.jmx` | | | | | | | |
| Soak (endurance) | `test-plans/23120046_Soak_<YYYYMMDD>.jmx` | | | | | | | |

- Scenarios run: …
- Endpoint groups covered: auth-heavy, read-heavy, transactional
- **Endurance threshold** (this machine, `hostname` = `hg`): max stable RPS …, memory ceiling … MB, CPU …% (details: [HW05_Report.md §6](HW05_Report.md))
- Hardware: [HW05_Report.md §1](HW05_Report.md) · screenshots [evidence/hardware/](evidence/hardware/)
- Bugs / performance issues: … ([bugs/BUG_REPORT.md](bugs/BUG_REPORT.md) · GitHub Issues: …)
- Demo video: … (unlisted, own voice)
- Main report: [HW05_Report.md](HW05_Report.md) · PDF: [pdf/](pdf/)

## 3. Agent Skills

**Skill demo video:** …

The skills are generic (one per testing topic): the HW05 values they use are in [CLAUDE.md](CLAUDE.md). Overview: [skills/README.md](skills/README.md).

| Skill | Topic | Used for in HW05 |
| --- | --- | --- |
| performance-testing (to be written after the official Load run) | Performance testing: design, plan, review, run | Task 1 Stress, Spike and soak plans; skill video on the read-heavy group of W6 |
| analyzing-performance-results (to be written before Task 2) | Performance log analysis | Task 2; skill video |
| [recording-test-demo-videos](skills/recording-test-demo-videos/SKILL.md) | Demo video | Task 1 demo video and the skill video |
| [git-commit-conventions](skills/git-commit-conventions/SKILL.md) | Version control | One commit per step (brief §12) |

## 4. Self-assessment

| No. | Criteria | Grade | Self-Assessed Grade |
| ---: | --- | ---: | ---: |
| 1 | Task 1 — Load testing | 30 | |
| 2 | Task 1 — Stress testing | 20 | |
| 3 | Task 1 — Spike testing | 20 | |
| 4 | Task 2 — AI analysis + misinterpretation hunt (with correct values from raw logs) | 10 | |
| 5 | Task 3 — Continuous Performance Testing proposal (G9.6) | 10 | |
| 6 | Agent Skills | 10 | |
| | **Total** | **100** | |

## 5. Contents of this submission

| File / folder | Content |
| --- | --- |
| `HW05_Report.md` + `pdf/HW05_Report.pdf` | Main report: hardware, workflow, the 3 scenarios, endurance threshold, AI analysis review, continuous performance-testing proposal |
| `test-plans/` | JMeter test plans `23120046_{Load,Stress,Spike}_<YYYYMMDD>.jmx` (+ soak) |
| `test-plans/design/` | Workflow, parameters and review of the AI-generated plans per scenario |
| `data/` | CSV input data |
| `results/<scenario>/` | Raw `.jtl` logs (full) |
| `reports/<scenario>/` | JMeter HTML report folders |
| `evidence/` | Hardware report, JMeter + resource-monitor screenshots per run, lockout reset steps (if a run had 403 logins), soak resource CSV |
| `analysis/` | AI analysis of the `.jtl` logs and its review (correct values, feasible / hallucinated optimizations) |
| `bugs/BUG_REPORT.md` + `bugs/screenshots/` | Bug / performance issue report + screenshots of the GitHub Issues page |
| `AI-02_AI_Audit_Report.md` (+ PDF), `AI_Critique.md` (+ PDF) | AI Audit Report, AI Critique (200–300 words) |
| `AI-03_AI_Disclosure_Form.md`, `AI-05_AI_Privacy_Checklist.md` | AI templates |
| `prompt_log.md` | Full AI interaction log |
| `skills/` + `CLAUDE.md` | Agent Skills + the HW05 project profile they read |
| `git_log.txt` | Git commit log |
