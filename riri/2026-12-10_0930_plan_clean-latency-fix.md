# Plan: Fix Clean Output latency

## Metadata
- Timestamp: 2026-12-10 09:30 WIB / 02:30 UTC
- Agent/model: Codex GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/clean-output-latency-and-batch-trash` (to be created from `origin/main`)
- Base SHA: `ccbcb63433f11e1310fb01b3cbec069f06c2f7c8` (`v4.0.64`)
- Head SHA: `ccbcb63433f11e1310fb01b3cbec069f06c2f7c8` (planning)
- Related issue/PR: Issue #76; no open PRs found
- Status: `PLANNING`

## Summary
- Unify Repository Mode clean verification under the publish lock and pass verified ownership into READONLY clearing and Trash handoff, preserving refusal on modified/extra content.
- Run one Normal Mode clean plan for `--yes`; keep fast lstat/type/reparse checks and avoid redundant full ownership rendering immediately before removal.
- Add fail-closed `move_many_to_trash`, batch Windows capacity preflight and Shell dispatch, remove the ownership marker last, and harden POSIX destination allocation.
- Add focused regression tests for inspection/plan counts, batching and marker order, and modified/extra refusal.

## Exact Files Planned
- `src/riri_splitter/engine.py`
- `src/riri_splitter/repo_handoff.py`
- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/trash.py`
- `tests/test_riri_engine.py`
- `tests/test_repo_handoff.py`
- `tests/test_repo_publish.py`
- `tests/test_trash.py`

## Verification
- Planned commands (not yet run):
  - `PYTHONPATH=src py -3 -m compileall -q src/riri_splitter tests`
  - `PYTHONPATH=src py -3 -m unittest discover -s tests -v`
  - `git diff --check`
- Pass/fail/skip counts: not run at planning stage.

## Blockers / Next Step
- None identified. Implement on the dedicated branch, run the listed verification, push the branch without merging, then publish the final report.