# Workflow and endpoint groups

<!-- PLAN.md T1–T2. One end-to-end workflow shared by the Load, Stress and Spike plans (brief §5, §6 Task 1). Proposals of the agent are marked (proposed); the student decides. -->

## 1. Endpoint groups

| Group | Endpoint (method, path) | Auth | Request data (CSV column) | Assertion | Why this group |
| --- | --- | --- | --- | --- | --- |
| Auth-heavy | | | | | |
| Read-heavy | | | | | |
| Transactional | | | | | |

## 2. Workflow of one virtual user

| # | Sampler | Endpoint | Extracts / uses | Think-time |
| ---: | --- | --- | --- | --- |

## 3. Account-lockout behaviour

<!-- SRS FR-02 vs backend/server.js; how the plans avoid or trigger it; reset steps between runs. -->

## 4. CSV data files

| File | Columns | Rows | Source | Sharing mode / recycle |
| --- | --- | ---: | --- | --- |
