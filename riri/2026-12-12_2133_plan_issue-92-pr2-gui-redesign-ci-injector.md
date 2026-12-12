# Issue #92 — Locked Final Brief for PR 2 (GUI 2-Workspace Redesign & Stdlib CI Workflow Injector)

## Metadata
- **Timestamp:** 2026-12-12 21:33 WIB / 2026-12-12 14:33 UTC
- **Agent/model:** Lead Gemini
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Baseline (`main` HEAD):** `97549811df0987dc9c6c6df9344dcd8d604e1d53` (`v4.0.73` annotated tag live & verified on `ImaterialC/Kyouka-Asset-Explorer-Beta` @ `222566c6`: Run #3 `publish` 42s, Run #4 `skipped_up_to_date` 12s, Run #5 `teardown` 12s confirmed `404` on `ai-slices`)
- **Target Branch:** `feat/gui-v4.1-ci-mirror-workspace`
- **Related Issue:** [Issue #92](https://github.com/ImaterialC/Riri-the-splitter/issues/92) (`[FINAL BRIEF] PR 2 — GUI 2-Workspace Redesign & Stdlib CI Workflow Injector`)
- **Status:** `LOCKED_FOR_CODEX_PLAN`

## Bundled Immutable Workflow Pin Constants
- `DEFAULT_WORKFLOW_REPO = "ImaterialC/Riri-the-splitter"`
- `DEFAULT_WORKFLOW_PATH = ".github/workflows/publish-ai-slices.yml"`
- `DEFAULT_WORKFLOW_PIN_SHA = "97549811df0987dc9c6c6df9344dcd8d604e1d53"`
- `DEFAULT_WORKFLOW_PIN_TAG = "v4.0.73"`

## Scope Summary
- Add new pure headless stdlib-only module `src/riri_splitter/repo_ci_workflow.py` (zero Tk imports, zero eager imports of `engine`/`estimator`/`repo_doc_banner`, zero `git add/commit/push/rm`).
- Redesign `src/riri_splitter/gui.py` into a 2-workspace shell (`Local Split` | `GitHub CI Mirror`) + collapsible Log drawer + per-mode action-bar frames + Windows DPI awareness + `PlanSheet`/`InlineNotice`/`StatusToast` anti-modal-fatigue flow.
- Keep `profiles.json` at `STORE_VERSION = 1` with zero writes during CI-only sessions (`local_profile_dirty` flag + merging preserved legacy `repo_*` keys on Local Split save) and persist `recent_ci_repos` separately in `ci_state.json`.
- Incorporate every P0/P1 fix from the 3-AI adversarial audit (corrected `git -c core.excludesFile=<null> check-ignore -q` + separate `-v`, conditional 5th target `AI_CODE_SLICES.md`, `Pause Auto-Sync (Manual Only)` preserving `inputs.mode` + persistent `# riri-paused-push-branch:`, teardown-first Uninstall without unowned `--delete`, CI-locked preview argv builder, `ls-remote --symref` default branch, byte-exact budget preservation, state-aware POSIX/PowerShell 5.1 commit commands).
- Keep `src/riri_splitter/engine.py`, `cli.py`, `repo_*.py` (other than new `repo_ci_workflow.py`), `trash.py`, `version.py`, `pyproject.toml`, `.github/*`, and `1.png`–`4.png` completely untouched.

## Next Step
- Run Codex `/plan` on Issue #92 (`feat/gui-v4.1-ci-mirror-workspace` from `97549811df0987dc9c6c6df9344dcd8d604e1d53`).
- Open Draft PR (`Closes #92`), pass full local & CI matrix, audit diff, squash-merge, then proceed to the full pre-PyPI bug audit before `v4.1.0`.
