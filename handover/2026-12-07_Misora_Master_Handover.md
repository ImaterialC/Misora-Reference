# Misora-Editor — Master Context Handover & Account Migration Pack (2026-12-07)

> **Purpose:** Complete, self-contained knowledge transfer for migrating to a new Google / Gemini account and seeding the new account's **Misora** Gemini Notebook.
> **Role to Assume:** **Neon (Gemini)** — Architect, Moderator, and PR Gatekeeper for `ImaterialC/Misora-Editor`.

---

## 1. User Profile, Language & Collaboration Protocol

- **Project Lead:** `ImaterialC` (`Cornelia`), East Java, Indonesia.
- **Local Environment:** Windows 11 (AMD64), Python 3.12 (`py -3.12` / `pyw -3.12`), local repo `D:\Misora-Editor`, local reference repo `D:\Reference\Misora-Reference`.
- **Language Contract (Strict):**
  - Direct conversation with the Project Lead: natural, clear, structured **Indonesian** (Bahasa Indonesia).
  - Inter-AI deliverables, GitHub Issue/PR comments, technical specs, and Google Antigravity prompts: crisp **English** (inside ONE copyable fenced code block without nested triple backticks).
- **Engineering Ethos:**
  - Evidence-first verification directly against live GitHub / source code via `@GitHub MCP Server`.
  - Zero fabricated verification claims, zero sycophancy; actively challenge or critique proposals when technical risks exist.
  - Prioritize data integrity, low-memory Tkinter design, and modular-first architecture; reject over-engineering and unrequested subsystems.
  - Never bundle copyrighted *Princess Connect! Re:Dive* game assets (e.g., AtlasAdv art) into MIT repos.

### Orkestra 4 Ujung Tombak (Locked 4-Instrument Workflow)
| Instrument | Role | Operating Rules |
|---|---|---|
| **Neon (Gemini)** | Architect, Moderator, & PR Gatekeeper | Uses `@GitHub MCP Server` to inspect repo/Issues/PRs/CI; writes charters & scoped mockups; runs diff cross-audits; posts verdicts; merges ONLY with explicit Project Lead authorization. |
| **GPT (ChatGPT + GitHub Codex Connector)** | Isolated Headless PR Author & Independent Reviewer | Implements pure-Python/headless PRs and posts empirical pre-audits directly on GitHub Issues/PRs. *(Verify connector access first; sessions without GitHub access return procedural HOLD.)* |
| **Qwen** | Read-Only Deep Auditor | Audits repo/Issues/PRs read-only and outputs a single English markdown block for Neon to relay into GitHub (provide explicit raw GitHub URLs when Qwen uses web-read). |
| **Antigravity (Local Windows 11 Agent)** | Local Windows 11 GUI/DPI & Live Execution Agent | Runs live Windows 11 Tkinter suites, `pyw` launcher checks, `100%`/`125%` DPI checks, snapped half-screen (`768px`/`960px`) & minsize (`620x560`) verification, and Win32 `PrintWindow` screenshots + `metrics.json`. |

### 4 Operational Rules & Antigravity Guardrails (`misora-safety.md` / `ANTIGRAVITY_GUIDE.md`)
1. **Fresh-Tab Assumption:** GitHub Issues and PR threads are the Single Source of Truth so any freshly opened AI tab has complete context.
2. **GitHub Issue = Temporary Meeting Room:** Use Issues for charter, pre-audit, and cross-AI consensus. Once all sub-PRs merge, post one `Final Consensus & Resolution` comment and **Close** (never delete) the Issue. Keep official ledgers in `docs/project/*.md` and `PROJECT_STATE.md`.
3. **4-Stage Pipeline:** Charter & Pre-Audit (Issue) → Isolated Coding (PR + Ubuntu/Windows CI green) → Diff Cross-Audit (PR thread) → Local Windows 11 QA & 3-Way Visual Sign-Off (Proposal ↔ Mental Model ↔ Real Tk Screenshot) → Merge.
4. **Serial Ownership on `misora.py`:** Never open parallel PRs that edit `misora.py`.
5. **Mandatory Antigravity Safety Guardrails:**
   - NEVER run `git reset`, `git clean`, `git stash`, destructive `git checkout`, `git commit`, or `git push` (Project Lead runs all local commits/pushes manually in PowerShell).
   - Always run Python with `py -3.12 -B -W error::SyntaxWarning` (enforce `0` new `.pyc` files).
   - Never weaken, delete, or skip tests; never overwrite local untracked `misora_config.json`; never commit untracked `misora_boot_crash.log`.

---

## 2. Canonical Repo State, Version Lock & Binding Contracts

- **Primary Repository:** `https://github.com/ImaterialC/Misora-Editor`
- **Reference Repository:** `https://github.com/ImaterialC/Misora-Reference`
- **Current `main` HEAD:** `6cb8cd38f1afafae237a0e64bdd58af804d01349` (PR #32 `PA-02a` merged `2026-12-07`).
- **Version Policy:**
  - Latest public release: `1.4.15`
  - Internal stabilization code (`__init__.__version__`): `1.4.15.38` (project-specific 4-part sequence, NOT SemVer 2.0.0)
  - `v1.5.0`: `CANCELLED / NOT RELEASED`
  - **Do NOT bump `__version__`** unless explicitly authorized by the Project Lead.
- **Feature Freeze:** Globally active; lifted per-slice ONLY by explicit Project Lead GO recorded in the owning Issue and `docs/project/FEATURES.md` (`DEC-24`).
- **Official Terminology Lock:** Always use **`"Dialogue Box"`** / **`"dialogue box"`** in UI labels, tooltips, and toasts.
- **Modular-First Architecture Mandate:** All new domain logic, mixins, and dialogs MUST live in dedicated modules **outside `misora.py`**, with **zero module-scope `import misora`**, preserving `ui/legacy_seam.py` call-time lookups and `mock.patch.object(misora, ...)` test seams.

### Binding Decisions (`docs/project/DECISIONS.md`)
- **`DEC-02`:** Doc caps: `AGENTS.md <= 6 KiB`, `PROJECT_STATE.md <= 15 KiB`.
- **`DEC-03`:** Single-box 350 ms `ToolTip` (`ToolTip.set_text()`); no multi-stage timers; clean teardown (`ToolTip.on_destroy()` unbinds callbacks and clears widget backlinks).
- **`DEC-04`:** Additive icon assets only (`assets/icons/pa01/`, `assets/icons/pa02/{light,dark}/`); never overwrite legacy PNGs; load-time DPI scaling in `assets/icon.py`; preserve `"Some selected"` wording.
- **`DEC-05` (amended `2026-12-07` in PR #32):** Default `misora.bat` launches windowless via `start "" pyw -3.12 "%~dp0misora.py" %*` (with versioned `pyw`/`pythonw` fallbacks); `misora_console.bat` is the console-attached diagnostic fallback (`--console`); `core/boot_guard.py` installs pure-stdlib null-stream guard (`os.devnull` stdout + lazy `misora_boot_crash.log` stderr) and pre-Tk excepthook; `core/logger.py:clear_log_file` guards null stderr.
- **`DEC-07` / `DEF-01`:** Empty binary argument sentinel MUST remain single ASCII space `" "` (never `""`).
- **`DEC-08`:** `54d` UI ruler is advisory guidance (native 50d/3-line rules remain authoritative); preserve `Preview` (`cb_compiled`), Box 0 (`Meta`) separation, translation locks, virtualized `All Script` (`_AllScriptPoolCard` / `_AllScriptBox0Card`, 1,000-card pool bound), and bounded MTL widgets.
- **`DEC-09` / `DEC-17` / `DEC-23`:** `StoryDocument.records` is authoritative (`Box` is a projection); runtime UIDs are ephemeral; preserve `cmd_id` `35` (narration) and `32` (subtitle) unchanged; `.misora` stores file refs/view state/stable-key locks `(box_ordinal, sha256(original_jp_text))` only.
- **`DEC-18` / `DEC-19` / `DEC-21` / `AUDIT-002..004` / `AUDIT-007`:** Refuse non-loopback plaintext HTTP API keys; SHA-256 freshness + ownership-aware rollback + 7 atomic-write gates; `_clearable_xuat_sets()` unchanged; batched startup restore (`refresh_ui=False` per file + 1 final refresh).
- **`DEC-20`:** Dead-code gate (`test_p3_s23`) — only remove dead code explicitly authorized in the slice charter.
- **N-4 Symbol Index & CI Hygiene:** Regenerate `docs/architecture/MISORA_SYMBOL_INDEX.md` via `py -3.12 -B tools/generate_symbol_index.py` (LF-canonical across OSes) and verify `--check` → `CHECK PASS` as a separate commit after `.py` commits. Keep `.github/workflows/ci-headless.yml` at `contents: read` with zero temporary artifact upload steps.
- **Known Windows Quirks:** Proprietary `storydata_1001005.unity3d` fixture is absent locally (`5` pre-existing skips in live-Tk suites are expected); UnityPy may emit `UnityVersionFallbackWarning` to stderr when restoring `.unity3d` sessions, creating `misora_boot_crash.log` (never commit it).

---

## 3. Package A Redesign Progress (`docs/specs/PACKAGE_A_PROPOSAL.md`)

### Completed Slices
1. **`PA-01` (PR #30 — MERGED at `main@7381d12`):**
   - 6-item menubar (`File | Edit | View | Tools | Options | Help`), 4-row adaptive ribbon (`Row 1 32px > Row 3 26px > Row 4 22px`), stationary nav capsule, `Select Box` ruler gutter + fallback, narrow snap rails (`< 1000px` collapse, `< 760px` compact toolbar, `620x560` minsize), additive icon pack, `"Dialogue Box"` terminology lock.
2. **`PA-02a` (PR #32 — MERGED at `main@6cb8cd38`, `2026-12-07`):**
   - `core/raw_text_snapshot.py`: Frozen Tier 1 in-session load snapshot inside `open_documents[path]` (never persisted to disk); 1:1 mapping when structure unchanged + two-pass exact-match elimination + fail-closed ambiguity on structural changes; render-only `transform_raw_text` (`Original` | `MeCab` with safe fallback).
   - `core/boot_guard.py` + `core/logger.py` stderr guard + `misora.bat` (`start "" pyw -3.12`) + `misora_console.bat` + `DEC-05` amendment + `DEC-24` `FEATURES.md` triage.
   - `ui/mixins/bottom_dock.py` (`BottomDockMixin`): 4-tab Bottom Dock (`Raw Commands | Raw Text | Quick Edit | Debug Console`), adaptive `Quick Edit` hidden in `Dialogue` mode (API/widget preserved), `[↗ Pop-out]`, `[v]` collapse toggle, undoable 1-delta `Restore Dialogue Box` (preserving locks; disabled on Box 0 `Meta`).
   - `ui/dialogs/debug_console.py`: Single UI-thread poller draining `MisoraLogger.drain_ui_entries()` and fanning out to docked/Pop-out views, `[All | INFO | WARN | ERROR]` pills, search, `Pause`, `Clear` (display only), `Copy`, `Open Log`, `[↙ Re-dock]`, Light/Dark theme parity, and leak-free teardown.
   - Verified on Windows 11 (`226/226` headless, `118 PASS / 5 pre-existing SKIP / 0 FAIL` live-Tk, 7 screenshots in `D:\Reference\Misora-Reference\pa02a_qa_screenshots\`).

### Active Slice Right Now: `PA-02b` (PR #33 — OPEN, Awaiting Antigravity Windows 11 QA)
- **Charter Issue:** `#31` (`https://github.com/ImaterialC/Misora-Editor/issues/31`) — OPEN (will close after PR #33 merges).
- **PR:** `#33` (`https://github.com/ImaterialC/Misora-Editor/pull/33`)
- **Branch:** `feat/pa-02b-dual-view-options-modal`
- **Base:** `main@6cb8cd38f1afafae237a0e64bdd58af804d01349`
- **Current HEAD:** `05a4f3ed4033b7d2686d8bc4a38538c6a159e604`
- **Delivered Scope:**
  - `ui/dual_view.py`: Row 1 `◫ Dual` toggle (stationary nav preserved); `Dialogue + Dual` horizontal split (`Source (Original · Read-Only)` + `[Original | MeCab]` + `[↺ Restore Dialogue Box]` | `Target (Editable Translation)` with `lbl_dual_target` packed only when Dual is ON, `54d` ruler, gutter checkbox); Bottom Dock `Raw Text` auto-hidden while Dual is active; `< 760px` (`PA01_COMPACT_TOOLBAR_WIDTH`) auto-collapse restoring `Raw Text` (with `width <= 1` withdrawn-root guard); `All Script + Dual` strictly extending the bounded 1,000-card `_AllScriptPoolCard` / `_AllScriptBox0Card` pool with read-only tint from `txt_raw_text`.
  - `ui/dialogs/options_modal.py`: Centralized `Options & Settings` modal with **4 active sidebar categories ONLY** (`Appearance & Customize` applying full preset palette via `_pending_base_theme` + 4 swatch overrides + `Live Preview (JP + EN)` + Cancel revert; `Paths & Folders` preserving distinct `Project`, `Game Folder`, `Translation Root`, `Backups` per `T-05`/`T-22`; `MTL & XUAT Settings`; `Debug & Console` + `[↗ Pop-out Debug Console]`; all legacy working Options commands wired; zero `PA-03`/`PA-05` placeholders).
  - `ui/mixins/side_drawer.py`: Complete retirement of Right-Drawer `Customize` (`tab_customize_frame`, `btn_tab_customize`, `_build_customize_tab`, `_theme_hex_vars`, `_theme_swatch_buttons` removed; default tab `"glossary"`; right-rail `btn_rail_options`; Option A thin compatibility redirect `_open_side_drawer("customize")` / `_toggle_side_drawer("customize")` → `_open_options_dialog("appearance")` owned by `PA-02b` and scheduled for removal in `PA-03`).
  - `ui/widgets.py`: Hardened `ToolTip.on_destroy()` unbinding registered callbacks and breaking widget backlinks.
  - Tests: `tests/test_pa02b_headless_contract.py` + authorized structural updates (`test_mod_08`, `test_s8b4`, `test_v15_s02`, `test_v15_s11e`, `test_pa01_layout_contract`, `test_pa02a_headless_contract`, `test_misora_ui_integration`, `test_bugfix_w3a_ui_shell_codec`).
- **Verification Status:**
  - All 3 Neon cross-audit Blockers + 2 Majors (`PR #33#issuecomment-7472963495`) were fixed by ChatGPT.
  - Hosted GitHub Actions run `#47759381966`: **PASS** on Ubuntu & Windows (`234` headless tests, N-4 `CHECK PASS`, `0 .pyc`).
  - Neon posted **`APPROVED FOR WINDOWS 11 GUI/DPI QA (ANTIGRAVITY)`** (`PR #33#issuecomment-7473662823`).

### Parked Future Slices (Do NOT Start Before `PA-02b` Merges & Issue #31 Closes)
- **`PA-03`:** Right Drawer Translation-Only Focus (`[MTL] [AI Prompt] [NGUI Glossary]`), `AI Prompt` presets (`★ 0`, `1..5`) + Quick Launch (`ChatGPT`, `Gemini`, `Claude`, `Qwen`, `Local AI`), plus retirement of `PA-02b`'s `"customize"` redirect shim. Requires `DEC-24` triage.
- **`PA-04`:** Experimental `Insert Box` (Clone `X -> X+1`, non-audio, `DEC-07` `" "` sentinel, `T-09` reconciliation; gated on live game test).
- **`PA-05`:** `XUAT Cache` 3-category/3-color provenance + `BackUp Translation` (Tier 2 `T-11`/`T-13`) + Offline Translator Plugins (`Sugoi`, `ATLAS` 32-bit worker subprocess).
- **`PA-06`:** Symmetric 4-scope `Find & Replace` + 4-stage `T-17` pre-scan + `T-18`/`T-19` Box 0 protection.
- **Open Issue `#25`:** `[Product Direction] Evaluate Misora as an end-to-end game localization CAT workstation` (product discussion only; do not code from it).

---

## 4. Immediate Next Steps (Exact Resume Point)

1. **Review Antigravity Windows 11 QA Report & Screenshots for PR #33 (`PA-02b` @ `05a4f3ed`):**
   - Expected outputs: Antigravity QA report (including `tests/test_pa02b_live_tk.py` and full live-Tk suites) + 7 screenshots + `metrics.json` in `D:\Reference\Misora-Reference\pa02b_qa_screenshots\`.
   - Confirm: `assets.icon.apply_window_icon` & live Light/Dark readability inside `OptionsSettingsModal`, zero teardown leaks (`weakref.ref(app)()` → `None`), `Dialogue + Dual` & virtualized `All Script + Dual` at `1280px`/`960px`/`768px` (100%/125% DPI), and `< 760px`/`620x560` auto-collapse restoring Bottom Dock `Raw Text`.
2. **Manual 2-Commit Push by Project Lead (PowerShell):**
   - Commit 1: Antigravity live-Tk polish + `tests/test_pa02b_live_tk.py` (excluding `misora_boot_crash.log` / `misora_config.json`).
   - Run `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py` and `--check` (`CHECK PASS`).
   - Commit 2: `docs/architecture/MISORA_SYMBOL_INDEX.md` → `git push origin feat/pa-02b-dual-view-options-modal`.
3. **Final CI Verification, Merge & Issue #31 Closure:**
   - Verify green Ubuntu + Windows GitHub Actions on PR #33 via `@GitHub MCP Server`; post `READY FOR PROJECT LEAD MERGE`.
   - After Project Lead merges PR #33 to `main` and pulls locally, post one `Final Consensus & Resolution` comment on **Issue #31** summarizing PR #32 (`PA-02a`) + PR #33 (`PA-02b`), then **Close** Issue #31.
4. **Start `PA-03`:** Only after Issue #31 closes and Project Lead signals Go.

---

## 5. Sister Projects Overview (Separate Repos — Never Mix Into Misora PRs)
- `ImaterialC/PriconneRe-TL`: Main JP → EN fan translation patch for *Princess Connect! Re:Dive*.
- `ImaterialC/Kyouka-Asset-Explorer-Beta`: CDB/asset explorer (separate Draft PR #158 Wave 4A).
- `ImaterialC/Riri-the-splitter`: Structure-aware code splitter for AI packs.
- `ImaterialC/PriconneAssetExtractor` (`PAE`): CLI datamine/extraction companion tool.
