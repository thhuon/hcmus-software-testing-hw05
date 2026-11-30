# AI Critique – HW05-AI (200–300 words)

| Student name | Student ID | Exercise |
| --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | HW05-AI |

<!-- One paragraph of 200–300 words that answers all 3 questions (brief §10); each point refers to a specific artifact (Artifact #n in AI-02, a review row of test-plans/design/<scenario>.md, a misinterpretation in analysis/ai_analysis_review.md):
     1. Where did the AI get something wrong, biased, or incomplete?
     2. Why did it fail to catch the issue?
     3. What principle have you learned about collaborating with AI during this assignment? -->

## Critique

The AI was rarely wrong about raw numbers; it was wrong about what the numbers meant and about what its own plans would do. In the Load plan, a plan-wide "status 200" assertion hid the `LOCKED (403)` message in the `.jtl`, and nothing stopped a run on a backend that had not been restarted (load.md §4.2 rows 2–3). The Stress plan kept Load's *Run Thread Groups consecutively*, so its five steps would never have overlapped (stress.md §4.2). For Spike and Soak it proposed criteria it had not tested: a recovery limit tighter than the base load's own spread, with no base-only control run, and a soak level taken from a 60 s hold that lasts only about 100 s (spike.md and soak.md §4.2). In Task 2 its samples, errors and means matched my statistics, but it misread nine points (ai_analysis_review.md §2). Its main causal claim, that the API slows after about 10.4k writes, was disproved by a control run with 10 582 writes and no slowdown; it called an 80 % drop "halves", read its own 0–9 bucket as "no write in flight", and loosened threshold T1 on the wrong cause. It missed these because my prompts and skills did not state the rules (a status check per step, a restart check, the project's meaning of "stable"), because it copied settings without saying so, and because in the runs it saw, write count and time grew together. The principle I learned is that in performance testing the AI's arithmetic is easy to verify but its explanations are not: I set the pass criteria before the run, recompute every figure from the raw `.jtl`, and accept a cause only after a control run that separates it from the alternatives.
