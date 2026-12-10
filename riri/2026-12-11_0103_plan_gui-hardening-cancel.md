# Issue #82 Implementation Plan

- Timestamp: 2026-12-11 01:03 WIB / 2026-12-10 18:03 UTC
- Agent/model: Codex GPT-6
- Target repo: ImaterialC/Riri-the-splitter
- Branch: fix/gui-hardening-busy-lock-protocol-cancel
- Base/head SHA: 77acf49c5d1bf6055ecad3deccdf3669545e91a1 / 77acf49c5d1bf6055ecad3deccdf3669545e91a1
- Related issue/PR: #82 / not opened
- Status: PLANNING

## Plan
- Add busy-state widget locking and handler guards, immutable subprocess run context checks, strict OPEN/CONFIRM parsers, lock-protected cancellation lifecycle, close confirmation, and clearer Repository Estimate aggregates.
- Add display-free regression coverage only in `tests/test_riri_gui.py`; inspect startup safety tests without editing them.
- Verify compileall, full unittest discovery, and `git diff --check`; commit and push the scoped branch, open a draft PR, then publish the final verification report.

## Exact changed files
- Planned: `src/riri_splitter/gui.py`, `tests/test_riri_gui.py` only.

## Verification
- Baseline: `git status --short --branch` showed clean `main`; fetched `origin/main` at `77acf49c5d1bf6055ecad3deccdf3669545e91a1`; version is `4.0.67`.
- Issue #82 is open. No open PRs were returned. Workflow-run lookup for the baseline returned no runs.
- Not run yet: compileall, unittest discovery, `git diff --check`.

## Blockers / next step
- None. Continue with implementation on the requested feature branch.