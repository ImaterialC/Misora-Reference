# PR #95 Windows CI Fix Plan

## Metadata
- Timestamp: 2026-12-15 04:37 WIB / 2026-12-14 21:37 UTC
- Agent/model: Codex GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `feat/gui-v4.1-ci-mirror-workspace`
- Base SHA: `831c3d87683a829404791e4dfbf9c84654531ae9` (`origin/main`)
- Head SHA: `20f651cc0e354c4769a71f971a6cb4d49c78ca7d`
- Related PR: #95 (open, draft)
- Status: BLOCKED

## Summary
- Confirm branch and clean working tree; fast-forwarded one commit to the expected PR baseline.
- The requested patch was not found in the repository root or tracked repository files. Awaiting its full path before applying or testing it.
- Intended scope, once the patch is available: `src/riri_splitter/gui.py` and `tests/test_riri_gui.py` only.

## Exact Files Touched
- No files changed in `ImaterialC/Riri-the-splitter`.
- This plan and `LATEST.md` in `ImaterialC/Misora-Reference/riri/`.

## Verification
- `git status --short --branch`: clean on `feat/gui-v4.1-ci-mirror-workspace` after fast-forward.
- `git rev-parse HEAD`: `20f651cc0e354c4769a71f971a6cb4d49c78ca7d` (expected baseline).
- `git apply --check "PR95 Windows CI fix.patch"`: not run; patch is unavailable at the expected path.
- `py -3 -m compileall -q src/riri_splitter tests`: not run.
- `PYTHONPATH=src py -3 -m unittest tests.test_riri_gui.Slice2CHardeningRegressionTests.test_partial_write_notice_survives_post_apply_refresh -v`: not run.
- `PYTHONPATH=src py -3 -m unittest tests/test_riri_gui.py tests/test_startup_filesystem_safety.py -v`: not run.
- `git diff --check`: not run.
- PR check status query returned no status records; GitHub CLI was unavailable because this environment is not authenticated.

## Blockers / Next Step
- Provide the full path to `PR95 Windows CI fix.patch`. Then verify `git apply --check`, apply only if it passes, run the requested Windows checks, and commit/push only if all checks pass.
