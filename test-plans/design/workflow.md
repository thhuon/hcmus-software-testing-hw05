# Workflow W6 – high-level design

<!-- What this file is: the end-to-end workflow shared by the Load, Stress and Spike plans (brief §5, §6 Task 1), at a high level. It holds no parameter values (users, ramp-up, durations, think-times, timeouts, row counts, tolerances) and does not describe any plan file. Each scenario sets its own values in its design file (load.md, stress.md, spike.md), justified with test-plans/design/sources.md; the plans implement this workflow, this file does not depend on them. -->

**Workflow:** W6 "Quên mật khẩu rồi mua" (forgot password, then buy), chosen by the student in the group sheet `HW05_Chon_workflow_Nhom.xlsx` on 29/11/2026.

**Status:** the student approved this workflow on 29/11/2026. The approval covers the workflow and the approach below, **not any numeric value**; numbers are decided, with sources, in each scenario's review (student, 29/11/2026).

## 1. The workflow of one virtual user

One iteration, in this order:

1. **Forgot password** – the user asks for a reset code for their account.
2. **Reset password** – the user sets a new password with that code.
3. **Log in** with the new password – the user gets a session token.
4. **Search products** by a keyword.
5. **View a product** from the search result.
6. **Add the product to the cart** (logged in).
7. **Check out** – an order is created (logged in).

Each step uses what the previous one returned (the reset code, then the token), so a step that fails makes the rest of the iteration meaningless.

## 2. Coverage of the endpoint groups (brief §5)

| Group | Steps | Why it belongs to the group |
| --- | --- | --- |
| Auth-heavy | 1–3 (forgot password, reset password, login) | Credential recovery, credential change and authentication, including the account-lockout rule of the login |
| Read-heavy | 4–5 (search, product detail) | Read-only queries on the product catalogue |
| Transactional | 6–7 (add to cart, checkout) | Writes the user's cart and creates an order |

## 3. Check against the brief and the group rules

Checked on 29/11/2026 against the brief, the group sheet and the backend code.

| Requirement | Source | Result |
| --- | --- | --- |
| Auth-heavy group, with the account lockout in mind | Brief §5 | Met (steps 1–3; lockout handled in §5 below) |
| Read-heavy group | Brief §5 | Met (steps 4–5) |
| Transactional group | Brief §5 | Met (steps 6–7) |
| Same end-to-end workflow in Load, Stress and Spike | Brief §6 Task 1 | Met: the three plans run this workflow unchanged; only the load profile and the report view differ |
| Data-driven with CSV | Brief §6 Task 1 | Met: accounts, search keywords / products and order data come from CSV files in `data/` |
| Not the workflow of another group member | Brief §5, group sheet | Met: the only other chosen workflow (W3) differs in the auth-heavy and read-heavy groups |
| Not too simple | Homework policies, "Task Complexity" | Met: three dependent auth steps, the password changes in every iteration |
| Every step exists in the SUT | Backend code | Met: all seven endpoints exist |

## 4. Design principles shared by the three plans

- **One workflow, three load profiles.** Load, Stress and Spike run the same steps; a plan changes only how many users run it, how fast and for how long, and which report view shows the result (brief §6 Task 1).
- **One account per virtual user at a time.** Two users on one account would overwrite each other's reset code. The test accounts are created before the measured part, because the seeded database has almost no users.
- **Realistic pace.** Users pause between steps (think-time), and the pause varies from user to user (MS p&p ch. 13). The pause values belong to each scenario.
- **Check the content, not only the status code.** Some wrong answers come with a success code (for example an unknown product returns an empty object), so every step checks what the response contains. Response time is not checked inside the plan; it is judged afterwards from the results.
- **A failed step ends the iteration.** The next steps would only add follow-up errors (and a login with a password that was never set would count towards the lockout).
- **No request waits forever.** A request that gets no answer within a time limit counts as an error instead of blocking a virtual user.
- **Fresh backend before every run.** Restarting the backend re-creates the database, clears the lockouts and empties the carts kept in memory; registering the same e-mail twice is accepted by the SUT (group issue #48), so a run on an old database would mix old and new accounts.
- **Run without the GUI.** Official runs use the JMeter CLI; listeners are used only to view the results afterwards (JMeter best practices §16.7).

## 5. Account lockout

- **Rule:** the login locks an account after repeated wrong passwords, and a locked account is refused even with the right password; resetting the password does not unlock it. The code locks sooner and for longer than the SRS says (group issues #90, #91).
- **When W6 can trigger it:** never with correct data, because the login always uses the password set in the step before. Only a failed reset followed by a login could do it, and the workflow stops the iteration instead (§4).
- **Handling:**
  1. *Prevent*: a failed step ends the iteration; no deliberate wrong passwords (student, 29/11/2026).
  2. *Make it visible*: a refused login is reported under its own name and counted after every run.
  3. *Reset*: the backend is restarted before every run. Only when a run had refused logins are the reset steps done and documented in `evidence/lockout/` (the brief asks for it "when Stress/Spike runs trigger the lockout"); otherwise the report gives the count (zero) as the evidence.

## 6. How the results are judged

The approach is fixed here; the tolerances, steps and durations are set in each scenario's design file, with their sources.

| Scenario | What is judged |
| --- | --- |
| Load | No errors at the expected load, and latency close to a single-user baseline measured on this machine before the official runs |
| Stress | The load is raised step by step to find the saturation point (the server stops keeping up) and the breaking point (the first errors); the highest step that still behaves like the Load run is the maximum stable load |
| Spike | Errors during and after a sudden burst, and whether latency returns to its pre-burst level |
| Soak | At the maximum stable load: no errors, and the endurance threshold in numbers (maximum stable request rate, memory ceiling and trend, CPU) as the brief asks |

Latency is judged on percentiles, not averages (Google SRE ch. 4).

## 7. SUT behaviours that affect the results

- The cart is kept in server memory and is not cleared after checkout (group issue #14): memory can grow with every iteration; it is watched in the soak run.
- Product prices come back as text for some products: a known functional defect, not checked by the plans because it says nothing about performance.
- The same e-mail can be registered twice (group issue #48): handled by restarting the backend before every run.
