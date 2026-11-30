# Read-heavy workflow (skill demo) – high-level design

<!-- What this file is: the workflow of the skill demo (video 2, brief §7): the read-heavy endpoint group of W6 alone, tested with the performance-testing skill. It is shared by the Load, Stress and Spike plans in test-plans/skill-demo/. It holds no parameter values (users, ramp-up, durations, think-times, timeouts, row counts, tolerances): each scenario sets its own values in its design file (load.md, stress.md, spike.md in this folder), justified with test-plans/design/sources.md. Not part of Task 1: these plans and runs never replace the official Load, Stress, Spike and Soak runs. -->

**Endpoint group:** read-heavy, the steps "search products" and "product detail" of W6 (CLAUDE.md "Skill demo"; the student chose this group on 30/11/2026).

**Status:** the student approved this workflow on 01/12/2026, with both reasons for the restart in §3 (same starting conditions; the catalogue can be changed without a token). The approval covers the workflow and the approach below, **not any numeric value**; numbers are decided, with sources, in each scenario's parameters step.

## 1. The workflow of one virtual user

One iteration, in this order:

1. **Search products** by a keyword – `GET /api/products?search=<keyword>` (`backend/server.js:141–157`). The response is a list of products whose name contains the keyword.
2. **View a product** from the search result – `GET /api/products/:id` (`backend/server.js:159–165`), with the **id taken from the search response** of step 1 (the product the data row expects for that keyword).

Step 2 uses what step 1 returned (the product id), so a search that returns the wrong product or nothing makes step 2 meaningless: the iteration ends there (§3).

## 2. Coverage of the endpoint group

| Group | Steps | Why it belongs to the group |
| --- | --- | --- |
| Read-heavy | 1 (search), 2 (product detail) | Both are read-only queries on the product catalogue: each handler runs one `SELECT` on `products` and nothing else (`server.js:144`, `:153`, `:160`); this is the read-heavy part of W6 (`test-plans/design/workflow.md` §2) |

The other two groups of W6 (auth-heavy, transactional) are outside the skill demo by design: the brief §7 asks for the skill "end to end on a complete endpoint group", and this group is complete on its own because neither step needs a token or data from another group.

### 2.1 Why the skill's "no login and no writes" section applies (code check, 01/12/2026)

| Check | Code | Result |
| --- | --- | --- |
| No login needed | Neither route has the `authenticateToken` middleware (`server.js:141`, `:159`; the middleware is defined at `:100` and used e.g. at `:112`) | No token, no account |
| No writes on the path | Only `SELECT` in both handlers (`:144`, `:153`, `:160`); no `INSERT` / `UPDATE` / `DELETE` | The database does not change during a run |
| No server-side state that grows with requests | The only in-memory store is `userCarts` (`:14`), used by the cart routes only (`:286`, `:292`); the two handlers read `req` and the database only | Memory should not grow because of this workflow (still recorded in the runs) |

## 3. Design principles shared by the three plans

- **One workflow, three load profiles.** Load, Stress and Spike run these two steps unchanged; a plan changes only how many users run it, how fast and for how long, and which report view shows the result. Stress and Spike are built from the reviewed Load plan (CLAUDE.md "Skill demo").
- **One account per virtual user at a time – N/A.** Reason: no step logs in or uses a token (§2.1), so there is no per-user state that two virtual users could overwrite. The data file (keywords and expected products) is shared by all virtual users.
- **Realistic pace.** Users pause before each step (think-time), and the pause varies from user to user (MS p&p ch. 13). The pause values belong to each scenario.
- **Check the content, not only the status code.** Both endpoints can give a wrong answer with a success status: an unknown product id returns `200 {}` (`server.js:161`), and a search that matches nothing returns `200 []`. So the search step checks that the expected product is in the list, and the detail step checks that the body is the product that was asked for. Response time is not checked inside the plan; it is judged afterwards from the results.
- **A failed step ends the iteration.** A detail request with an id that search did not return would only add a follow-up error.
- **No request waits forever.** A request that gets no answer within a time limit counts as an error instead of blocking a virtual user.
- **Restarted backend before the baseline and the official run.** Not as a guard against stale accounts (there are none), but so that both runs start from the same conditions: the backend re-creates and re-seeds the `products` table at every start (`database.js:18`, seed `:96–103`). This matters because the catalogue can be changed without a token (`POST /api/products` at `server.js:167`, `PUT` at `:179`, `DELETE` at `:191`): if anything changed a product, the keywords would no longer return the products the assertions expect.
- **Run without the GUI.** Official runs use the JMeter CLI; listeners are used only to view the results afterwards (JMeter best practices §16.7).

## 4. Account lockout and fresh state – N/A

| Item | N/A because |
| --- | --- |
| Lockout rule (requirements vs code) | The rule exists only on `POST /api/login` (SRS FR-02; code in the login handler from `server.js:32`); no step of this workflow calls it (§2.1) |
| Named failure for a refused login, count of 403 after each run | No login request, so no 403 can come from a lock |
| Reset steps after a run | Nothing to reset: no account is created, locked or changed |
| Fresh-state check in setUp, "stale state" check of the review | No setUp requests: the workflow writes nothing, so a second run on the same backend meets the same data. The restart in §3 sets the starting conditions; it is not detected by the plan |

## 5. How the results are judged

The approach is fixed here; the tolerances, steps and durations are set in each scenario's design file, with their sources.

| Scenario | What is judged | In the skill demo |
| --- | --- | --- |
| Load | No errors at the expected load, and latency close to a single-user baseline measured on this machine just before the official run | Full review, baseline and official run |
| Stress | The load is raised step by step to find the saturation point (throughput stops rising) and the breaking point (first errors); the highest step that still behaves like the Load run is the maximum stable load | Plan generated and checked ("Same workflow" + one smoke run), not run officially |
| Spike | Errors during and after a sudden burst, and whether latency returns to its pre-burst level | As Stress |
| Soak | – | Not in the skill demo scope (CLAUDE.md "Skill demo") |

Latency is judged on percentiles, not averages (Google SRE ch. 4).

## 6. SUT behaviours that affect the design

- **Search builds its SQL by string concatenation** (`server.js:144`): a keyword with `'` breaks the query and returns 500 with an HTML body (`:146–149`). The keyword data must not contain it; the review uses such a keyword on purpose to show that the search assertion fails.
- **Search matches anywhere in the name** (`LIKE '%…%'`): a short keyword can return several products, so the assertion looks for the expected product in the list, not at a fixed position.
- **Prices of even ids come back as text** (`server.js:162`): a known functional defect, not checked by the plans because it says nothing about performance.
- **Unknown id → `200 {}`** (`server.js:161`): handled by the content check of step 2 (§3).
