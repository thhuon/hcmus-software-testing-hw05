# AI Critique – HW05-AI (200–300 words)

| Student name | Student ID | Exercise |
| --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW05-AI |

<!-- One paragraph of 200–300 words that answers all 3 questions (brief §10); each point refers to a specific artifact (Artifact #n in AI-02, a review row of test-plans/design/<scenario>.md, a misinterpretation in analysis/ai_analysis_review.md):
     1. Where did the AI get something wrong, biased, or incomplete?
     2. Why did it fail to catch the issue?
     3. What principle have you learned about collaborating with AI during this assignment? -->

Word count: 288

## Critique

The AI was rarely wrong about raw numbers; it was wrong about what the numbers meant and about what its own plans would do. In the Load plan, a plan-wide "status 200" assertion hid the `LOCKED (403)` message in the `.jtl`, and nothing stopped a run on a backend that had not been restarted (load.md §4.2 rows 2–3). The Stress plan kept Load's *Run Thread Groups consecutively*, so its five steps would never have overlapped (stress.md §4.2). For Spike and Soak it proposed criteria it had not tested: a recovery limit tighter than the base load's own spread, with no base-only control run, and a soak level taken from a 60 s hold that lasts only about 100 s (spike.md and soak.md §4.2). In Task 2 its samples, errors and means matched my statistics, but it misread nine points (ai_analysis_review.md §2). Its main causal claim, that the API slows after about 10.4k writes, was disproved by a control run with 10 582 writes and no slowdown; it called an 80 % drop "halves", read its own 0–9 bucket as "no write in flight", and loosened threshold T1 on the wrong cause. It missed these because my prompts and skills did not state the rules (a status check per step, a restart check, the project's meaning of "stable"), because it copied settings without saying so, and because in the runs it saw, write count and time grew together. The principle I learned is that in performance testing the AI's arithmetic is easy to verify but its explanations are not: I set the pass criteria before the run, recompute every figure from the raw `.jtl`, and accept a cause only after a control run that separates it from the alternatives.

## Evidence (xoá trước khi nộp)

Collected by the agent from the review files, for the student's paragraph. Causes are the ones the student decided in each review table.

| Question | Evidence (ID + file) | Cause (prompt / model / data or endpoint) |
| --- | --- | --- |
| Where was the AI wrong, biased or incomplete? | Load plan: 8 findings, e.g. the plan-wide status assertion hid `LOCKED (403)` in the `.jtl` (row 2), nothing detected a backend that was not restarted (row 3), the reason for 50 users contradicted the design (row 6) – [load.md](test-plans/design/load.md) §4.2 | rows 3–5 prompt quality (row 5 also model limitation); rows 2, 6–8 model limitation; row 1 endpoint characteristic |
| | Stress plan: the copied plan ran the 5 steps one after another (`serialize_threadgroups`) – [stress.md](test-plans/design/stress.md) §4.2 row 1; Stress parameters: a criterion of 2 × `p95_base` = 4 ms, inside the 1 ms rounding (stress.md §6 R1) | prompt quality |
| | Spike / Soak judging: no base-only control, a recovery limit tighter than the base's own spread, a soak load taken from a 60 s hold that lasts only ≈ 100 s – [spike.md](test-plans/design/spike.md) §4.2 rows 1–2, [soak.md](test-plans/design/soak.md) §4.2 row 1 | prompt quality; endpoint characteristic |
| | Task 2: raw statistics right, but 9 misreadings; the main causal claim "slow after ≈ 10k commits" disproved by a run with 10 582 writes and no change; "halves" for −80 %; its own script bucket 0–9 read as "none" – [ai_analysis_review.md](analysis/ai_analysis_review.md) §2 rows 3, 4, 6 | data characteristic; model limitation |
| | Task 2 thresholds: T1 loosened on the wrong causal claim, T7 redefined "recovery" against the post-burst level – ai_analysis_review.md §1 | model limitation |
| Why did it miss it? | The prompt or skill did not state the rule (status checks, restart detection, overlapping steps, project definition of "stable"); the AI copied settings silently; it built a cause from two runs at the same rate; it summarised per minute and missed a 16 s RSS dip | (student) |
| What principle did I learn? | (student) | |
