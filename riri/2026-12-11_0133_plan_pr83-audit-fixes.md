# PR #83 Audit Fixes Plan

- Timestamp: 2026-12-11 01:33 WIB / 2026-12-10 18:33 UTC
- Agent/model: Codex GPT-6
- Target repo: ImaterialC/Riri-the-splitter
- Branch: `fix/gui-hardening-busy-lock-protocol-cancel`
- Base/head SHA: `77acf49c5d1bf6055ecad3deccdf3669545e91a1` / `c9b5b8abd394be91fa69364c99a2469551867739`
- Related Issue/PR: #82 / #83
- Status: PLANNING

## Plan
- Fix stale process-error cleanup, cancellation signaling before close, close-time log-export protection, destroyed-widget TclError handling, duplicate Estimate calculation, and whitespace-only OPEN/CONFIRM validation.
- Add focused display-free tests for stale errors, whitespace protocol payloads, and immediate non-blocking termination.
- Run compileall, full unittest discovery, and `git diff --check`; commit and push only the Issue #82 allowlist, then publish the requested final report.

## Exact changed files
- Planned: `src/riri_splitter/gui.py`, `tests/test_riri_gui.py` only.

## Verification
- PR branch fetched at `c9b5b8abd394be91fa69364c99a2469551867739`; checkout clean before edits.
- Tests not run yet.

## Blockers / next step
- None. Implement the audit fixes on PR #83 branch.