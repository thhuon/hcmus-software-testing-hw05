# Testing skills – performance testing

Claude Code skills (Agent Skills format: one folder per skill, `SKILL.md` with `name` / `description` frontmatter). One skill per testing topic; each skill holds the whole technique as numbered steps, run one step per prompt. The skills hold no project values, so they can be reused on other endpoints and projects.

| Topic | Skill | Steps | Supporting files |
| --- | --- | --- | --- |
| Performance testing | [performance-testing](performance-testing/SKILL.md) | Workflow → Test data → Parameters → Generate the plan → Review the plan → Baseline → Official run (also: a new scenario of an existing workflow, from the reviewed plan) | `templates/scenario-design.md` |
| Performance log analysis | [analyzing-performance-results](analyzing-performance-results/SKILL.md) | Statistics → AI analysis → Misreading hunt → Optimisation check | `scripts/jtl_stats.py` (per-label statistics, errors, windows, resources; same method as the JMeter dashboard) |
| Demo video | [recording-test-demo-videos](recording-test-demo-videos/SKILL.md) | Requirements → Shot list → Prepare → Record (tester) → Cut and check | `templates/shot-list.md` |
| Version control | [git-commit-conventions](git-commit-conventions/SKILL.md) | Which repository → split work into commits → message format → commit and push (own repositories only; a shared repository keeps its own convention) | – |

Reused from earlier work: recording-test-demo-videos and git-commit-conventions (copied unchanged from the automation-testing homework), logging-ai-prompts (prompt log from the session transcript).

## Using the skills in a project

Install by symlink, either per project in `<project>/.claude/skills/<name>` or for every project in `~/.claude/skills/<name>`, pointing to the skill folder. Each skill reads its "Project context" from the project's `CLAUDE.md`; a value that is missing is asked once, and the agent proposes adding it to `CLAUDE.md`.

Knowledge sources and their codes: [SOURCES.md](SOURCES.md).

Every skill has a `review-rubric.md`: one table per step, criteria numbered 1, 2, 3 …, each M (must) or S (should) with how to check it. Scoring, the gate and the process criteria shared by all skills are in [review-rubric-shared.md](review-rubric-shared.md).

## Shared rules of every skill

- **One technique step per prompt.** Each step's input is the reviewed and committed output of the previous step.
- **The human decides** every parameter, verdict, threshold, severity and tracker action. The agent writes proposals marked `(proposed)`.
- **No fabricated evidence.** Runs, raw logs, reports, screenshots, recordings and narration come from the tester's machine and voice.
- **Commits** follow git-commit-conventions.
