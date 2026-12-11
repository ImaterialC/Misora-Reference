# Riri Splitter v4.1.0 — 8-AI UX/UI Consensus Archive & Unified Redesign Proposal

## Metadata
- **Timestamp:** 2026-12-12 02:44 WIB / 2026-12-11 19:44 UTC
- **Agent/model:** Lead Gemini
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Branch / Baseline:** `main` @ `1dbc0fe0208d490171ab556e3fc35d019a69e333` (`v4.0.72` + temporary GUI screenshots `1.png`–`4.png` retained on `main` during review)
- **Live Caller Reference:** `ImaterialC/Kyouka-Asset-Explorer-Beta` (`main` @ `14d6e0b8`, `ai-slices` @ `20ab2862`)
- **Related Issue:** [Issue #90](https://github.com/ImaterialC/Riri-the-splitter/issues/90) (`[PROPOSAL — PENDING 3-AI EVALUATION]`)
- **Status:** `PENDING_3_AI_EVALUATION`

---

## 1. Archive of the 8-AI UX/UI Critique Panel

All 8 reviewers (7 external AIs + Fresh Gemini 0-Bias) audited `v4.0.72` (`1dbc0fe0`), the live Kyouka caller, and the 4 GUI screenshots (`1.png`–`4.png`):
- `1.png`: `Project → Split` with `Repository Mode` ON (`Active: ai-code-slices/`, Output `D:\` & Subfolder `Splitter` disabled, narrow `Extensions` showing `.py`).
- `2.png`: `Project → Options` with `Repository Mode` ON (checked-but-disabled `Extended AI context` / `Group multi-file`, bottom clipping).
- `3.png`: `Project → Repository` with `Repository Mode` ON (`Use repository root` + 3 Copy buttons clipped off-screen at ~544 px height).
- `4.png`: Top-level `Estimate` tab showing Repository Estimate (`21 selected`, `9 split candidates`, `46 parts`, `Time: CLI plan`, empty `—` columns, `Secret-pattern warnings: 2` buried in grey text).

### Reviewer Consensus Summary
1. **GPT (`riri_v4_1_0_ux_ui_review.md`):** 2 primary workspaces (`Local Split` | `GitHub CI`) + collapsible Activity panel; contextual `Preview current checkout` + `Preview YAML diff`; typed YAML inputs; `Turn Off` = `workflow_dispatch`-only; drop local checkbox hybrid (CLI `--repo-mode` for offline/GHES).
2. **Qwen (`Qwen_text_20261212_dyhff5g59.txt`):** Top-level segmented switch (`Split on this PC` | `GitHub mirror (CI)`) + Log drawer; typed inputs with provenance chips; `Pause` = `workflow_dispatch`-only with frozen-mirror staleness notice; legacy inline workflow migration + duplicate-publisher scan; local handoff kept as output style inside Local Split.
3. **Mistral (`riri-the-splitter-v4-1-0-ux-ui-critique-and-redesign-report.md`):** 2 workspaces (`Local Split` | `AI Slices`) with inline Preview + Activity drawer; typed inputs + read-only YAML preview + hash parity badge; `Pause` (`workflow_dispatch`-only) + verifiable multi-step `Turn Off/Uninstall`; cut 51 `messagebox.*` sites; demote local handoff to collapsed `Advanced`.
4. **Claude (`riri-v4.1-gui-ux-critique.md`):** 2-segment switch (`Local Files` | `GitHub AI Map`); Preview action in both modes with red secret-warning banner; typed YAML fields + omit-when-default; `Turn Off` (`workflow_dispatch`-only) vs `Uninstall` (teardown-first); max 3 modal classes (Destructive-local, Remote-write, Sensitive).
5. **Perplexity (`Riri v4.1.0 UX UI Critique & Redesign Proposal.docx`):** Flat 3-workspace switch (`Split Files` | `GitHub CI` | `Local Repo Snapshot`) + Log drawer; typed `type: string` inputs with unit suffixes; reusable `PlanSheet` / `InlineNotice` / `StatusToast` replacing 52 `messagebox.*` sites; Guided Actions disable; `STORE_VERSION = 2` profile separation.
6. **Z.ai (`Riri_v4.1.0_GUI_UX_Redesign_Report.md`):** 2 destinations (`Split` | `GitHub Mirror`) + 1-line shared repo context header; fields as projection over `.yml` + mandatory YAML/diff preview; `Turn Off` = `workflow_dispatch`-only; demote local repo generation to `Advanced`; 4-channel notifications (max 1 modal per action).
7. **Grok (`grook.txt`):** Pure 2-mode switch (`Local split` | `GitHub mirror`), drop Local Repo Mode from GUI (`Copy CLI command` + `Clean legacy local slices`); ultra-tight PR 1 allowlist (6 numeric budgets + 3 existing inputs, excluding `extensions`/`encoding`/`exact_parts`/`context_lines` to prevent `.py`-only accidents); inline secret-warning review checkbox on Preview strip; `Turn off` = `workflow_dispatch`-only; 1 write = 1 dialog.
8. **Fresh Gemini 0-Bias (`code (25).md`):** Ship & tag PR 1 first (`v4.0.73`), then pin immutable SHA + `# v4.0.73` in PR 2 (`v4.1.0`); flat 3-mode switcher (`File / Folder Split` | `GitHub CI Mirror` | `Local Repo`); isolated `ci_*` Tk vars + `recent_ci_repos` MRU; `-c core.excludesFile=` on local 5-target `git check-ignore`; unified sequenced 2-step `Disable / Remove Mirror...`; off-Tk-thread probes & per-mode action-bar frames; reject `max_file_mb <= 0` and avoid silent KiB truncation of exact byte values.

---

## 2. Unanimous 8/8 Consensus Pillars

1. Replace the single `Repository Mode` checkbox & nested `Split | Options | Repository` notebook with a top-level mode switcher + dedicated per-mode contextual action bars.
2. Isolate `.yml` (sole CI truth, isolated `ci_*` Tk vars, Dependabot SHA pin preserved verbatim) from `Profiles 1–5` (Local Split only; never clobbered by `_close()`).
3. Keep read-only local `Preview / Estimate` in CI mode (no auto-tab-switching, remove `CLI plan` / blank `—` columns, highlight `Secret-pattern warnings`, disclose local-tree vs pushed-branch scope).
4. Use individual typed `workflow_call` string inputs (`omit-when-default`) + read-only YAML/diff preview + `Riri-Config-Hash` v2 over resolved effective config (8/8 reject raw JSON settings blocks).
5. Eliminate modal fatigue (`51–52` `messagebox.*` sites): inline status/result banners, collapsible Log drawer, 1.5s `Copied ✓` flash, max 1 diff/confirm modal per write or delete.
6. Fix all verified visual/parity defects from `1.png`–`4.png` (DPI clipping, emoji-only buttons, `6 · Default` slot ambiguity, narrow `.py`-only `Extensions`, checked-while-disabled checkboxes, KiB/bytes unit clarity, ignore & doc-banner default parity).
7. Two-PR honest release sequence: merge & tag PR 1 (`v4.0.73`) first for an immutable pin SHA, then land PR 2 (`v4.1.0` after full bug audit & PyPI prep), keeping all FS/Git probes off the Tk thread and `src/riri_splitter/` 100% free of `git commit`/`git push`.

---

## 3. Unified Proposal Submitted for 3-AI Evaluation (Issue #90)

- **PR 1 (`v4.0.73`, Reusable Workflow v1.1, zero edits in `src/riri_splitter/`):**
  - Keep existing 3 inputs (`mode`, `inject_doc_banner`, `ignore_patterns`) + add 6 safe numeric budget inputs (`max_lines`, `max_bytes`, `max_tokens`, `threshold_lines`, `threshold_bytes`, `max_file_mb > 0`), all `type: string` with `default: ""` (omit-when-default backward compatibility).
  - Lock off unsafe flags (`--no-gitignore`, `--include-untracked`, `--include-sensitive`, `--full-integrity`, etc.) and exclude `strategy`/`target_parts`/`all_extensions`/`extensions`/`encoding`/`context_lines` from CI v1.1.
  - Upgrade `Riri-Config-Hash` to `v: 2` over resolved effective config (omitted == explicit default).
- **PR 2 (`v4.1.0` track, GUI Redesign + stdlib headless `src/riri_splitter/repo_ci_workflow.py`):**
  - Top-level 2-workspace switcher (`Local Split` | `GitHub CI Mirror`) + collapsible Log drawer + dedicated per-mode action-bar frames.
  - `GitHub CI Mirror` is pure CI Workflow Injector (no local `ai-code-slices/` generation; provides `Copy CLI --repo-mode Command` for GHES/offline and `Clean Legacy Local Slices` via `CleanPlan` + `trash.py`).
  - Narrow 4-state canonical YAML subset parser (`absent` | `riri_canonical` | `legacy_riri_standalone` | `custom_unowned`), Dependabot SHA pin preservation, atomic compare-before-replace writes, duplicate-publisher scan, and 5-target `git check-ignore -c core.excludesFile=` `.gitignore` helper.
  - Lifecycle: `Turn Off (Pause)` = `workflow_dispatch`-only rewrite (reversible via `Turn On`); `Uninstall...` = sequenced 2-step dialog (Step 1: teardown on GitHub Actions → Step 2: Recycle Bin removal via `trash.py` + PowerShell 5.1 / POSIX scoped `git commit --only` commands).
  - Prominent 1-click `Copy AI Prompt (ai-slices)` & `Copy 00_MAP.md URL` helpers + reusable `PlanSheet` modal (max 1 modal per write/delete).

---

## 4. Next Step

Run a **3-AI adversarial evaluation** against [Issue #90](https://github.com/ImaterialC/Riri-the-splitter/issues/90) (keeping `1.png`–`4.png` on `main` as visual references until the evaluation completes), then lock `[FINAL BRIEF]` for PR 1 (`v4.0.73`) and PR 2 (`v4.1.0`).
