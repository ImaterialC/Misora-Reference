# Plan: PR #77 audit fixes

## Metadata
- Timestamp: 2026-12-10 10:55 WIB / 2026-12-10 03:55 UTC
- Agent/model: Codex / GPT-6
- Target repo: ImaterialC/Riri-the-splitter
- Branch: `fix/clean-output-latency-and-batch-trash`
- Base SHA: `ccbcb63433f11e1310fb01b3cbec069f06c2f7c8`
- Head SHA: `f6112eee18997afcf4ded36b5fbeb74fdf0bbe4b` (before audit fixes)
- Related: Issue #76 / PR #77
- Status: PLANNING

## Summary
- Keep normal Clean Recycle Bin batches disjoint by batching only leaf part/file actions; remove intermediate directories one at a time after emptiness checks, then remove the root marker last.
- Reject ancestor/descendant pairs in `move_many_to_trash`, comparing normalized casefolded paths on Windows.
- Emit timestamped `[CLEAN] CleanPlan:` protocol lines from repository handoff Clean in both Full Integrity and AI-Only modes.
- Include unsupported filesystem errno values in POSIX no-replace rename handling.

## Exact Files Touched
- `src/riri_splitter/engine.py`
- `src/riri_splitter/trash.py`
- `src/riri_splitter/repo_handoff.py`
- `tests/test_riri_engine.py`
- `tests/test_trash.py`
- `tests/test_repo_handoff.py`

## Verification
- Planned: `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests`
- Planned: `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v`
- Planned: `git diff --check`
- No verification commands have been run for the audit-fix changes yet.

## Blockers / Next Step
- No blockers identified. Implement the approved allowlist, run all three requested checks, commit with `Part of #76`, push the PR branch, then publish a final report to `riri/` and update `LATEST.md`.