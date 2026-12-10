# PR #79 macOS CI and audit fixes — Progress

- Timestamp: 2026-12-10 17:27 Asia/Bangkok / 10:27 UTC
- Agent/model: Codex, GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`
- Current feature head: `b466c6a9f60c7d769cf1c68cda92d0dcb47a3d59` (follow-up changes uncommitted)
- Related: Issue #78; PR #79
- Status: `IN_PROGRESS`

## Summary

- `gh run view 48478378619 --log-failed` was attempted; `gh` is unauthenticated. Retrieved job status and every failed macOS job log through the connected GitHub integration.
- All macOS jobs (Python 3.10, 3.12, 3.13, 3.15) failed on `/var` ancestor validation. `repo_inventory.py` had the same missing verified-alias exception. Most test failures and errors stemmed from these guards rejecting `/var` as a directory; the log also showed two GUI helper test failures, one caused by bounded manifest reading through `/var`, the other by `.git/objects/maintenance.lock` appearing during the mutation snapshot.
- Fixed alias handling in publish, ledger, doc-banner, Trash, and inventory walkers; kept non-root symlink checks strict. Narrowed post-swap crash handling, skipped stage reservations in ledger enumeration, guarded empty stage names, disabled automatic Git maintenance in the GUI test fixture, and added an inventory path regression plus a returning-hook rollback regression.
- Focused tests pass: repo ledger 5; inventory 74 (8 skipped); publish 32 (3 skipped); doc banner 18; Trash 21 (9 skipped); GUI helpers 38 (1 skipped). Darwin-only checks skip on this Windows host.
- Full verification is currently running; no new commit or push has been made yet.

## Exact files touched

- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/repo_ledger.py`
- `src/riri_splitter/repo_doc_banner.py`
- `src/riri_splitter/trash.py`
- `src/riri_splitter/repo_inventory.py` — additional file justified by macOS CI logs rejecting `/var` in its ancestor walker
- `tests/test_repo_ledger.py`
- `tests/test_repo_inventory.py` — additional regression test for the log-confirmed inventory failure
- `tests/test_riri_gui.py` — test-fixture-only Git maintenance suppression, justified by the macOS zero-mutation snapshot failure

## Verification

- `PYTHONUTF8=1 PYTHONPATH=src py -3 -m compileall -q src/riri_splitter tests` — passed.
- Focused test commands were run for each listed test file; all counts above passed. Seven platform-specific skips in inventory, publish, Trash, and GUI cover Windows-only symlink support or macOS-only aliases.
- Full `PYTHONUTF8=1 PYTHONPATH=src py -3 -m unittest discover -s tests -v` — in progress.
- `git diff --check` — not yet run for the final patch.

## Blockers / next step

Finish the full suite and `git diff --check`, then commit with `Part of #78`, push the feature branch without merging, rerun PR CI through GitHub, and publish the final report.
