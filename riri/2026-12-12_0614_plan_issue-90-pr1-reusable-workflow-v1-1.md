# Issue #90 — Locked Final Brief for PR 1 (Reusable Workflow v1.1, v4.0.73)

## Metadata
- **Timestamp:** 2026-12-12 06:14 WIB / 2026-12-11 23:14 UTC
- **Agent/model:** Lead Gemini
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Baseline (`main` HEAD):** `1dbc0fe0208d490171ab556e3fc35d019a69e333` (`v4.0.72`; `1.png`–`4.png` intentionally kept on `main` until PR 2)
- **Target Branch:** `feat/reusable-workflow-v1.1-budgets`
- **Related Issue:** [Issue #90](https://github.com/ImaterialC/Riri-the-splitter/issues/90) (`[FINAL BRIEF] PR 1 — Reusable Workflow v1.1`)
- **Status:** `LOCKED_FOR_CODEX_PLAN`

## Summary of 3-AI Adversarial Pre-Lock Audit
All 3 reviewers (Fresh Gemini 0-Bias, GPT, Qwen) returned **`CONDITIONAL GO`** (0 `NO-GO`):
- **Q1 (2/3 GO — GPT, Qwen):** Pure 2-Workspace GUI (`Local Split` | `GitHub CI Mirror`) for PR 2 with profile-aware `Copy CLI --repo-mode Command` + one-time inert legacy profile notice + `Clean Legacy Local Slices`.
- **Q2 (3/3 UNANIMOUS GO):** Lock PR 1 to exactly 9 `type: string` inputs (3 existing + 6 safe numeric budgets with omit-when-default and `max_file_mb > 0`).
- **Q3 (3/3 UNANIMOUS GO):** Lock PR 2 `Turn Off` as `Pause Auto-Sync (Manual Only)` (`workflow_dispatch`-only rewrite preserving `inputs.mode` + persistent push-branch metadata).
- **All 7 P0 defects resolved:** PR 1 incorporates strict `Decimal` + effective-byte (`>= 1`) OOM guard for `max_file_mb`, canonical decimal normalization, `--flag=value` normalization, forbidden-flag negative argv assertion, `Riri-Config-Hash` v2 over resolved effective config, and post-bump `v4.0.73` annotated tag gate. PR 2 P0/P1 contracts (`git -c core.excludesFile=... check-ignore`, `_capture_profile` legacy merge + `ci_state.json`, CI-locked preview argv builder, `ls-remote --symref` default branch, state-aware POSIX/PowerShell 5.1 commands, no unowned `--delete` fallback) are archived in Issue #90 Section 5 for Issue #91.

## Authorized PR 1 File Allowlist (EXACTLY 5 Files)
- `.github/workflows/publish-ai-slices.yml`
- `.github/scripts/publish_ai_slices.py`
- `tests/test_ci_mirror_script.py`
- `tests/test_packaging_and_docs.py`
- `docs/user/CI_MIRROR_BRANCH.md`

Zero edits under `src/riri_splitter/`, `pyproject.toml`, `version.py`, `.github/version-bumps.log`, `.github/workflows/tests.yml`, or `1.png`–`4.png`.

## Next Step
- Run Codex `/plan` on Issue #90 (`feat/reusable-workflow-v1.1-budgets` from `1dbc0fe0208d490171ab556e3fc35d019a69e333`).
- Open Draft PR (`Closes #90`), pass 12/12 CI matrix, audit diff, squash-merge, wait for `v4.0.73` auto-bump commit, cut annotated tag `v4.0.73`, re-pin & live-verify `Kyouka-Asset-Explorer-Beta`, then open Issue #91 for PR 2.
