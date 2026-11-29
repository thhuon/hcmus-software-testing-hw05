# Workflow and endpoint groups

<!-- PLAN.md P1–P3. One end-to-end workflow shared by the Load, Stress and Spike plans (brief §5, §6 Task 1). Proposals of the agent are marked (proposed); the student decides. Lecture: [SLIDE] = S11.2_Performance Testing.pdf. -->

**Workflow:** W6 "Quên mật khẩu rồi mua", chosen by the student in the group sheet `HW05_Chon_workflow_Nhom.xlsx` (29/11/2026).

## 0. Check of the chosen workflow against the brief

Checked by the agent on 29/11/2026 against the brief, the group sheet and the backend code (`eshop-sut/backend/server.js`, `database.js`, commit `85af3ba`). Verdict: **valid**.

| # | Requirement | Source | W6 | Result |
| ---: | --- | --- | --- | --- |
| 1 | Auth-heavy group, login with account lockout in mind | Brief §5 | `POST /api/forgot-password` → `POST /api/reset-password` → `POST /api/login`: 3 auth requests per iteration; the lockout is triggered when a login fails (wrong or overwritten password) | Met |
| 2 | Read-heavy group (product listing / search, product detail) | Brief §5 | `GET /api/products?search=` + `GET /api/products/:id` | Met |
| 3 | Transactional group (add to cart, checkout / order creation) | Brief §5 | `POST /api/cart` + `POST /api/checkout` (writes an order to SQLite, returns `orderId`) | Met |
| 4 | Same end-to-end workflow for Load, Stress and Spike | Brief §6 Task 1 | One iteration of one virtual user runs all 7 requests; the 3 plans change only the thread group, timers and listener | Met |
| 5 | Data-driven with CSV | Brief §6 Task 1 | Accounts and new passwords, search keywords, product ids, order payloads | Met (files in P2) |
| 6 | Not the same workflow as another group member | Brief §5, sheet rule "differs in ≥ 2 of 3 groups" | Only other chosen row: W3 (register → login → profile; product detail + order detail; cart + checkout). W6 differs in auth-heavy (forgot / reset vs register / profile) and read-heavy (search vs order detail); transactional is the same. Also differs from W1 (the brief's example) in auth-heavy and read-heavy | Met |
| 7 | Task not too simple | Policies "Task Complexity" | Rated "Nặng" in the sheet: 3 dependent auth requests, the password changes every iteration | Met |
| 8 | Every endpoint exists and behaves as the sheet says | `server.js` | All 7 routes exist; the reset code is returned in the forgot-password response (`resetToken`, 4 digits); search builds the SQL by string concatenation (`'` → 500) | Met |

**Points the sheet does not mention** (from the code, to handle in P1–P2):

- The seed has only **2 users** (`admin@eshop.com`, `test@eshop.com`), but two threads must never use one account at the same time (the second forgot-password overwrites the first thread's code). → register the accounts from `data/users.csv` in a setUp Thread Group after every backend start. (The changing password itself is no problem: see §2 "Account per iteration".)
- `users.email` is **not UNIQUE**: registering the same e-mail twice adds a second row with its own password (login and forgot-password read only the first row with that e-mail), so a re-run without a restart mixes old and new accounts. → restart the backend (re-seed) before every run; this also clears the lockouts and the in-memory carts.
- A **locked account answers 403 even with the right password**, and a password reset does not unlock it (lock 180 s in the code, 30 s in the SRS; `+2` per failure, so the 2nd wrong password locks).
- `GET /api/products/:id` returns `200 {}` for an unknown id and the price as a string for even ids → the assertion must check the body, not only the status.
- The cart lives in server memory (`userCarts`) and is never cleared after checkout (HW04 BUG-13) → it grows with every iteration; watch the backend memory in the soak run (also noted for W1 in the sheet, applies to W6 too).
- Read requests are 2 of the 7 per iteration. Viewing 1–2 product details per iteration (as W1) would make the read-heavy group heavier: student decides in P1.

## 1. Endpoint groups

P1 design by the agent (29/11/2026), **confirmed by the student on 29/11/2026**: no deliberate wrong login in the measured workflow, think-time and timeouts as below, one product detail per iteration. Expected responses are taken from `backend/server.js` (lines in brackets), not from the API spec, because the load test must tell a correct answer from a wrong one.

| Group | Endpoint (method, path) | Auth | Request data (CSV column) | Assertion | Why this group |
| --- | --- | --- | --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password` | – | `email` | Status 200 **and** `$.resetToken` matches `^[0-9]{4}$` (l. 77–80) | Credential recovery: one SELECT + one UPDATE on `users` per call |
| Auth-heavy | `POST /api/reset-password` | – | `email`, `resetToken` (extracted), `newPassword` | Status 200 **and** `$.message` = `Password reset successfully` (l. 94–96; a wrong code gives 400 `Invalid token or email`) | Credential change: UPDATE `users` by e-mail + code |
| Auth-heavy | `POST /api/login` | – | `email`, `newPassword` | Status 200 **and** `$.token` exists; a 403 is reported as `LOCKED`, a 401 as `WRONG PASSWORD` (l. 40–64) | Authentication with the lockout counter (FR-02); issues a JWT |
| Read-heavy | `GET /api/products?search=` | – | `keyword` | Status 200, `Content-Type` JSON **and** `$[0].id` exists (the keywords in the CSV always match a product; a SQL error returns 500 HTML, l. 145–151) | Product search: `LIKE '%…%'` full scan of `products` |
| Read-heavy | `GET /api/products/:id` | – | `productId` | Status 200 **and** `$.id` = `${productId}` (an unknown id returns `200 {}`, l. 159–164) | Product detail by primary key |
| Transactional | `POST /api/cart` | Bearer token | `productId`, `name`, `price`, `quantity` | Status 200 **and** `$.message` = `Added to cart` (l. 290–295) | Writes the user's cart (kept in server memory) |
| Transactional | `POST /api/checkout` | Bearer token | `total_amount`, `shipping_address` | Status 200 **and** `$.orderId` > 0 (l. 297–309) | Creates an order: INSERT into `orders` |

Not asserted on purpose: the response time (judged with the p95 criteria of §5, so that the error rate counts only wrong answers) and the price type of even ids (a known functional defect; asserting it would turn 2 of 5 products into "errors" that say nothing about performance).

## 2. Workflow of one virtual user

Thread-group setting: *Action after a sampler error* = **Start Next Thread Loop**, so a failed step does not run the next steps with a missing code or token (otherwise one error becomes a chain of 401 / 403 errors and the error rate is inflated).

| # | Sampler (label in the `.jtl`) | Endpoint | Extracts / uses | Think-time before the next step |
| ---: | --- | --- | --- | --- |
| 0 | `00 setUp register` (setUp Thread Group, not in the measured results) | `POST /api/register` | every row of `users.csv` | – |
| 1 | `01 Forgot password` | `POST /api/forgot-password` | extracts `resetToken` (JSON Extractor `$.resetToken`, default `NOT_FOUND`) | 3–6 s (user opens the code) |
| 2 | `02 Reset password` | `POST /api/reset-password` | uses `resetToken`, `newPassword` | 1–3 s |
| 3 | `03 Login` | `POST /api/login` | extracts `token` (`$.token`, default `NOT_FOUND`) | 2–4 s |
| 4 | `04 Search products` | `GET /api/products?search=${keyword}` | – | 3–6 s (reads the result list) |
| 5 | `05 Product detail` | `GET /api/products/${productId}` | – | 3–6 s (reads the detail) |
| 6 | `06 Add to cart` | `POST /api/cart` | `Authorization: Bearer ${token}` | 4–8 s (opens the cart, types the address) |
| 7 | `07 Checkout` | `POST /api/checkout` | `Authorization: Bearer ${token}`, extracts `orderId` | – (pacing of the next iteration is set per scenario) |

- Think-time = Uniform Random Timer, one per step, with the delay read from properties (`${__P(think_scale,1)}` × base) so that Load, Stress and Spike keep the **same workflow** and change only the load profile (brief §6 Task 1). Base values above ≈ 20–40 s per iteration for one user. Final values per scenario: L1 / ST1 / SP1.
- `HTTP Header Manager`: `Content-Type: application/json` for the whole plan; `Authorization` only under samplers 6–7.
- Every request has a 5 s connect / 30 s response timeout, so a hung backend gives an error, not a stuck thread.

**Account per virtual user** (correction of §0, from the code; mechanism changed on 29/11/2026, see §4): forgot-password and reset-password do not need the old password, and the login uses the `new_password` that step 2 has just set, so no variable has to carry a password between iterations. The only rule is that **two threads must not use the same account at the same time** (the second forgot-password would overwrite the first thread's code). Each thread therefore keeps **one account for the whole run**: steps 1–3 read it with `${__CSVRead(../data/users.csv,1)}` (e-mail) and `${__CSVRead(../data/users.csv,3)}` (new password); `__CSVRead` gives every thread its own row the first time it reads the file and never moves it unless `next` is called (JMeter User's Manual §20.5.8).

## 3. Account-lockout behaviour

| Source | Rule |
| --- | --- |
| SRS FR-02 (`eshop-sut/README.md` l. 42) | 3 or more wrong passwords in a row → account locked for **30 s** |
| Code (`server.js` l. 40–62) | each wrong password adds **2** to `login_attempts` → locked at the **2nd** wrong password, for **180 000 ms (3 min)**; a locked account answers **403** even with the right password; a successful login resets the counter; a password reset does **not** unlock |
| Known defects (HW02 group repo) | [#90](https://github.com/angquoc/software-testing-2026-HW02-group/issues/90) threshold off by one · [#91](https://github.com/angquoc/software-testing-2026-HW02-group/issues/91) locked about 180 s instead of 30 s |

**When W6 can trigger it:** never with correct data, because step 3 always uses the password step 2 has just set. Under stress it happens when step 2 fails without stopping the loop (backend error, or two threads on one account): step 3 then sends a password the account does not have → 401, `+2`; a second time → locked for 3 min → every later login of that account gets 403 until the lock expires.

**Handling:**

1. **Prevent the chain:** *Start Next Thread Loop* on error (§2), so a failed reset never reaches the login.
2. **Make it visible:** the login assertion names the failure (`LOCKED` for 403, `WRONG PASSWORD` for 401). After each run, count the `03 Login` rows with code 403 in the `.jtl`; report the count per scenario (expected 0 under Load).
3. **Reset between runs** (brief §6 Task 1), documented in `evidence/lockout/`:
   1. before the reset, as admin, `GET /api/admin/users` → save the response (accounts with `login_attempts` > 0 or `locked_until` set);
   2. stop the backend by its PID, start `node server.js` again (the database is dropped and re-seeded: no account locked, carts empty);
   3. `GET /api/admin/users` again → every `locked_until` is `null`;
   4. the setUp Thread Group registers the test accounts again at the start of the next run.
4. **No deliberate wrong passwords** (student, 29/11/2026): they would mix functional lockout checks into the performance numbers. The lockout is handled by points 1–3 only.

## 4. CSV data files

P2 by the agent (29/11/2026), **confirmed by the student on 29/11/2026** (100 accounts, cap of 100 threads per plan, load raised mainly with `think_scale`). All files UTF-8, comma-separated. Paths in the plans: `../data/<file>` (relative to the `.jmx`; checked with JMeter 5.6.3, see below).

| File | Columns | Rows | Source | How the plans read it |
| --- | --- | ---: | --- | --- |
| `users.csv` (**no header line**) | 0 `name`, 1 `email`, 2 `password` (only to register), 3 `new_password` | **100** | Generated by `scripts/make-users-csv.py` (`w6.user001@perf.test` …, reserved `.test` domain, no real person) | **setUp group:** CSV Data Set Config, variable names `name,email,password,new_password`, *Ignore first line* = False, sharing *All threads*, *Recycle on EOF* = False, *Stop thread on EOF* = True → every row registered once. **Main groups:** `${__CSVRead(../data/users.csv,1)}` and `,3)` → one fixed account per thread |
| `products.csv` (header line) | `product_id`, `product_name`, `price`, `keyword` | 10 | The 5 seeded products (`backend/database.js` l. 97–101), 2 keywords each: one exact word, one variant (lower case, two words, Vietnamese with diacritics) | CSV Data Set Config, *Ignore first line* = True, sharing *All threads*, recycle True (a new row every iteration) |
| `orders.csv` (header line) | `quantity` (1–3), `shipping_address` | 10 | Generic Vietnamese street addresses (no real person) | Same as `products.csv` |

How the columns are used:

- Step 4 `GET /api/products?search=${keyword}` (*URL encode* on the parameter) · step 5 `GET /api/products/${product_id}` · step 6 body `{"id": ${product_id}, "name": "${product_name}", "price": ${price}, "quantity": ${quantity}}` · step 7 body `{"total_amount": ${__jexl3(${price} * ${quantity})}, "shipping_address": "${shipping_address}"}`. The client computes the total because the backend stores the total the client sends (HW04 BUG-11 / group issue #12); the plan sends the correct total.
- Each keyword returns its own product, so the search assertion can also check that `${product_id}` is in the result (stronger than "result not empty").

**Row counts – sources.**

| Value | Source |
| --- | --- |
| No row count required | Brief §6 Task 1 asks for CSV data only; the lecture ([SLIDE] p. 28), the SRS (`eshop-sut/README.md`, no non-functional requirement on users or response time) and the group README §7.5 give no number either |
| 5 products | System: the seed (`database.js`) |
| Accounts ≥ total threads of the plan | Code: two threads on one account overwrite each other's reset code; with `__CSVRead` each thread keeps one row, so **rows = threads is enough, no margin** (the first proposal, 1 000 rows with a ×3 margin, assumed a new row per iteration and was dropped on 29/11/2026) |
| **Cap of 100 threads per plan** (all thread groups together) → 100 accounts | Agent judgement, to be confirmed by the student: (1) JMeter and the backend share one laptop (group README §7.5), so fewer threads leave more CPU to the backend; (2) the load intensity is raised mainly with `think_scale` (less think-time), not with more threads: in a 4-thread probe with no think-time (29/11/2026, JMeter 5.6.3, `GET /api/categories`, informal, not a result of this homework) the backend answered ≈ 1 950 req/s at 1–2 ms, so a few dozen threads with short think-time already reach the backend's limit, while 100 threads with the 20–40 s think-time give a light, realistic load (≈ 0.23 req/s per user) |
| 10 keyword rows, 10 order rows | Agent judgement: enough variety; the row count does not change the load |

If a plan finally needs more than 100 threads (L1 / ST1 / SP1), regenerate once: `python3 scripts/make-users-csv.py <threads>`.

**Checked on 29/11/2026:**

- Data, against a fresh backend (Python + `urllib`, not JMeter): 10 accounts registered, then 10 iterations of steps 1–7, one per row of `products.csv` / `orders.csv`, all passing the §1 assertions; every keyword returned only its own product; orders 1–10 created.
- `__CSVRead`, with a 4-thread throw-away plan in JMeter 5.6.3 run from another directory: each thread kept the same row in every iteration (t1 → row 1 … t4 → row 4), and `../data/…` was resolved from the `.jmx` folder.

## 5. Performance criteria

P3 by the agent (29/11/2026), **(proposed)** until the student confirms; set before any run ([SLIDE] p. 27 "Identify the performance success criteria"). Metrics from [SLIDE] p. 9–10. Response times are per request (per sampler label) from the `.jtl`; CPU / memory of the backend `node` process from `scripts/monitor-backend.sh`.

**Why criteria are set here:** the lecture's process puts "determine performance criteria" before the runs ([SLIDE] p. 27); the group README §7.3 lists the pass thresholds ("ngưỡng đạt") as part of the `[T1][design]` step, and §7.4 rates latency "over the threshold you set" as a severity level. The brief does not ask for pre-set criteria: it asks for the **endurance threshold** found empirically (§6 Task 1) and for **thresholds suggested by the AI** from the `.jtl` logs (§6 Task 2); the criteria below are the yardstick for both (the AI's thresholds are compared with them in `analysis/ai_analysis_review.md`).

**What the sources give:** the brief, the SRS and the group README set **no** numeric target (the group README §7.4 only says that latency over "the threshold you set" is a medium-severity issue). The lecture gives user-tolerance figures: business performance suffers at **5.1 s** of delay for web applications and **3.9 s** for critical applications, most users leave after **8 s** ([SLIDE] p. 12); example test case "response time not more than **4 s**" ([SLIDE] p. 7). These figures describe the delay a **user** sees in a web application; using 3.9 s as the limit of **one API request** is the agent's mapping (each W6 step is one user action backed by one request), not a statement of the slide. Every other number below is agent judgement.

| # | Criterion | Load | Stress | Spike | Soak (endurance) | Source |
| ---: | --- | --- | --- | --- | --- | --- |
| C1 | p95 response time per request | ≤ 1 000 ms | marks the breaking step when > 3 900 ms | ≤ 3 900 ms during the burst | ≤ 1 000 ms | 3 900 ms: [SLIDE] p. 12 (critical applications), the hard limit. 1 000 ms: agent judgement — each W6 step is one user action backed by one request; a single-request API answering in 1–2 ms idle (4-thread probe, §4) should stay far below the 3.9 s limit at the expected load |
| C2 | Max response time | ≤ 3 900 ms | – (reported) | ≤ 8 000 ms | ≤ 3 900 ms | 3 900 ms and 8 s: [SLIDE] p. 12 |
| C3 | Error rate (failed assertions, all samplers) | **0 %** | marks the breaking step when > 1 % | ≤ 1 % during the burst, 0 % after it | **0 %** | 0 %: group README §7.4 rates any error at the expected load as `severity: high`, so the expected load must have none. 1 %: agent judgement |
| C4 | Throughput reached vs. throughput offered | ≥ 95 % | the step where it stops growing with the load = capacity | – | ≥ 95 % all along | Agent judgement. Offered = threads × 7 requests / (think-time + response time) per iteration; if the system keeps up, measured ≈ offered |
| C5 | Recovery after the burst | – | – | p95 back within 20 % of the pre-burst value ≤ 60 s after the burst ends | – | Agent judgement ([SLIDE] p. 22 "reaction to sudden large spikes") |
| C6 | Backend CPU (`node`, `pidstat`) | average ≤ 80 % of one core | 100 % of one core = saturated (Node.js runs the requests on one main thread) | reported | average ≤ 80 % | Agent judgement; [SLIDE] p. 7 "check CPU and memory usage … under peak load" |
| C7 | Backend memory (RSS) | reported | reported | reported | no steady growth: RSS at the end ≤ 1.2 × RSS after warm-up, else a leak candidate (the in-memory carts grow every iteration, HW04 BUG-13 / group #14) | Agent judgement; [SLIDE] p. 19 (endurance = expected load over a long period) |
| C8 | Lockout responses (`03 Login` with 403) | 0 | counted and reported | counted and reported | 0 | §3 point 2 |

**How the criteria are used:**

- **Load / Soak:** pass when every criterion of the column holds.
- **Stress:** the load rises in steps; the **breaking step** is the first step where C1 > 3 900 ms or C3 > 1 %. The **maximum stable load** is the last step before it that still meets the Load column; it is the starting point of the soak and of the endurance threshold (brief §6 Task 1: "maximum stable RPS, memory ceiling").
- **Spike:** pass when C1–C3 hold during the burst and C5 holds after it.
- A missed criterion is a finding, not a test error: it goes to the report §5–§6 and, if it is a real defect or a performance issue, to `bugs/BUG_REPORT.md` (group README §7.4 severity questions).
