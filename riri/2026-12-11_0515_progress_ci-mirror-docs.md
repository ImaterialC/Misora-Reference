# Issue #85 Progress: CI mirror branch recipe

## Metadata
- Timestamp: 2026-12-11 05:15 WIB / 2026-12-10 22:15 UTC
- Agent/model: Codex / GPT-6
- Target: `ImaterialC/Riri-the-splitter`
- Branch: `docs/ci-mirror-branch-recipe`
- Base SHA: `52fbf644c5302857f8e3413648d7904370e56a51`
- Head SHA: `52fbf644c5302857f8e3413648d7904370e56a51` (implementation uncommitted)
- Related issue/PR: Issue #85 / no PR yet
- Status: IN_PROGRESS

## Summary
- Added a copyable pinned GitHub Actions recipe to maintain `ai-slices` as `main` plus one generated commit.
- Added a concise README pointer and regression assertions for discoverability, invariant preservation, and workflow safeguards.
- Source package and repository workflow files remain untouched.

## Exact files touched
- `docs/user/CI_MIRROR_BRANCH.md`
- `README.md`
- `tests/test_packaging_and_docs.py`

## Verification
- Pending: `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests`
- Pending: `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v`
- Pending: `git diff --check`
- No checks are claimed as passing at this checkpoint.

## Blockers / next step
- Run the focused and standard verification commands, inspect the final diff, then produce the final report. No secrets or unrelated reference-repository files will be staged.