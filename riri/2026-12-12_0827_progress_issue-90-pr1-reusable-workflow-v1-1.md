# Issue #90 PR 1 — Progress Checkpoint

- Timestamp: 2026-12-12 08:27 WIB / 2026-12-12 01:27 UTC
- Agent/model: Codex (GPT-6)
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `feat/reusable-workflow-v1.1-budgets`
- Base SHA: `1dbc0fe0208d490171ab556e3fc35d019a69e333`
- Head SHA: `858c00abd3cd9c56e0c2a117e981658c5c9badd5`
- Related: Issue #90 / Draft PR #91
- Status: IN_PROGRESS

## Summary

- Implemented the locked reusable workflow v1.1 split budgets and `Riri-Config-Hash` v2 changes on the five-file allowlist.
- Corrected a migration test to compare the deterministic v2 publication against the interim legacy v1 mirror SHA; the full local test suite passed again after this fix.
- Draft PR #91 is open and unmerged. Its latest matrix has 11 of 12 jobs successful. macOS Python 3.15 remains `in_progress` in the test step, active for over an hour; the public in-progress job log endpoint returned 403, so its output cannot yet be diagnosed.
- Worktree is clean. `origin/main...HEAD` contains exactly the five authorized paths.

## Exact Files Touched

- `.github/workflows/publish-ai-slices.yml`
- `.github/scripts/publish_ai_slices.py`
- `tests/test_ci_mirror_script.py`
- `tests/test_packaging_and_docs.py`
- `docs/user/CI_MIRROR_BRANCH.md`

## Verification

- `python -m compileall -q src/riri_splitter tests .github/scripts` — passed.
- `python -m unittest discover -s tests -v` — passed: 554 tests run, 0 failures, 0 errors, 43 skipped. The local environment used `PYTHONPATH=src`, `PYTHONUTF8=1`, and a temporary `LOCALAPPDATA` path because the host denies access to the normal local ledger directory.
- `git diff --check origin/main...HEAD` — passed.
- Exact allowlist check: `git diff --name-only origin/main...HEAD` returned only the five paths above; `git status --porcelain=v1` was empty.
- PR matrix run `48911104753` on head `858c00a`: 11 jobs passed; macOS Python 3.15 remains in progress. No complete 12/12 result yet.

## Blockers / Next Step

- Wait for the macOS Python 3.15 job to complete. Diagnose and fix any test failure or hang, push updates if needed, and verify all 12 matrix jobs.
- Keep PR #91 in Draft and unmerged until the matrix is complete. Publish the final verification report and update `LATEST.md` to `READY_FOR_REVIEW` only after all acceptance checks pass.