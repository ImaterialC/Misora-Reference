# Issue #78 P0 blockers implementation plan

## Metadata
- Timestamp: 2026-12-10 11:41 WIB / 04:41 UTC
- Agent/model: Codex (GPT-6)
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base/head SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca` / `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`
- Related issue/PR: Issue #78 / none yet
- Status: PLANNING

## Summary
- Fix macOS system-root symlink handling while retaining rejection of user path links, and add `macos-latest` to the existing OS matrix.
- Guard v2.2 pack renames from numeric and metadata collisions by using an isolated temporary pack staging directory.
- Remove a verified first-publication destination during recovery when the pointer was not committed.
- Validate stored banner text structurally and carry exact prior wording through inspection, refresh, and recovery.
- Record external stage reservations before stage creation; require ledger, pending-publish, or valid-marker proof before recovery removes a markerless stage.
- Add focused regression coverage for all five fixes, then run the requested compile, full unittest suite, and diff whitespace check.

## Exact Files Planned
- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/repo_ledger.py`
- `src/riri_splitter/repo_scope.py`
- `src/riri_splitter/repo_handoff.py`
- `src/riri_splitter/repo_doc_banner.py`
- `src/riri_splitter/engine.py` (C1 only if required)
- `src/riri_splitter/trash.py` (C1 only if required)
- `.github/workflows/tests.yml`
- `tests/test_repo_publish.py`
- `tests/test_repo_ledger.py`
- `tests/test_repo_scope.py`
- `tests/test_repo_handoff.py`
- `tests/test_repo_doc_banner.py`
- `tests/test_trash.py` (C1 only if required)

## Verification
- `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests` — not run yet.
- `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v` — not run yet.
- `git diff --check` — not run yet.
- Baseline CI: no workflow runs were returned for base commit `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`; the tests workflow is active.

## Blockers / Next Step
- No blockers identified. Implement the scoped changes and tests, verify the allowlist, commit and push the feature branch, open a draft PR, then publish the final report.