# Issue #88 — Reusable AI Slices Publisher Plan

## Metadata
- Timestamp: 2026-12-11 22:25 WIB / 2026-12-11 15:25 UTC
- Agent/model: Codex, GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `feat/reusable-workflow-publish-ai-slices`
- Base SHA: `7d25a4068f2c07a48192d59d16972ce7f323b336`
- Head SHA: `7d25a4068f2c07a48192d59d16972ce7f323b336` (branch created; implementation not started)
- Related Issue/PR: Issue #88 / PR not yet opened
- Status: `PLANNING`

## Summary
- Implement the GitHub.com reusable workflow and stdlib Python orchestrator exactly against the locked Issue #88 brief.
- Keep source edits to the six authorized paths; preserve the generation-only runtime and package-exclusion invariants.
- Add the full local bare-remote safety/idempotency/teardown matrix, documentation contracts, and compilation coverage.
- Push a draft PR with `Closes #88`; no merge. Owner runs publish → idempotent skip → teardown → republish on `Kyouka-Asset-Explorer-Beta` against PR head before merge.

## Exact Files Allowed
- `.github/workflows/publish-ai-slices.yml` (new)
- `.github/scripts/publish_ai_slices.py` (new)
- `.github/workflows/tests.yml`
- `tests/test_ci_mirror_script.py` (new)
- `tests/test_packaging_and_docs.py`
- `docs/user/CI_MIRROR_BRANCH.md`

## Verification Plan
- Run `PYTHONPATH=src py -3 -m compileall -q src/riri_splitter tests .github/scripts`.
- Run `PYTHONPATH=src py -3 -m unittest discover -s tests -v` and record exact ran/pass/fail/error/skip counts.
- Run `git diff --check` and verify changed paths against the six-file allowlist.
- Confirm package discovery excludes `.github/scripts/publish_ai_slices.py`; observe the configured matrix of Ubuntu, Windows, and macOS × Python 3.10, 3.12, 3.13, and 3.15 in CI.
- No verification has been run yet; this is a plan checkpoint.

## Blockers / Next Step
- Begin implementation on the feature branch, checkpoint progress, then push the branch and open a draft PR. Stop before merge for the owner’s live smoke test.
