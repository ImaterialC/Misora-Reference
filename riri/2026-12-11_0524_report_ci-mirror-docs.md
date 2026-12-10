# Issue #85 Verification Report: CI mirror branch recipe

## Metadata
- Timestamp: 2026-12-11 05:24 WIB / 2026-12-10 22:24 UTC
- Agent/model: Codex / GPT-6
- Target: `ImaterialC/Riri-the-splitter`
- Branch: `docs/ci-mirror-branch-recipe`
- Base SHA: `52fbf644c5302857f8e3413648d7904370e56a51`
- Head SHA: `903ea280a8d2987457b565541aa1a7c3b83455f4`
- Related issue/PR: Issue #85 / draft PR #86
- Status: READY_FOR_REVIEW

## Summary
- Added a consumer-facing GitHub Actions recipe with pinned source, clean-tree/branch/ignore preflight, ownership-trailer verification, isolated ledger state, validated publication paths, selective staging, and lease-guarded mirror publishing.
- Added a README pointer and doc regression tests; `src/` and `.github/` remain unchanged.
- Draft PR #86 is open against `main`. The PR head currently has no reported CI status entries.

## Exact files changed
- `docs/user/CI_MIRROR_BRANCH.md`
- `README.md`
- `tests/test_packaging_and_docs.py`

## Verification
- `py -3 -m compileall -q src/riri_splitter tests` — could not start: `No installed Python found!` (0 checks executed). Direct Python 3.12 compileall equivalent exited 0.
- `py -3 -m unittest discover -s tests -p test_packaging_and_docs.py -v` — could not start: `No installed Python found!` (0 tests executed).
- `python -m unittest discover -s tests -p test_packaging_and_docs.py -v` — 6 passed, 0 failed.
- `python -m unittest discover -s tests -v` with the default sandbox `LOCALAPPDATA` — 524 run, 60 errors, 43 skipped; errors came from sandbox denial while inspecting the default Riri ledger path.
- Re-run full suite with `LOCALAPPDATA` redirected to an isolated temporary directory — 524 run, 0 failures, 0 errors, 43 skipped.
- `git diff --check` — passed before commit and after push.
- Embedded workflow Python compilation — passed; `bash -n` — all 4 workflow shell blocks passed.
- Staged-file audit — exactly the three allowlisted paths; worktree clean after commit.

## Blockers / next step
- No implementation blockers. Await PR #86 review and CI checks; no merge was performed.