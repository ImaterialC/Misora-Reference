# Issue #78 — P0 Blockers Fix: Final Report

- Timestamp: 2026-12-10 12:18 Asia/Bangkok
- Agent/model: Codex, GPT-6
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca` (`origin/main`, v4.0.65)
- Head SHA: `b466c6a9f60c7d769cf1c68cda92d0dcb47a3d59`
- Related: Issue [#78](https://github.com/ImaterialC/Riri-the-splitter/issues/78); draft PR [#79](https://github.com/ImaterialC/Riri-the-splitter/pull/79)
- Status: `READY_FOR_REVIEW`

## Summary

Implemented the five P0 fixes: verified macOS `/var`, `/tmp`, and `/etc` root aliases with stricter symlink checks and a macOS CI matrix job; collision-safe v2.2 slugs and isolated temporary pack staging; rollback of an initial publish interrupted after the directory rename; structural validation and exact saved-text handling for older doc banners; and durable external stage reservations with proof-based recovery that preserves unowned or mismatched markerless stages.

PR #79 is open as a draft and has not been merged. GitHub Actions run 48478378619 (`Riri Splitter checks`, run 651) was `in_progress` at the time of this report; CI results remain pending. The local full suite ran on Windows, so macOS-only alias checks were skipped locally and will run in the added macOS matrix jobs.

## Exact changed files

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

- `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests` — passed; no output.
- `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v` — **497 passed, 42 skipped, 0 failures** (`OK (skipped=42)`); Windows host.
- `git diff --check` — passed; no output.
- Focused test modules passed: `test_repo_scope.py` (28 run, 5 skipped), `test_repo_publish.py` (32 run, 3 skipped), `test_repo_ledger.py` (5 run), `test_repo_doc_banner.py` (18 run), `test_repo_handoff.py` (50 run), and `test_trash.py` (21 run, 9 skipped).

## Blockers / next steps

- Review PR #79 and wait for GitHub Actions, including the macOS matrix jobs. No merge was performed.
