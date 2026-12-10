# PR #79 macOS CI and Audit Fixes — Final Report

- Timestamp: 2026-12-10 18:08 Asia/Bangkok / 11:08 UTC
- Agent/model: Codex, GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`
- Head SHA: `138838646dd9e2004f023f057243ce34418d20cc`
- Related: Issue #78; draft PR [#79](https://github.com/ImaterialC/Riri-the-splitter/pull/79)
- Status: `READY_FOR_REVIEW`

## Summary

- Retrieved the failed jobs and decoded logs for run 48478378619 using the connected GitHub integration. `gh run view 48478378619 --log-failed` could not run because GitHub CLI is not authenticated.
- All four original macOS jobs failed primarily because the verified `/var` symlink was allowed through the reparse check, then rejected as a non-directory based on `lstat`. The inventory path walker had the same gap. Related failures included repository clean, ledger, handoff, publish, and doc-banner paths; `test_t08_gui_join_refusal_parity_for_manifest_free_pack` failed because bounded manifest reading traversed `/var`. `test_t24_repo_pack_manifest_flag_and_snippets_and_zero_mutation_clipboard` caught `.git/objects/maintenance.lock` appearing during its snapshot.
- Updated verified macOS alias handling in publish, ledger, doc-banner, Trash, and inventory ancestor walkers. Other symlinks and reparse points remain rejected. Also narrowed crash-hook handling, skipped reservation JSON in ledger enumeration, guarded empty stage names, and disabled automatic Git maintenance in the affected test fixture.
- PR #79 remains a draft and has not been merged. Actions run [48529067823](https://github.com/ImaterialC/Riri-the-splitter/actions/runs/48529067823) finished successfully on attempt 3. All 12 Ubuntu, Windows, and macOS Python matrix jobs passed. macOS 3.12 and 3.15 were rerun after the original jobs were cancelled by GitHub scheduling; both reruns passed.

## Exact files touched

- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/repo_ledger.py`
- `src/riri_splitter/repo_doc_banner.py`
- `src/riri_splitter/trash.py`
- `src/riri_splitter/repo_inventory.py` — extra file required by CI evidence: its ancestor walker rejected `/var`
- `tests/test_repo_ledger.py`
- `tests/test_repo_inventory.py` — extra regression for the inventory path failure
- `tests/test_riri_gui.py` — fixture-only Git maintenance suppression for the snapshot failure

The three additional files (`repo_inventory.py`, `test_repo_inventory.py`, and `test_riri_gui.py`) are outside the original Issue #78 allowlist; each addresses or verifies a distinct macOS CI failure shown in run 48478378619.

## Verification

- `PYTHONUTF8=1 PYTHONPATH=src py -3 -m compileall -q src/riri_splitter tests` — passed.
- `PYTHONUTF8=1 PYTHONPATH=src py -3 -m unittest discover -s tests -v` — **498 tests, 43 skipped, 0 failures** (`OK (skipped=43)`), run locally on Windows. Darwin-only alias cases were skipped locally.
- `git diff --check` — passed; cached diff check also passed before commit.
- Focused suites: ledger 5 passed; inventory 74 run, 8 skipped; publish 32 run, 3 skipped; doc-banner 18 passed; Trash 21 run, 9 skipped; GUI 38 run, 1 skipped.
- GitHub Actions run 48529067823 — all **12/12** matrix jobs passed, overall conclusion `success`, run attempt 3.

## Blockers / next step

Review PR #79. No merge was performed.
