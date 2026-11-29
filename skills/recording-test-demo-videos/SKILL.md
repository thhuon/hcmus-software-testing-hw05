---
name: recording-test-demo-videos
description: Use when a tester must record a narrated demo video of their own testing work — automated scripts running end to end on several browsers with the HTML report, an Agent Skill used on a whole feature, or a fix made to AI-generated code — and needs the shot list, a narration outline in their language, the identity proof (face-cam or `whoami` / `hostname`), the recording setup, or a final check of the video against the assignment before uploading it as an unlisted YouTube video.
---

# Recording Test Demo Videos

**Topic:** Evidence videos of testing work. **Source:** [BRIEF] (the project's video requirements); codes in `../SOURCES.md`.

## Overview

A demo video is evidence that the tester did the work. It fails as evidence when a required element is missing (identity proof, a browser run, the report, the narrated fix) or when it looks staged (a replayed report, a synthetic voice where the tester's own voice is required). The cheapest way to get it right is to **record real work while doing it**, from a shot list written beforehand, and to check the cut against the requirements before uploading.

| Step | Output | Who does it |
| --- | --- | --- |
| Requirements | requirement checklist in the shot list | Agent from the project's brief |
| Shot list | scenes, what is on screen, narration points | Agent drafts, tester edits |
| Prepare | clean machine, data reset, recorder settings, dry run | Tester, with the agent's checklist |
| Record | raw recording(s) | **Tester only** |
| Cut and check | final video(s), timestamp of each requirement, upload | Tester cuts; agent checks the timestamps the tester gives |

**Core rule: the agent plans and checks; the recording, the voice and the upload are the tester's. Nothing in the video is staged: every run shown is a real run on the tester's machine.**

## Project context (read first)

Take these from the project's instructions or the assignment: how many videos and what each must show, minimum length, language of the narration, identity proof (face-cam, `whoami` + `hostname`, name on screen), whether a synthetic voice is allowed, hosting (e.g. YouTube unlisted), where the links go (README, report).

If two videos are required (e.g. "the skill used on a whole feature" and "a script running end to end with the report"), give **each video its own scene list and its own recording session**, numbered by video (1.1, 1.2 … / 2.1, 2.2 …), so neither video is a by-product of the other and the tester never has to map shuffled scene numbers to two cuts. Typical order: record the skill video while doing the feature; record the script video after the feature is done, at the feature's official run, so the report shown in the video is the report that is submitted (no later rerun of that feature).

## Requirements

List every requirement of every video as a checkbox with its source line from the brief, e.g. `[ ] ≥ 5 min`, `[ ] narrated in <language>, tester's own voice`, `[ ] whoami + hostname visible`, `[ ] all browsers run`, `[ ] HTML report opened, identity text visible`, `[ ] one fix to AI-generated code narrated`.

## Shot list ([templates/shot-list.md](templates/shot-list.md))

Write the shot list in the **narration language** (the tester reads it while recording), in plain words. One row per scene: `Scene | What you do (exact command / prompt / click) | What must be on screen | Narration points | Duration`; a requirements table maps every requirement to its scene numbers.

- Start with identity: terminal running `whoami` and `hostname` (or the face-cam), date and the project folder.
- Show the input before the output: the test cases / data file before the run, the AI prompt before the generated code.
- For the fix: the failing run → the line that was wrong → why the AI got it wrong → the fix (diff or commit) → the passing or correctly failing rerun.
- For a skill video: show the skill's files and the project configuration that makes it reusable first; then one scene per skill step with the exact prompt typed, the parts of the agent's reply (result, self-review, questions), the tester's decision and the step's commit; show the maintenance steps (review, fix, failure triage) as well as the generation steps.
- For multi-browser runs: run all browsers in one command and keep the terminal visible; then open each report and point at its title (identity + timestamp).
- Refer to scenes and requirements by what they show ("identity check at the start of each clip", "the official Load run"), not by codes; scene numbers are only row labels inside the scene table.
- Narration points are short bullets in the narration language, in the tester's words — what is happening and why — not a script to read, unless the tester asks for one. A requested voice-over script is a separate file with the same scene numbers and `⟨…⟩` for every value that only the recording session can give.

## Prepare (checklist for the tester)

- Close chats, mail, password managers, notifications; use a clean browser profile; hide personal bookmarks.
- Reset the test data so the run matches what the video says.
- Terminal and editor font ≥ 16 px; window size the recorder captures fully (e.g. 1920×1080); dark / light theme readable.
- Recorder (e.g. OBS): screen + microphone, test 10 s of audio; face-cam layer if used.
- Dry run of the whole shot list once without recording; note how long each run takes so waits can be cut later.

## Record

The tester records. Options the agent can suggest:

- **Narrate live** while working, or **record silently and add the voice-over afterwards** from the narration points (fewer retakes). Both use the tester's own voice.
- Pause the recorder during long AI generations or installs instead of cutting later.
- If a scene goes wrong, keep recording and redo that scene; cut later.

**Recording while working (the tester records the real work as it happens):** the agent's replies are part of the video. So during the work the agent **never asks whether the recorder is on, never reminds the tester to start or stop recording, and never waits for a "recording started" confirmation** — such a question in the middle of the flow spoils the take. The tester decides which steps are recorded and checks it themselves; the plan may mark those steps, but the agent does not act on the marks. All recording advice (settings, checklist, which steps) is given only when the tester asks for it or while planning (requirements, shot list, preparation), never inside a working step.

## Cut and check

1. The tester cuts waits and mistakes; runs, reports and the fix stay uncut enough to be credible (the command and its output in one continuous shot).
2. The tester gives the timestamps; the agent fills the check table in the shot list: `Requirement | Video | Timestamp | OK?`. Anything missing → re-record that scene only.
3. Upload as the project says (e.g. YouTube **Unlisted**); test the link in a private window; put the links where the project says.

## Every reply has exactly this shape

1. Step name, one line (by name, never a code such as V2).
2. The checklist, shot list or check table.
3. **AI self-review**: score the process criteria of [../review-rubric-shared.md](../review-rubric-shared.md) and the step's table of [review-rubric.md](review-rubric.md) as `Criterion | Score (2/1/0/N/A) | Evidence | Action`, each criterion named by its text, and end with `Gate: passed` or `Gate: blocked by <criterion name>`.
4. **Decisions needed** (when each video is recorded, live vs voice-over, which fix is narrated) and **Next step**. Then stop.

## Commits and AI-use log

Follow git-commit-conventions: `docs (video): add the shot list for <video>`, `docs (video): add the video links and requirement timestamps`. Raw video files are not committed (ignore `*.mp4`, `*.mov`, `*.mkv`). If the project keeps an AI audit log or a prompt log, add its entry in the same turn.

## Integrity

| Excuse | Reality |
|--------|---------|
| "Use a text-to-speech voice, it sounds cleaner" | When the project requires the tester's own voice, a synthetic voice makes the video invalid. |
| "Open yesterday's report, the run takes too long" | Show a real run; cut the waiting, not the run. |
| "The agent can write the narration word for word" | Narration points only, in the tester's words, unless the tester asks for a script. |
| "Identity proof can be added as a caption" | Show it live: the terminal command output or the face-cam. |
| "Fake a fix for the video" | Narrate a real fix from the review, with its commit. |
| "Ask the tester to confirm the recorder is on before the step" | When the tester records while working, a recording question inside the step spoils the take. Do the step; the tester handles the recorder. |
