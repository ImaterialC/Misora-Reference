# Issue #90 — Reusable Workflow v1.1 Implementation Plan

## Metadata
- Timestamp: 2026-12-12 07:31 WIB / 2026-12-12 00:31 UTC
- Agent/model: Codex (GPT-6)
- Target repo: ImaterialC/Riri-the-splitter
- Branch: feat/reusable-workflow-v1.1-budgets
- Base SHA: 1dbc0fe0208d490171ab556e3fc35d019a69e333
- Head SHA: not started (baseline)
- Related issue/PR: Issue #90 / Draft PR not opened
- Status: PLANNING

## Summary
- Add six strictly validated optional split budgets to the reusable workflow and Python 3.10+ stdlib-only publisher.
- Omit unspecified budget flags from CLI argv while hashing resolved effective configuration in Riri-Config-Hash v2.
- Preserve existing publish safety gates and restrict the implementation to the locked five-file allowlist.

## Exact Files
- .github/workflows/publish-ai-slices.yml
- .github/scripts/publish_ai_slices.py
- tests/test_ci_mirror_script.py
- tests/test_packaging_and_docs.py
- docs/user/CI_MIRROR_BRANCH.md

## Verification
- Baseline observed: origin/main and local origin/main are 1dbc0fe0208d490171ab556e3fc35d019a69e333; app version is 4.0.72; repository worktree was clean on main.
- Latest base push run 48844085580: 12/12 matrix jobs passed.
- Planned implementation checks (not run yet): python -m compileall -q src/riri_splitter tests .github/scripts; python -m unittest discover -s tests -v; git diff --check; exact five-file status/diff check.
- PR acceptance: verify all 12 matrix jobs after opening the Draft PR.

## Blockers / Next Steps
- Create the feature branch directly from the specified base, implement and verify the five-file change, then push and open a Draft PR with Closes #90.
- Sync progress and final verification reports as separate riri/ files. Keep any pre-existing non-riri changes in Misora-Reference unstaged and uncommitted.
