# Slice 2C Hardening & macOS CI Recovery Report

## Metadata
- **Date/Time:** 2026-12-14 17:45 WIB (10:45 UTC)
- **Agent / Model:** Antigravity
- **Target Repo:** `ImaterialC/Riri-the-splitter`
- **Branch:** `feat/gui-v4.1-ci-mirror-workspace`
- **Base SHA (`origin/main`):** `831c3d87683a829404791e4dfbf9c84654531ae9`
- **Previous Head SHA:** `13f6637e22017db26f1370386964c5560ac380e4`
- **Head SHA:** `3050f7a3b2eda346c625716d95ac4cfbb9adc7d9`
- **Related Issue / PR:** Issue #92 / Draft PR #95 (`issuecomment-7688879145`)
- **Status:** `READY_FOR_REVIEW`

## Summary
- **macOS `/var` -> `/private/var` OS-owned alias & containment:** Updated `_directories()` and `inspect_repository()` in `src/riri_splitter/repo_ci_workflow.py` to permit only `is_verified_macos_root_symlink()` from `repo_scope.py` while checking canonical containment after lexical directory verification (keeping arbitrary symlinks, junctions, and hardlinks fail-closed) and updated `tests/test_riri_gui.py` temp fixtures to `.resolve(strict=True)`.
- **Dynamic min-height floor & layout stability:** Reduced `ScrollableFrame` `initial_height` to `160` and `LogDrawer` text `height` to `6`, added coalesced `after_idle` geometry-floor recalculation (`_schedule_geometry_floor_update` / `_apply_responsive_window_geometry`) across `LogDrawer.set_expanded`, `_switch_workspace`, `_toggle_ci_budgets`, and `WrappingButtonBar` row changes without recursive `update()` in `<Configure>`.
- **macOS Aqua Tk modal, startup, callback & wheel hardening:** Added shared non-blocking bounded modal grab helper (`_present_modal_dialog` / `_release_modal_dialog`), explicit `startup_complete` marker, central `after()` callback registry cancelled in `_destroy_window()`, independent row-frame `WrappingButtonBar` (plus wrapping `profile_preset_bar`, `ci_util_bar`, `row0`, and `secret_ctl`), coalesced `<Configure>` wraplength/scrollregion guards, and scoped `ScrollableFrame` wheel bindtags without `bind_all`/`unbind_all`.
- **GUI safety, identity, cancellation & lifecycle hardening:**
  - Enforced strict canonical allowlist grammar in `_assert_safe_preview_argv()` and `assert_safe_subprocess_args()` rejecting argparse long-option abbreviations (`--repo-mod`, `--include-sens`), `-o`, `--max-file-mb=0`, duplicates, and unexpected positionals.
  - Invalidated `_ci_repo` immediately on `ci_repo_path` edits, refresh start, and `ci_inspect_error`; bound CI plan/review/apply and Clean review to immutable `_CIOperationIdentity` / root+mode checks.
  - Added single-terminal-outcome `SUCCESS | FAILED | CANCELLED` emission with owning `operation_id` release of `busy`, dispatch-time capture in `banner_worker`, `stdin=subprocess.DEVNULL` on `_run_engine`, tracked child process termination/bounded reap on shutdown, and uninstall refresh cancellation + Step 2 `_refreshing` lock.
  - Preserved `stale_previously_warned` secret-warning obligation across config edits and incomplete previews until a fresh complete preview resolves it.
  - Added scrollable untruncated `CleanPlanSheet` and separate persistent `ci_partial_write_notice` surviving post-apply refresh.
  - Preserved `repo_use_root` verbatim when `preserve_legacy_repo=True` in `src/riri_splitter/profiles.py` while keeping it stripped in default `normalize_profile()`.

## Exact Files Touched (Verified within 12-File Issue #92 Allowlist)
- `src/riri_splitter/repo_ci_workflow.py`
- `src/riri_splitter/gui.py`
- `src/riri_splitter/profiles.py`
- `tests/test_repo_ci_workflow.py`
- `tests/test_riri_gui.py`
- `tests/test_riri_profiles.py`

## Verification
- `py -3 -m compileall -q src/riri_splitter tests .github/scripts`: **PASS** (exit 0)
- `PYTHONPATH=src py -3 -m unittest discover -s tests -v`: **PASS** — `Ran 590 tests in 335.172s`, `OK (skipped=44)` (44 platform-specific Linux/macOS/Windows-symlink-privilege skips only; zero GUI/Aqua Tk skips).
- `git diff --check`: **PASS** (exit 0, zero whitespace issues)
- `git diff --name-only origin/main...HEAD`: **PASS** (12 files total, strictly within Issue #92 allowlist)

## Blockers / Next Step
- Ready for Lead GitHub Actions 12-job matrix check, fresh `pr95-ai-slices` independent re-audit, and real Windows 125%/150% DPI desktop sign-off.
