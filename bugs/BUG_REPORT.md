# HW05 – Bug and Performance Issue Report

| Field | Value |
| --- | --- |
| SUT | EShop @ commit 85af3ba (`eshop-sut`), backend `http://localhost:3000` |
| Issue tracker | [angquoc/software-testing-2026-HW02-group](https://github.com/angquoc/software-testing-2026-HW02-group/issues) – rules: group README §7.4 (HW05: template Bug report, platform API, title `[23120046][FR-xx][API][<scenario>] …`, labels incl. `hw: HW05`; defects already filed get a "HW05" comment) |
| Earlier bug reports matched | HW02 `../week02/bugs/BUG_REPORT.md` (group issues #1 … #41), HW04 `../week04/bugs/BUG_REPORT.md` |
| Reporter | HỒ THÙY HƯƠNG – 23120046 |
| Proof (Issues page) | `screenshots/issues_hw05_label.png` (Issues page filtered by `label:"hw: HW05"`), `screenshots/issue_119.png`, `screenshots/issue_14_hw05_comment.png` (public pages captured with headless Chromium, 01/12/2026) |

![Issues page filtered by label hw: HW05](screenshots/issues_hw05_label.png)

![Issue #119](screenshots/issue_119.png)

![HW05 comment on issue #14](screenshots/issue_14_hw05_comment.png)
| Count | Bugs: 1 (already filed in HW02: group #14, HW05 comment) · Performance issues: 1 (PERF-01 = group #119, new) |

## 1. Severity / priority scale

Severity from the group README §7.4: go through the questions in order, the first "yes" wins.

| Severity | Question |
| --- | --- |
| Critical | Does the backend stop, lose or corrupt data, or write wrong data when many users work at the same time? |
| High | Does an error response or a wrong function occur already at the expected load (Load scenario)? |
| Medium | Does the error appear only above the expected load (Stress, Spike), or is the latency over the agreed threshold at the expected load? |
| Low | Is it only slower than the threshold far above the expected load, with no error response? |

| Priority | Definition |
| --- | --- |
| High | Fix before the next release: blocks a main flow, money or security |
| Medium | Fix in the normal cycle |
| Low | Fix when convenient |

## 2. Overview

| Bug ID | Type (bug / performance) | Endpoint | Title | Found by (plan › sampler, scenario, load) | Evidence (`.jtl` rows, report) | Tracker | Severity / Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PERF-01 | performance | all W6 endpoints; slowest `POST /api/forgot-password`, `POST /api/reset-password`, `POST /api/checkout` | Throughput halves (275 → 134 req/s) and p95 rises from 7 to 249 ms after 75 s at 20 threads, with no error (SQLite write path); in Stress 143–147 req/s from 40 threads, p95 up to 1.5 s | Stress › `01`, `02`, `07`, `03` (20 → 100 threads); Spike (after the burst); Soak (20 threads, 15 min) | `results/stress/…jtl` from ≈ line 18 118; `results/soak/…jtl` from ≈ line 18 107; `reports/stress/`, `reports/soak/`; WAL check in `results/checks/` | [group #119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119) (30/11/2026) | Low / Medium (SV xác nhận) |
| #14 (HW02) | bug (functional, memory effect under load) | `POST /api/cart`, `POST /api/checkout` | Cart is not cleared after a successful checkout: under load the in-memory carts grow, RSS +0.55 MB/min | Soak › `06 Add to cart` (18 359 calls), 20 threads, 15 min | `evidence/soak/resources.csv`, `results/soak/…jtl` | [group #14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14) – [HW05 comment](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14#issuecomment-7284794199) (30/11/2026) | Medium (HW02, unchanged) |

## 3. Details

<!-- One section per bug: BUG-NN – title; environment; scenario and load; steps; expected; actual (values from the .jtl); screenshots; tracker link. -->

### PERF-01 – The SQLite write path slows the whole API after ≈ 75–120 s of sustained writes

| Field | Value |
| --- | --- |
| Issue title | `[23120046][FR-03][API][Soak] Throughput halves (275 → 134 req/s) and p95 rises from 7 to 249 ms after 75 s at 20 threads, with no error (SQLite write path)` |
| Labels | `severity: low`, `pool: A`, `platform: api`, `scenario: stress`, `scenario: spike`, `scenario: soak`, `hw: HW05`, `kind: performance` (+ `bug` from the template) |
| Feature | FR-03 Quên & đặt lại mật khẩu (pool A of the student, group README §1); every W6 endpoint is affected (one SQLite connection, `backend/database.js:5`) |
| Environment | EShop backend @ `85af3ba`, Node.js v22.22.1, `sqlite3` 6.0.1 (SQLite 3.46.1), JMeter 5.6.3 on the same laptop (HW05_Report.md §1) |
| Scenario and load | Stress 20 → 100 threads (`think_scale` 0.02); Spike 5 + 95 threads; Soak 20 threads, 15 min |
| Steps | Fresh backend; Soak plan for 180 s (`-Jduration=180`); `jtl_stats.py --window 5` (issue body) |
| Expected | No SRS performance requirement; test-design threshold: p95 ≤ 100 ms and 0 errors in every 60 s window at the maximum stable load (soak.md §2), throughput rising with the threads until saturation (stress.md §2) |
| Actual | Stress step 1: 272–277 req/s, p95 5–9 ms until 75 s, then 138–177 req/s; steps 2–5: 143.5–147.0 req/s, p95 581 → 1 499 ms. Spike: base p95 5 → 30 ms after the burst, not recovered in 180 s. Soak: 275.2 req/s, p95 7 ms until 75 s, then 134.0 req/s, p95 249 ms; CPU 28 → 13 %. 0 errors everywhere. WAL check: no drop with WAL (p95 14–19 ms), drop at 121 s without |
| Severity (SV xác nhận, 30/11/2026) | **Low**: group README §7.4 HW05 questions – no stop or data loss (1: no), no error response at the expected load (2: no; Load passes), no error above it and no latency over the threshold at the expected load (3: no), slower than the threshold only far above the expected load with no error response (4: yes; the drop starts at ≈ 275 req/s, the Load run offers 14 req/s) |
| Priority (SV xác nhận, 30/11/2026) | Medium: no main flow is blocked, but the sustainable capacity is half of what the first minute shows |
| Screenshots | `../evidence/soak/official_run_drop_jmeter_htop.png`, `../evidence/stress/official_run_step5_jmeter_htop.png`, `../evidence/stress/html_report_dashboard.png` (in the issue) |
| Tracker | [group #119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119), filed 30/11/2026 with the labels above, assigned to the student |

### #14 (HW02) – Cart is not cleared after checkout: HW05 evidence under load

| Field | Value |
| --- | --- |
| Existing issue | [group #14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14) `[23120046][FR-08][Web] Cart is not cleared after a successful checkout (3 lines left)` (open; HW04 comment of 17/11/2026). Rule: a defect already filed gets a comment, not a new issue (group README §7.4) |
| HW05 evidence | Soak, 20 threads, 15 min: 18 359 `06 Add to cart` calls, carts never cleared (`server.js:292–293`, `:297–309`); backend RSS 101–103 → 108.6 MB, +0.55 MB/min over minutes 2–15; no latency effect (`06` p95 44 ms) |
| Comment | [HW05 comment on #14](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14#issuecomment-7284794199) |
| Screenshot | `../evidence/soak/official_run_after_drop_jmeter_htop.png` (in the comment) |
| Tracker | comment posted 30/11/2026 |

