# PR #79 macOS CI and Audit Fixes — Final Report

- Timestamp: 2026-12-10 17:59 Asia/Bangkok / 10:59 UTC
- Agent/model: Codex, GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`
- Head SHA: `138838646dd9e2004f023f057243ce34418d20cc`
- Related: Issue #78; draft PR [#79](https://github.com/ImaterialC/Riri-the-splitter/pull/79)
- Status: `READY_FOR_REVIEW`

## Summary

- Retrieved the failed jobs and decoded logs for run 48478378619 using the connected GitHub integration. `gh run view 48478378619 --log-failed` could not run because GitHub CLI is not authenticated.
- All four original macOS jobs failed primarily because the verified `/var` symlink was allowed through the reparse check, then rejected as a non-directory based on `lstat`. The inventory path walker had the same gap. The related test failures included repository clean, ledger, handoff, publish, and doc-banner paths; `test_t08_gui_join_refusal_parity_for_manifest_free_pack` also failed because bounded manifest reading traversed `/var`. `test_t24_repo_pack_manifest_flag_and_snippets_and_zero_mutation_clipboard` caught a transient `.git/objects/maintenance.lock` from background Git maintenance during the tree snapshot.
- Updated the verified macOS alias handling in publish, ledger, doc-banner, Trash, and inventory ancestor walkers. Other symlinks/reparse points remain rejected. Also narrowed crash-hook handling, skipped reservation JSON in ledger enumeration, guarded absent stage names, and disabled automatic Git maintenance in that test fixture.
- PR #79 remains a draft and has not been merged. Follow-up Actions run 48529067823: all Ubuntu and Windows matrix jobs passed; macOS Python 3.10 and 3.13 passed; macOS Python 3.12 and 3.15 were still queued when this report was prepared. The full macOS matrix is therefore not yet complete.

## Exact files touched

- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/repo_ledger.py`
- `src/riri_splitter/repo_doc_banner.py`
- `src/riri_splitter/trash.py`
- `src/riri_splitter/repo_inventory.py` — additional file required by CI evidence: its ancestor walker rejected `/var`
- `tests/test_repo_ledger.py`
- `tests/test_repo_inventory.py` — additional regression for the log-confirmed inventory path failure
- `tests/test_riri_gui.py` — fixture-only Git maintenance suppression for the log-confirmed snapshot failure

The three additional files (`repo_inventory.py`, `test_repo_inventory.py`, and `test_riri_gui.py`) are outside the original Issue #78 allowlist. Each was necessary to fix or verify a distinct failure shown in run 48478378619.

## Verification

- `PYTHONUTF8=1 PYTHONPATH=src py -3 -m compileall -q src/riri_splitter tests` — passed.
- `PYTHONUTF8=1 PYTHONPATH=src py -3 -m unittest discover -s tests -v` — **498 tests, 43 skipped, 0 failures** (`OK (skipped=43)`). Run locally on Windows; Darwin-only alias cases were skipped.
- `git diff --check` — passed; cached diff check also passed before commit.
- Focused suites: ledger 5 passed; inventory 74 run, 8 skipped; publish 32 run, 3 skipped; doc-banner 18 passed; Trash 21 run, 9 skipped; GUI 38 run, 1 skipped.
- New GitHub Actions run 48529067823: 10 of 12 matrix jobs passed at report time, including macOS 3.10 and 3.13; macOS 3.12 and 3.15 remained queued.

## Blockers / next step

Wait for the queued macOS 3.12 and 3.15 jobs to complete, then review PR #79. No merge was performed.
