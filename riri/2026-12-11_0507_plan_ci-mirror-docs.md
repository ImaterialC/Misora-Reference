# Issue #85 Plan: CI mirror branch recipe

## Metadata
- Timestamp: 2026-12-11 05:07 WIB / 2026-12-10 22:07 UTC
- Agent/model: Codex / GPT-6
- Target: `ImaterialC/Riri-the-splitter`
- Branch: `docs/ci-mirror-branch-recipe`
- Base/head before implementation: `52fbf644c5302857f8e3413648d7904370e56a51`
- Related issue/PR: Issue #85 / no PR yet
- Status: PLANNING

## Summary
- Add a copyable, SHA-pinned GitHub Actions recipe that generates `ai-code-slices/` from `main` and publishes an `ai-slices` branch as `main + 1 commit`.
- Keep all Git staging/publishing in the consumer workflow; do not modify `src/riri_splitter/` or add workflow files to this repository.
- Add a concise README link and focused documentation regression tests.

## Exact files to change
- `docs/user/CI_MIRROR_BRANCH.md`
- `README.md`
- `tests/test_packaging_and_docs.py`

## Verification
- Planned: `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests`
- Planned: `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v`
- Planned: `git diff --check`
- Counts: not run yet (0 passed, 0 failed, 3 deferred).

## Blockers / next step
- No implementation blocker identified. Implement the allowlisted docs/tests, then report exact verification outcomes. No secrets or unrelated reference-repository files will be staged.