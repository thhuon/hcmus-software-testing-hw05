# HW05 – Performance Testing: project profile for the testing skills

Skills are generic (one per testing topic). Every value that belongs to this homework is here; a skill reads it from this file.

## Assignment and policies

- Brief: `2026.HW05.Performance Testing_En.md` (+ `.pdf`; local Vietnamese translation `2026.HW05.Performance Testing_Vi.md`, not committed; course material, deleted before submission, PLAN.md "Dọn trước khi nộp") · task list and execution order `PLAN.md`. **Steps are named, never coded** (student 29/11): in PLAN.md, chat replies, design files and logs, refer to a step by its name ("AI generates the Load plan", "Load review", "official Load run"), not by short codes such as L1, P2, ST3.
- Lecture: `S11.2_Performance Testing.pdf` (course slide, git-ignored, not submitted), cited as `[SLIDE] p. N`: metrics p. 9–10 (CPU, memory, response time, throughput, latency / wait time, bandwidth, requests per second, error rate, transactions passed / failed), types p. 18–23 (load, endurance, stress, volume, spike, scalability), the 7-step process p. 26–30 (identify test environment → determine performance criteria → plan and design → configure test environment → implement test design → run tests → analyze and retest).
- Policies: `../___2026.Homework.Policies.md` (Task Complexity: a too-simple task caps the grade). Integrity: brief §11 (test-plan filenames, raw `.jtl` logs, demo video, hardware report are verified by the TAs; never edit a `.jtl` or an HTML report by hand, never fabricate a run).
- Tester: **HỒ THÙY HƯƠNG – 23120046** (CQ2023/3). Machine: `hostname` = `hg` (same as the HW04 videos, brief §11).

## Language

- Skills, `CLAUDE.md`, scripts, test plans, report and commit messages: English.
- `PLAN.md`: Vietnamese (as HW02–HW04). The course AI forms (AI-02, AI-03, AI-05) stay in Vietnamese.
- **Temporary Vietnamese reading copies** `<name>.vi.md` beside the English docs the agent wrote (still present: `bugs/BUG_REPORT.vi.md`, `analysis/{ai_analysis,ai_analysis_review}.vi.md`; the others were read and deleted by the student on 29/11): only for the student's review, **local only: git-ignored, never committed** (student, 29/11). The English file is the official one; when it changes, update its `.vi.md` at the same time. Delete a copy (and drop it from this list) once the student says they have read and approved that document.
- Demo video narration: the student's own voice, Vietnamese (brief §6 Task 1, §11). Planning files for the video (`demo/shot_list.md`, Vietnamese, skill recording-test-demo-videos) are local working files: git-ignored, deleted before submission.
- Verbatim records stay as they are: prompts, requirement quotes, API messages.

## System under test

- EShop, local copy `eshop-sut/` (git-ignored; copy from `../week04/eshop-sut`, upstream `ttbhanh/eshop-sut` commit `85af3ba`). **Backend API `http://localhost:3000`** (the load target) · Web `http://localhost:5173` · Admin `http://localhost:5174`.
- Requirement document: `eshop-sut/README.md`; API: `eshop-sut/api_specification.md`; backend code `eshop-sut/backend/server.js`, `database.js` (SQLite `backend/database.sqlite`).
- The backend drops and re-seeds the SQLite database at every start, so a fresh server = clean data and no locked accounts.
- Seed accounts and data: read them from `eshop-sut/README.md` / `backend/database.js`, never invent them.

## Endpoint groups and workflow (brief §5)

One end-to-end workflow shared by the three test plans (brief §6 Task 1). **Group allocation: W6 "Quên mật khẩu rồi mua", chosen by the student** in the group sheet `HW05_Chon_workflow_Nhom.xlsx` (no two members share a workflow: any two differ in at least 2 of the 3 endpoint groups). Do not send `.jmx`, CSV, prompts or skills to group members (brief §17).

One iteration: forgot password (get the code) → reset password → log in with the new password → search products → product detail → add to cart → checkout. Checked against the brief and the code on 29/11 (`test-plans/design/workflow.md` §0): covers the 3 endpoint groups, differs from the other chosen row (W3) in auth-heavy and read-heavy, rated "Nặng" in the sheet.

| Group | Endpoints (`backend/server.js`) | Notes |
| --- | --- | --- |
| Auth-heavy | `POST /api/forgot-password`, `POST /api/reset-password`, `POST /api/login` | The reset code comes from the forgot-password response. The old password is never needed (login uses the `newPassword` that the reset has just set), but two threads must not use one account at the same time: the second forgot-password overwrites the first thread's code (`test-plans/design/workflow.md` §2). FR-02 lockout: SRS says 3 wrong passwords in a row → 30 s; the code adds `login_attempts + 2` per failure (locks at the 2nd wrong password) for 180 000 ms (3 min) — check against the HW02 issues, record the reset steps (restart = re-seed) |
| Read-heavy | `GET /api/products?search=…`, `GET /api/products/:id` | Public, no token. Search builds the SQL by string concatenation (a keyword with `'` returns 500, group sheet) |
| Transactional | `POST /api/cart`, `POST /api/checkout` | `Authorization: Bearer <token>` from the login step. The cart is kept in server memory (`userCarts`) and not cleared after checkout (HW04 BUG-13), so it grows with every iteration (watch the memory in the soak run). Checkout stores the `total_amount` the client sends (HW04 BUG-11) and returns `orderId` |

Facts from the code that the test design must handle (`backend/server.js`, `database.js`):

- **Accounts:** the seed has only 2 users (`admin@eshop.com`, `test@eshop.com`). One account per thread → register the accounts from a CSV in a setUp Thread Group (`POST /api/register`, not part of the measured workflow) after a fresh start. `email` is not UNIQUE: registering the same e-mail twice adds a second row, so restart the backend (re-seed) before every run.
- **Reset code:** 4 digits, returned in the forgot-password response (`resetToken`); `reset-password` has no password rules (HW04 BUG-08), so any CSV password is accepted.
- **Products:** 5 seeded products (ids 1–5). `GET /api/products/:id` returns `200 {}` for an unknown id and the price as a string for even ids, so the assertion must check the body (e.g. `id` present), not only the status code.
- **Lockout:** a successful login resets the counter; a locked account answers `403` even with the right password, and a password reset does not unlock it.

## Performance-testing setup

- Tool: Apache JMeter 5.6.3 (default, brief §8), installed in `~/opt/apache-jmeter-5.6.3`, command `jmeter` (symlink in `~/.local/bin`); Java OpenJDK 25.0.5.1; no JMeter plugins installed. k6 optional (bonus).
- Test plans: `test-plans/23120046_{Load|Stress|Spike}_{YYYYMMDD}.jmx` (brief §6, §11 — the date is the day the plan is finalised; never rename a plan after its run). Soak / endurance plan: `test-plans/23120046_Soak_{YYYYMMDD}.jmx`.
- Data files (CSV, brief §6 Task 1): `data/` (e.g. `users.csv` credentials, `products.csv` ids / search keywords, `orders.csv` shipping payloads).
- Metrics reported ([SLIDE] p. 9–10): per label from the `.jtl` — samples, error rate, avg / p90 / p95 / p99 / max response time, latency, throughput (req/s), bandwidth (KB/s), transactions passed / failed; from the monitor — CPU and memory of the backend `node` process. Success criteria are set before the runs (PLAN.md "Tiêu chí hiệu năng", [SLIDE] p. 27).
- Report views: one distinct listener per plan, never repeated (brief §6 Task 1). Record which plan uses which view in `HW05_Report.md` §3.
- Raw logs: `results/<scenario>/<plan name>.jtl` (CSV format, full file). HTML dashboards: `reports/<scenario>/` (`jmeter -g <jtl> -o reports/<scenario>`). Run in CLI mode (`jmeter -n -t … -l … -e -o …`); the GUI is only for designing and for the video frame.
- Group README §7.5 (HW05 environment): only the backend is needed; lockout can also be cleared without a restart (`UPDATE users SET login_attempts=0, locked_until=NULL` on `backend/database.sqlite`, untested while the backend runs); the Web frontend keeps the cart in the browser and does not call `POST /api/cart`, so the plan calls a real backend endpoint that the Web flow skips — state this in the report; JMeter and the backend share this machine — state it as a limitation.
- Backend start / stop for a run: fresh start = re-seeded DB, no locked accounts, empty carts. Start it as a **simple command** after `cd`, so that `$!` is the node PID: `cd eshop-sut/backend` (own line) then `node server.js > /dev/null 2>&1 &` and `BPID=$!`; stop with `kill $BPID`, then check no `node server.js` is left whose cwd is `eshop-sut/backend`. Never `cd … && node … &` (backgrounds a subshell: `$!` is bash, node is left running — happened twice on 29/11) and never a `pkill` pattern (other node apps run on this machine). Resource log: `scripts/monitor-backend.sh evidence/<scenario>/resources.csv` (CPU %, RSS of the backend every second; Ctrl+C at the end of the run).
- **Demo video (brief §6 Task 1, §7, §11):** recorded **while the work is done**, not afterwards (student 29/11): one recording session per scenario, started at its first step (the AI generating that scenario's plan) and kept running through the AI generation, the review, the dry runs and the official run; cut later, never re-recorded. Video 1 = the three scenario clips cut and joined, ≥ 6 min. During runs: left the JMeter CLI terminal with `-Jsummariser.interval=5`, right `htop -p <backend PID>`; each session starts with `whoami && hostname && date`; voice-over added **after recording** in the student's own Vietnamese voice (silent takes, fastest); the narration file is written only when the student asks, after all recordings are done. Video 2 = the skills used end to end on one endpoint group, recorded last, after all skills are written (PLAN.md "Video skill"). **No recording questions** (student 29/11): the agent's replies are part of the recorded video, so the agent never asks whether OBS is on, never reminds the student to start or stop recording and never waits for a recording confirmation; the student checks the **[QUAY]** steps of PLAN.md themselves (skill recording-test-demo-videos, "Recording while working"). Recording schedule: `PLAN.md` §0 "Lịch quay video"; shot list `demo/shot_list.md`. The agent plans and checks timestamps; recording, voice and upload are the student's.
- Evidence: `evidence/hardware/` (screenfetch / `inxi` screenshot + spec table in the report), `evidence/<scenario>/` (screenshot of JMeter + `htop` on the backend `node` process in one frame, per run), `evidence/lockout/` (reset steps, only when a run had 403 logins; otherwise the report gives the 403 count = 0, student 29/11). Resource CSV (`scripts/monitor-backend.sh`) only for the soak; the other runs use the `htop` screenshot.
- Working file per scenario: `test-plans/design/<scenario>.md` (parameters chosen by the AI, review table "AI got wrong / why", fixes).

## Bug reports

- Report `bugs/BUG_REPORT.md`; screenshots `bugs/screenshots/`.
- Issue tracker: the **HW02 group repo `angquoc/software-testing-2026-HW02-group`** (`gh` account `thhuon`; student 29/11), rules in its README **§7.4** (HW05) and §4: template "Bug report" with platform "API (backend)"; title `[23120046][FR-xx][API][Load|Stress|Spike|Soak] <wrong behaviour or metric over the threshold>`; labels 1 `severity: *` + 1 `pool: *` + `platform: api` + ≥ 1 `scenario: *` + `hw: HW05` (+ `kind: performance` for a performance issue); no `technique: *`. Severity: README §7.4 question list (first "yes" wins).
- **Defect already filed** (HW02 / HW04 issues, e.g. #90, #91 lockout, #14 cart not cleared): no new issue — comment on it with "HW05", the scenario, thread count, `.jtl` rows and a screenshot (as HW04). Endpoints shared with other members' workflows (`/api/login`, `/api/cart`, `/api/checkout`): whoever hits it first files the issue, the others comment.
- Evidence in an issue: a JMeter listener / HTML report screenshot (+ resource monitor if resource-related), plan name, threads, ramp-up, run time, `.jtl` file and rows; reproduce a functional bug with one `curl` request. A false report (environment, wrong plan, overloaded machine): close as not planned with the reason.
- Proof for the submission: screenshot of the Issues page filtered by `label:"hw: HW05"` plus the commented issues.
- Reporter line: `HỒ THÙY HƯƠNG – 23120046`.

## Rules for this homework

- **One technique step per prompt, one commit per step**, pushed right away. **Message format: the group README §7.3** (student 29/11, replaces the git-commit-conventions format from commit `[setup]` onwards; earlier commits keep theirs): `[<scope>][<step>] <Verb> …`, English, imperative, no full stop. Scopes / steps: `[T1][design|data|env|video|bugs]` (Task 1 design, CSV data, environment, video links, bugs), `[Load|Stress|Spike|Soak][plan|review|run|result]` (AI-generated plan saved verbatim · reviewed plan + change table · `.jtl`, HTML report, screenshots, lockout reset · conclusion / threshold), `[T2][analysis|review|optimize]`, `[T3][proposal|flowchart]`; otherwise `[setup]`, `[skill]`, `[report]`, `[forms]` (AI-02, AI-03, AI-05, prompt log). Here `T1`–`T3` are the brief's Tasks 1–3 (a group convention), not names of PLAN.md steps. The rest of git-commit-conventions still applies (splitting, staging, separate commit for the student's corrections). Brief §12: at least one commit per scenario's test plan, the AI analysis and the continuous-testing proposal. **No `Co-Authored-By` trailer**. Remote `git@github-home:thhuon/hcmus-software-testing-hw05.git` (SSH alias `github-home`), branch `master`.
- **Sources of numbers** (student 29/11): a parameter value is justified by an **external, citable source** (tool documentation, the ISTQB CT-PT syllabus, vendor test guides such as Grafana k6, books; list and verbatim quotes in `test-plans/design/sources.md`), by the SUT code, or by a measurement. Design files (`workflow.md`, `load.md`, …) record decisions and are **never cited as the source** of a number, even when approved. A value no source gives is marked **assumption** and goes to the report's limitations.
- **The student decides** every parameter, verdict, threshold, severity and "why the AI missed it"; agent proposals are marked `(proposed)` (`(đề xuất)` in AI-02).
- **Review notes at fix time**: every correction of an AI-generated test plan goes into the scenario's design file review table in the same step; every AI misinterpretation of the metrics goes into `analysis/ai_analysis_review.md` with the correct value from the `.jtl`.
- **AI-02 row in the same turn as every artifact** (`AI-02_AI_Audit_Report.md` §3, Vietnamese as the course form), committed on its own (`[forms] Add AI-02 row for <artifact>`). Columns and wording as in HW04. Skill changes are `Artifact #Sn`. Small follow-up changes within one step (renames, table fixes, wording) go into that step's existing row, not a new row (student 29/11).
- Prompt log: `prompt_log.md`, filled with the `logging-ai-prompts` skill at the end of each work session.
- **Before submission**: delete the Vietnamese copies and the course materials (the brief `.md` / `.pdf`, the slide `S11.2_Performance Testing.pdf`) from the repository and the zip, and remove the references to them (PLAN.md "Dọn trước khi nộp").
