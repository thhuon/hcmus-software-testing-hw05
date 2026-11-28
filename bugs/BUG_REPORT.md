# HW05 – Bug and Performance Issue Report

| Field | Value |
| --- | --- |
| SUT | EShop @ commit 85af3ba (`eshop-sut`), backend `http://localhost:3000` |
| Issue tracker | (PLAN.md S8 – to be confirmed) |
| Earlier bug reports matched | HW02 `../week02/bugs/BUG_REPORT.md` (group issues #1 … #41), HW04 `../week04/bugs/BUG_REPORT.md` |
| Reporter | HỒ THÙY HƯƠNG – 23120046 |
| Proof (Issues page) | (screenshot in `screenshots/`) |
| Count | Bugs: 0 · Performance issues: 0 |

## 1. Severity / priority scale

| Severity | Definition |
| --- | --- |
| Critical | Crash or the backend stops answering, data lost or corrupted under load, a main flow blocked |
| High | Error responses (5xx, wrong 4xx) or wrong data under load that the user cannot avoid |
| Medium | A performance target is missed (p95, error rate) or a rule is broken, with a workaround |
| Low | Minor latency or messages; no data impact |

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
