# HW05 – Bug and Performance Issue Report

| Field | Value |
| --- | --- |
| SUT | EShop @ commit 85af3ba (`eshop-sut`), backend `http://localhost:3000` |
| Issue tracker | [angquoc/software-testing-2026-HW02-group](https://github.com/angquoc/software-testing-2026-HW02-group/issues) – rules: group README §7.4 (HW05: template Bug report, platform API, title `[23120046][FR-xx][API][<scenario>] …`, labels incl. `hw: HW05`; defects already filed get a "HW05" comment) |
| Earlier bug reports matched | HW02 `../week02/bugs/BUG_REPORT.md` (group issues #1 … #41), HW04 `../week04/bugs/BUG_REPORT.md` |
| Reporter | HỒ THÙY HƯƠNG – 23120046 |
| Proof (Issues page) | (screenshot in `screenshots/`) |
| Count | Bugs: 0 · Performance issues: 0 |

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

## 3. Details

<!-- One section per bug: BUG-NN – title; environment; scenario and load; steps; expected; actual (values from the .jtl); screenshots; tracker link. -->
