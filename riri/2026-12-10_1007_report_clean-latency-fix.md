# Verification Report: Fix Clean Output latency

## Metadata
- Timestamp: 2026-12-10 10:07 WIB / 03:07 UTC
- Agent/model: Codex GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/clean-output-latency-and-batch-trash`
- Base SHA: `ccbcb63433f11e1310fb01b3cbec069f06c2f7c8` (`v4.0.64`)
- Head SHA: `f6112eee18997afcf4ded36b5fbeb74fdf0bbe4b`
- Related issue/PR: [Issue #76](https://github.com/ImaterialC/Riri-the-splitter/issues/76), [draft PR #77](https://github.com/ImaterialC/Riri-the-splitter/pull/77)
- Status: `READY_FOR_REVIEW`

## Summary
- Repository Mode non-dry-run Clean now emits its plan and executes from one inspection held under `_publish_lock`. Verified ownership is reused through READONLY preparation and Trash dispatch.
- Normal Mode `clean --yes` uses one plan; execution keeps fast type/reparse checks and avoids per-part manifest re-rendering and hashing.
- Added `move_many_to_trash` with per-volume Windows policy/capacity preflight, combined batch-size accounting, and one multi-path `SHFileOperationW` call. Clean batches eligible non-marker targets and moves the root marker last only after checking for remaining items.
- POSIX Trash moves use atomic no-replace renames; metadata cleanup only removes metadata created by the current operation.
- Safety regressions verify one lock-held Repository inspection, one Normal Clean plan, marker-last batch ordering, Windows batch source/capacity behavior, and exit-3 refusal of modified/extra Repository handoffs.

## Exact Files Touched
- `src/riri_splitter/engine.py`
- `src/riri_splitter/repo_handoff.py`
- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/trash.py`
- `tests/test_repo_handoff.py`
- `tests/test_riri_engine.py`
- `tests/test_trash.py`

## Verification
- `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests` — pass (exit 0).
- `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v` — 488 run, 0 failures, 0 errors, 39 skipped.
- `git diff --check` — pass (exit 0).
- The requested `py -3` launcher was attempted but this environment has no Python registered with that launcher; checks ran with the installed Python 3.12 interpreter. `LOCALAPPDATA` was pointed at a task-specific temporary profile under the permitted visualization workspace so ledger-dependent tests could run; that profile was removed afterward.
- Linux-specific Trash tests and Windows symlink/junction cases unavailable to this host were skipped. PR workflow `Riri Splitter checks` run `48461908989` was `in_progress` at report time; no combined commit statuses were reported yet.

## Blockers / Next Step
- No implementation blockers. Review PR #77 and its running CI result. The branch remains unmerged.