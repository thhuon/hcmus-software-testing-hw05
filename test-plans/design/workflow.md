# Workflow and endpoint groups

<!-- PLAN.md T1–T3. One end-to-end workflow shared by the Load, Stress and Spike plans (brief §5, §6 Task 1). Proposals of the agent are marked (proposed); the student decides. Lecture: [SLIDE] = S11.2_Performance Testing.pdf. -->

**Workflow:** W6 "Quên mật khẩu rồi mua", chosen by the student in the group sheet `HW05_Chon_workflow_Nhom.xlsx` (29/11/2026).

## 0. Check of the chosen workflow against the brief

Checked by the agent on 29/11/2026 against the brief, the group sheet and the backend code (`eshop-sut/backend/server.js`, `database.js`, commit `85af3ba`). Verdict (proposed): **valid**.

| # | Requirement | Source | W6 | Result |
| ---: | --- | --- | --- | --- |
| 1 | Auth-heavy group, login with account lockout in mind | Brief §5 | `POST /api/forgot-password` → `POST /api/reset-password` → `POST /api/login`: 3 auth requests per iteration; the lockout is triggered when a login fails (wrong or overwritten password) | Met |
| 2 | Read-heavy group (product listing / search, product detail) | Brief §5 | `GET /api/products?search=` + `GET /api/products/:id` | Met |
| 3 | Transactional group (add to cart, checkout / order creation) | Brief §5 | `POST /api/cart` + `POST /api/checkout` (writes an order to SQLite, returns `orderId`) | Met |
| 4 | Same end-to-end workflow for Load, Stress and Spike | Brief §6 Task 1 | One iteration of one virtual user runs all 7 requests; the 3 plans change only the thread group, timers and listener | Met |
| 5 | Data-driven with CSV | Brief §6 Task 1 | Accounts and new passwords, search keywords, product ids, order payloads | Met (files in T2) |
| 6 | Not the same workflow as another group member | Brief §5, sheet rule "differs in ≥ 2 of 3 groups" | Only other chosen row: W3 (register → login → profile; product detail + order detail; cart + checkout). W6 differs in auth-heavy (forgot / reset vs register / profile) and read-heavy (search vs order detail); transactional is the same. Also differs from W1 (the brief's example) in auth-heavy and read-heavy | Met |
| 7 | Task not too simple | Policies "Task Complexity" | Rated "Nặng" in the sheet: 3 dependent auth requests, the password changes every iteration | Met |
| 8 | Every endpoint exists and behaves as the sheet says | `server.js` | All 7 routes exist; the reset code is returned in the forgot-password response (`resetToken`, 4 digits); search builds the SQL by string concatenation (`'` → 500) | Met |

**Points the sheet does not mention** (from the code, to handle in T1–T2):

- The seed has only **2 users** (`admin@eshop.com`, `test@eshop.com`), but W6 needs one account per thread (the password changes every iteration; two threads on one account overwrite each other's reset code). → register the accounts from `data/users.csv` in a setUp Thread Group after every backend start.
- `users.email` is **not UNIQUE**: registering the same e-mail twice adds a second row with its own password (login and forgot-password read only the first row with that e-mail), so a re-run without a restart mixes old and new accounts. → restart the backend (re-seed) before every run; this also clears the lockouts and the in-memory carts.
- A **locked account answers 403 even with the right password**, and a password reset does not unlock it (lock 180 s in the code, 30 s in the SRS; `+2` per failure, so the 2nd wrong password locks).
- `GET /api/products/:id` returns `200 {}` for an unknown id and the price as a string for even ids → the assertion must check the body, not only the status.
- The cart lives in server memory (`userCarts`) and is never cleared after checkout (HW04 BUG-13) → it grows with every iteration; watch the backend memory in the soak run (also noted for W1 in the sheet, applies to W6 too).
- Read requests are 2 of the 7 per iteration. Viewing 1–2 product details per iteration (as W1) would make the read-heavy group heavier: student decides in T1.

## 1. Endpoint groups

| Group | Endpoint (method, path) | Auth | Request data (CSV column) | Assertion | Why this group |
| --- | --- | --- | --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password` | – | `email` | | |
| Auth-heavy | `POST /api/reset-password` | – | `email`, `resetToken` (extracted), `newPassword` | | |
| Auth-heavy | `POST /api/login` | – | `email`, `newPassword` | | |
| Read-heavy | `GET /api/products?search=` | – | `keyword` | | |
| Read-heavy | `GET /api/products/:id` | – | `productId` | | |
| Transactional | `POST /api/cart` | Bearer token | `productId`, `name`, `price`, `quantity` | | |
| Transactional | `POST /api/checkout` | Bearer token | `total_amount`, `shipping_address` | | |

## 2. Workflow of one virtual user

| # | Sampler | Endpoint | Extracts / uses | Think-time |
| ---: | --- | --- | --- | --- |
| 0 | setUp: register account (not measured) | `POST /api/register` | row of `users.csv` | – |
| 1 | Forgot password | `POST /api/forgot-password` | extracts `resetToken` | |
| 2 | Reset password | `POST /api/reset-password` | uses `resetToken`, `newPassword` | |
| 3 | Login | `POST /api/login` | extracts `token` | |
| 4 | Search products | `GET /api/products?search=` | – | |
| 5 | Product detail | `GET /api/products/:id` | – | |
| 6 | Add to cart | `POST /api/cart` | uses `token` | |
| 7 | Checkout | `POST /api/checkout` | uses `token`, extracts `orderId` | |

## 3. Account-lockout behaviour

<!-- SRS FR-02 vs backend/server.js; how the plans avoid or trigger it; reset steps between runs. -->

## 4. CSV data files

| File | Columns | Rows | Source | Sharing mode / recycle |
| --- | --- | ---: | --- | --- |

## 5. Performance criteria

<!-- PLAN.md T3, [SLIDE] p. 27: metrics ([SLIDE] p. 9–10) and pass criteria per scenario, set before the runs. -->

| Metric | Load | Stress | Spike | Source of the value |
| --- | --- | --- | --- | --- |
| p95 response time (ms) | | | | |
| Error rate (%) | | | | |
| Throughput (req/s) | | | | |
| CPU / memory of the backend `node` process | | | | |
