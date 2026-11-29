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

**Account per iteration** (correction of §0, from the code): forgot-password and reset-password do not need the old password, and the login uses the `newPassword` that step 2 has just set. So the password a thread set in an earlier iteration never matters, and no variable has to carry it. The only rule is that **two threads must not use the same account at the same time** (the second forgot-password would overwrite the first thread's code). CSV sharing mode and number of rows: P2.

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

P2 by the agent (29/11/2026), **(proposed)** until the student confirms. All files UTF-8, comma-separated, first line = column names (CSV Data Set Config: *Ignore first line* = True, variable names empty so the header is used). Paths in the plans: `../data/<file>` (relative to `test-plans/`).

| File | Columns | Rows | Source | CSV Data Set Config |
| --- | --- | ---: | --- | --- |
| `users.csv` | `name`, `email`, `password` (used only to register), `new_password` (set by step 2, used by step 3) | 1 000 | Generated by `scripts/make-users-csv.py` (`w6.user0001@perf.test` …, reserved `.test` domain, no real person) | **setUp group:** own config, sharing *All threads*, *Recycle on EOF* = False, *Stop thread on EOF* = True (each row registered once). **Main group:** sharing *All threads*, *Recycle on EOF* = True, *Stop thread on EOF* = False |
| `products.csv` | `product_id`, `product_name`, `price`, `keyword` | 10 | The 5 seeded products (`backend/database.js` l. 97–101), 2 keywords each: one exact word, one variant (lower case, two words, Vietnamese with diacritics) | Sharing *All threads*, recycle True |
| `orders.csv` | `quantity` (1–3), `shipping_address` | 10 | Generic Vietnamese street addresses (no real person) | Sharing *All threads*, recycle True |

How the columns are used:

- Step 4 `GET /api/products?search=${keyword}` (*URL encode* on the parameter) · step 5 `GET /api/products/${product_id}` · step 6 body `{"id": ${product_id}, "name": "${product_name}", "price": ${price}, "quantity": ${quantity}}` · step 7 body `{"total_amount": ${__jexl3(${price} * ${quantity})}, "shipping_address": "${shipping_address}"}`. The client computes the total because the backend stores the total the client sends (HW04 BUG-11 / group issue #12); the plan sends the correct total.
- Each keyword returns its own product, so the search assertion can also check that `${product_id}` is in the result (stronger than "result not empty").

**Row counts – sources.** The brief (§6 Task 1) asks for CSV data but sets **no row counts**; the lecture ([SLIDE] p. 28) and the group README §7.5 do not either. Only the 5 products come from the system (seed). Everything else is agent judgement: 2 keywords per product, 10 order rows, and the account count. The **minimum** is fixed by the code: accounts ≥ the largest number of threads running at the same time (two threads on one account overwrite each other's reset code). The factor 3 is a safety margin chosen by the agent, and **1 000 is provisional**: it assumes up to ~333 threads, a guess made before any thread count was chosen. Final count: set from the largest thread count decided in L1 / ST1 / SP1 (student), then regenerate the file.

**Why a margin** (agent judgement): rows ≥ 3 × the largest thread count of any plan. With *All threads* sharing, every new iteration takes the next row; a row comes back only after all other rows were taken, so a thread still busy with row *k* would collide only if the other threads started ~1 000 iterations meanwhile. 1 000 rows cover up to 333 threads; if Stress / Spike need more, regenerate with `python3 scripts/make-users-csv.py <rows>` before the run (the setUp group registers whatever the file holds, ≈ 1 000 requests in a few seconds).

**Checked on 29/11/2026** against a fresh backend (Python + `urllib`, not JMeter): 10 accounts registered, then 10 iterations of steps 1–7, one per row of `products.csv` / `orders.csv`, all passing the §1 assertions; every keyword returned only its own product; orders 1–10 created.

## 5. Performance criteria

<!-- PLAN.md P3, [SLIDE] p. 27: metrics ([SLIDE] p. 9–10) and pass criteria per scenario, set before the runs. -->

| Metric | Load | Stress | Spike | Source of the value |
| --- | --- | --- | --- | --- |
| p95 response time (ms) | | | | |
| Error rate (%) | | | | |
| Throughput (req/s) | | | | |
| CPU / memory of the backend `node` process | | | | |
