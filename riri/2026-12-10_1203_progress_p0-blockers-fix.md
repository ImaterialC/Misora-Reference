# Issue #78 P0 blockers implementation checkpoint

## Metadata
- Timestamp: 2026-12-10 12:03 WIB / 05:03 UTC
- Agent/model: Codex (GPT-6)
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`
- Head SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca` (implementation changes are currently uncommitted)
- Related issue/PR: Issue #78 / no PR yet
- Status: IN_PROGRESS

## Summary
- Implemented the macOS root alias exception with exact target and root ownership checks, canonicalized OS default temp/state/data locations, and added macOS to the existing CI OS matrix.
- Moved temporary v2.2 packs beneath `.riri-staging`, guarded numeric and metadata-derived folder names, and added coverage proving finalized output has no staging leak.
- Added external per-repository stage reservations, required ownership proof for markerless recovery, repaired first-publish rollback after the directory rename, and covered unowned/mismatched/forged-marker cases.
- Replaced current-template banner ledger equality with structural checks and threaded saved banner wording through verify, refresh, strip, and recovery.

## Exact Files Touched
- `.github/workflows/tests.yml`
- `src/riri_splitter/engine.py`
- `src/riri_splitter/repo_doc_banner.py`
- `src/riri_splitter/repo_handoff.py`
- `src/riri_splitter/repo_ledger.py`
- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/repo_scope.py`
- `src/riri_splitter/trash.py`
- `tests/test_repo_doc_banner.py`
- `tests/test_repo_handoff.py`
- `tests/test_repo_ledger.py`
- `tests/test_repo_publish.py`
- `tests/test_repo_scope.py`
- `tests/test_trash.py`

## Verification
- `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests` (PowerShell equivalent: set `PYTHONUTF8=1` and `PYTHONPATH=src`, then `py -3 -m compileall -q src/riri_splitter tests`) — passed, no output.
- Focused `unittest discover` results: `test_repo_scope.py` 28 passed / 5 skipped; `test_repo_publish.py` 32 passed / 3 skipped; `test_repo_ledger.py` 5 passed / 0 skipped; `test_repo_doc_banner.py` 18 passed / 0 skipped; `test_repo_handoff.py` 50 passed / 0 skipped; `test_trash.py` 21 passed / 9 skipped.
- `git diff --check` — passed, no output.
- The macOS-specific alias tests are present but skipped on this Windows host. Full suite has not run yet.

## Blockers / Next Step
- No blockers identified. Run the requested full unittest suite and final verification, review the strict allowlist, then commit/push the feature branch and open a draft PR.