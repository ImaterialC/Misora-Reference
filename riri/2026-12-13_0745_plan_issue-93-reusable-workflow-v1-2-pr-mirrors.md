# Issue #93 — Locked Final Brief for Reusable Workflow v1.2 (PR Mirror Branches `pr<N>-ai-slices` & Auto-Teardown)

## Metadata
- **Timestamp:** 2026-12-13 07:45 WIB / 2026-12-13 00:45 UTC
- **Agent/model:** Lead Gemini
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Baseline (`main` HEAD):** `e97485f89958030eacf7f9f20d5b6597ed4d5762` (`v4.0.73` + caller `.github/workflows/riri-ai-slices.yml`; `ai-slices` live @ `e24e7c07`)
- **Target Branch:** `feat/reusable-workflow-v1.2-pr-mirrors`
- **Related Issue:** [Issue #93](https://github.com/ImaterialC/Riri-the-splitter/issues/93) (`[FINAL BRIEF] Reusable Workflow v1.2 — PR Mirror Branches (pr<N>-ai-slices) & Auto-Teardown on Close (v4.0.74)`)
- **Parked Parallel Track:** [Issue #92](https://github.com/ImaterialC/Riri-the-splitter/issues/92) (PR 2 GUI 2-Workspace Redesign — paused while Antigravity Pro quota resets; both GPT Web evidence maps `slice2b_gui_profiles_map.md` and `slice2b_tests_blast_radius.md` archived in session)
- **Status:** `LOCKED_FOR_IMPLEMENTATION`

## Summary
- Enables opt-in PR mirror branches (`pr<N>-ai-slices`) on same-repo `pull_request` (`opened`, `synchronize`, `reopened`) with automatic teardown on `closed` (including merge), plus manual `workflow_dispatch` teardown escape hatch via optional `pr_number` input.
- Preserves 100% backward compatibility with `v4.0.73` callers (including bit-for-bit identical `Riri-Config-Hash` v2 on `ai-slices`, zero unnecessary republish).
- Strict 5-file allowlist (`.github/workflows/publish-ai-slices.yml`, `.github/scripts/publish_ai_slices.py`, `tests/test_ci_mirror_script.py`, `tests/test_packaging_and_docs.py`, `docs/user/CI_MIRROR_BRANCH.md`); zero edits under `src/riri_splitter/`.

## Multi-AI Delegation (Zero Antigravity Pro Quota)
- **GPT Web (cloud sandbox):** Implement Issue #93 on `feat/reusable-workflow-v1.2-pr-mirrors`, run bare-remote + docs/packaging tests in sandbox, and open Draft PR (`Closes #93`, do NOT merge).
- **Qwen 4Max (read-only):** Deep diff audit of the Draft PR against Issue #93 security/edge-case invariants.
- **Lead Gemini (MCP):** Final gate review, squash-merge on explicit GO, `v4.0.74` tag, and live PR lifecycle verification.
