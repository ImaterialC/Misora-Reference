# MISORA: STORY EDITOR — MASTER STABILIZATION BLUEPRINT PACK (v2.1 — DELTA-HARDENED)

**Document Status:** REVISED v2.1 FOR FINAL CLEARANCE (Layer 1 Architectural Contract — NOT Execution Authorization)  
**Author:** Gemini (Technical Coordinator & Execution Gatekeeper)  
**Incorporated v2 Independent Audits:** GPT-6-t-mini, Claude Sonnet 5.5 High, Gemini Reviewer, Qwen  
**Project Lead:** Cornelia (`ImaterialC`)  
**Date:** 2026-11-30  

> **Governance Notice:** Clearance of this blueprint pack approves the **architectural design only**. It does **NOT** authorize code edits, commits, or pushes. Every individual stabilization session still requires an explicit Project Lead `Proceed` charter, and **`DEC-17..21`** MUST be formally recorded in `ImaterialC/Misora-Editor/docs/project/DECISIONS.md` before Wave 1 begins.

---

## 1. Authoritative Repository Pins (Post-`STAB-W0-01` Live Baseline)

1. **Repo A — Application & Tests (`ImaterialC/Misora-Editor`)**
   - URL: `https://github.com/ImaterialC/Misora-Editor`
   - Branch: `main`
   - **Live Post-`STAB-W0-01` HEAD:** `6176c162b1ddda730a9209d5993e47556fc1ee1b` (`Cloud Sync` on top of `STAB-W0-01` Commit 1 `4212a792` + N-4 Commit 2 `46b68304`)
   - Historical `DOCS-02` Pin: `41282820ce0554694fb92c39c7ea8fe7e6202cd5` (verified via Git diff: **zero** production `.py` files changed between `41282820` and `6176c162`; preflight of `STAB-W0-02` should also confirm `git diff --stat 8affb7c5..6176c162 -- misora.py core assets` is empty)
   - Latest Public Released Version: `1.4.15`
   - **Current Internal Stabilization Version:** `1.4.15.1` (`STAB-W0-01` COMPLETED & PUSHED)
   - Current Verified Test Suite Baseline (`516` discovered): `split-run: 476 PASS, 35 SKIP, 3 FAIL, 2 ERROR` (`0` non-fixture fails; remaining `35 SKIP + 3 FAIL + 2 ERROR` are strictly missing proprietary fixture `storydata_1001005.unity3d`; monolithic `unittest discover` subject to `MAP-001` `Tcl_AsyncDelete`)
   - Symbol Index Status: `tools/generate_symbol_index.py --check` == `CHECK PASS` (`46b68304`)

2. **Repo B — Audit Evidence, Plans & References (`ImaterialC/Misora-Reference`)**
   - URL: `https://github.com/ImaterialC/Misora-Reference`
   - Branch: `main`
   - Pre-v2.1 Head: `b0bc721a265178bb1ce76b5738e76f9c96efc3ba` (contained v2 files inside legacy folder name `Misora_Stabilization_Blueprints_v1/`)
   - **Directory Hygiene Rule (v2.1):** Store this pack in its own unambiguously named directory `Misora_Stabilization_Blueprints_v2_1/` (do NOT overwrite inside `Misora_Stabilization_Blueprints_v1/`).
   - **`MASTER_AUDIT_MAP.md` Authoritative Provenance Commit:** `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (`audit_post_t04/MASTER_AUDIT_MAP.md`)
   - Protected Immutable Audit Artifacts: `25` files (`17` in `audit_post_t04/Result/` + `7` numbered `00..05` + `scan_static_ast.py`) — NEVER modify.

### Mandatory ENV-01 Layering & Symbol-Anchor Rules
- **Read First (Layer 0 / Layer 1):** `AGENTS.md` (`§1–§8` only), `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/DECISIONS.md`, `docs/project/OPEN_ISSUES.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, and `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md` (`63035967`).
- **DO NOT load `docs/archive/`** or stale `Misora_ENV01_Kit_v2/drafts/OPEN_ISSUES.md`.
- **Anchor by Symbol, Re-Pin Lines Just-in-Time:** Re-verify exact line numbers by symbol name at live `HEAD` before every session `/plan`.

---

## 2. Two-Layer Execution Model & Dynamic Version Assignment

- **Layer 1 (This Pack v2.1):** Reconciled 1:1 canonical architectural contract covering all **58 canonical `MAP-*` entries** (`MASTER_AUDIT_MAP.md @ 63035967`) + `CQ-01` + `STAB-EXTRA-01..03`.
- **Layer 2 (Per-Session Execution):** Antigravity executes each session under an explicit Project Lead `Proceed` charter, with Gemini enforcing **7 Mechanical Gates** (Pin/Provenance, Governance Parity, Minimal Diff/Hygiene, Hash+Ownership Rollback, TDD/Arithmetic Honesty, Zero-`.pyc` & Separate N-4 Symbol Index Commit, No-Auto-Push).
- **Dynamic 4-Part Versioning (`DEC-01A` / `DEC-16`):** Project-specific four-part stabilization versioning (`1.4.15.1`, `1.4.15.2`, ...; explicitly **NOT** SemVer 2.0.0). Future version numbers are assigned dynamically (`+1` per completed code-change session; N-4 docs follow-ups do NOT bump version). **`v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`.**
- **Mandatory Escalation Rule:** Gemini MUST halt and re-engage external reviewers if any empirical probe (`MAP-001` bisect, `MAP-041` reuse probe, `MAP-065` isolated probe) disproves a blueprint assumption, or if any fix requires modifying `core/bundle_io.py` 7-gate atomic-write invariants (`AGENTS.md §4`) or `AGENTS.md §6` save/close safety beyond locked Decision B1.

---

## 3. Non-Negotiable Locks & Refuted Claims (DO NOT RE-OPEN)

- **Feature Freeze:** Strictly active throughout `1.4.15.x`. Deferred Big Features (`T-10`, `T-08/09`, `T-05/06/06b`, `T-07`, `T-11/13`, `T-12`, `T-14`, `DEF-10`) and optional UI compaction/redesigns are out of scope.
- **Wave 3 Dead Code Lock:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. Zero deletion authorized here. Permanently protected symbols: `has_jp_key` (`MAP-052`), `clear_icon_cache` (`MAP-052`), `find_and_update` (`MAP-022`), `clone_boxes`, and LIVE function `build_xuat_index_async` (`core/xuat_index.py:488`, imported in `misora.py:72, 134`).
- **Refuted Claims:** GeminiNeon `SCAN-003` P0 destructive-wipe (`core/story_ast.py:477` unconditional `break`; narrow real bug is `MAP-036`), AST duplicate methods `misora.py:3143/3155` (`@property`/`@setter`), Meta AI `SCAN-001/002/004/005/006`, `T-03` `_selected_boxes` hypothesis, 6 benign `except: pass` blocks, and `T-12` S11b2 Option A sync waiver.

---

## 4. Reconciled Canonical Coverage Matrix (58 Canonical `MAP-*` + `CQ-01` + 3 `STAB-EXTRA-*`)

Every canonical ID below matches `MASTER_AUDIT_MAP.md @ 63035967` **1:1** (zero reused slots, zero omitted entries):

| Session ID | Status | Wave | Exact Canonical IDs (`MASTER_AUDIT_MAP.md @ 63035967`) | Extra Non-MAP / Contract | Blueprint File |
|---|---|---|---|---|---|
| **`STAB-W0-01`** | **DONE (`v1.4.15.1` @ `4212a792`+`46b68304`)** | Wave 0 | 3 non-fixture hygiene fails, `test_v15_s02:253` docstring, `DEC-16` 4-part version | — | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W0-02`** | NEXT (`v1.4.15.2`) | Wave 0 | `MAP-001`, `MAP-002`, `MAP-005` *(erratum close)*, `MAP-007`, `MAP-008`, `MAP-009` | *(pull `MAP-004` sub-items if Phase 2A bisect implicates them)* | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W0-03`** | Planned | Wave 0 | `MAP-003`, `MAP-004`, `MAP-006` | — | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W1-01`** | Planned | Wave 1 | `MAP-010`, `MAP-011` | *(requires `DEC-21` if Save-blocking `stale_disk_diverged` enabled)* | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-02`** | Planned | Wave 1 | — | `STAB-EXTRA-01` *(single-file Replace All batch/order/multi-seg)* | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-03`** | Planned *(MUST precede `STAB-W1-04`!)* | Wave 1 | `MAP-016`, `MAP-065` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-04`** | Planned *(after `STAB-W1-03`)* | Wave 1 | `MAP-064` | `CQ-01` *(Decision A1 / `DEC-17`)* | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-05`** | Planned | Wave 1 | `MAP-036` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-06`** | Planned | Wave 1 | `MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-07`** | Planned | Wave 1 | `MAP-022`, `MAP-038`, `MAP-063` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-08`** | Planned | Wave 1 | `MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061` | `STAB-EXTRA-02` *(`.json.tmp` cleanup on `os.replace` fail)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-09`** | Planned | Wave 1 | `MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` | *(Decision C1 / `DEC-19`)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-10`** | Planned | Wave 1 | `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-11`** | Planned *(Dedicated Bundle Session)* | Wave 1 | `MAP-020` | *(Decision B1 / `DEC-18`)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W2-01`** | Planned | Wave 2 | `MAP-040`, `MAP-041` | — | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **`STAB-W2-02`** | Planned | Wave 2 | `MAP-042`, `MAP-044` | — | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **`STAB-W2-03`** | Planned | Wave 2 | `MAP-043`, `MAP-045`, `MAP-046` | — | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **`STAB-W3-01`** | **OPTIONAL — SEPARATE CHARTER** | Wave 3 | `MAP-050`, `MAP-051`, `MAP-052`, `MAP-053`, `MAP-054`, `MAP-055`, `MAP-056` | `STAB-EXTRA-03` *(no-op `finally` `L22447-22450`)* | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |

**Exact Reconciliation Totals:**
- Wave 0: `9` canonical entries (`MAP-001`..`MAP-009`)
- Wave 1: `35` canonical entries (`MAP-010`..`MAP-039`, `MAP-060`, `MAP-061`, `MAP-063`, `MAP-064`, `MAP-065`)
- Wave 2: `7` canonical entries (`MAP-040`..`MAP-046`)
- Wave 3: `7` canonical entries (`MAP-050`..`MAP-056`)
- **Total Canonical:** `58` (`57` individual + `1` diagnostic umbrella `MAP-001`) + `1` non-defect contract (`CQ-01`) + `3` real non-MAP extra findings (`STAB-EXTRA-01..03`).

---

## 5. Summary of v2 -> v2.1 Delta Fixes (Closing ALL Remaining GPT-6, Claude & Gemini Reviewer Items)

1. **Structural-Signature Identity Guard on Lock & JP-Key Remapping (`STAB-W1-01` & `STAB-W1-09`):** Equal box count (`len(new) == len(old)`) is now explicitly ONLY a pre-check; per-box structural signatures are required before remapping locks or JP-keys, with explicit abort/skip-on-ambiguity and TDDs for 2-box swap and duplicate-content ambiguity (closes GPT-6 HOLD #1).
2. **Explicit `MAP-020` Fingerprint API, Zero-TOCTOU Load Sibling & Multi-Doc Exit Contract (`STAB-W1-11` & `01_OPEN_CONTRACT_DECISIONS`):** Added `FileFingerprint` `NamedTuple` + 5-tuple sibling `load_bundle_story_with_fingerprint()` (preserving legacy 4-tuple wrapper), separated UI fast-path `(size, mtime_ns)` preflight from authoritative `save_bundle_story(expected_source_sha256=...)` verification, restricted refresh to the 6 actual bundle paths, and specified multi-document `_on_app_exit()` behavior + acceptance test (closes GPT-6 HOLD #2, Claude #8, Gemini E-4).
3. **Full Mixed-EOL Coverage Including `find_and_update()` & Exact Splitter Edge Case (`STAB-W1-06` & `STAB-W1-07`):** Explicitly required `split_lines_preserve_eol()` (stopping at trailing zero-length match so no spurious `("", "")` pair is emitted) + `newline=None` across `xuat_index.py`, `batch_sync()`, `xuat_cleanup.py`, AND `find_and_update()`, plus added `misora.py` `BatchSyncTarget.norm_key` to `STAB-W1-07` (closes GPT-6 C, Claude #5 & #7, Gemini E-3).
4. **Transactional Multi-Box Paste-Script Rollback & Widget-Normalized `cur_tx` Guard (`STAB-W1-03`):** Added full pre-apply snapshot & partial-failure rollback for `apply_to_document()` plus explicit widget-text normalization for `cur_tx == old_text` (closes GPT-6 D, Claude #9).
5. **Wave 0 Gate Edge Cases & `CONFIG_PATH` Count Reconciliation (`STAB-W0-02`):** Defined `p == 0` (no division by zero; no false fix claim) and `p == 1.0` (`N = 5`) cleanly; removed the `"2 modules"` vs 4-name contradiction in favor of a live Phase 2A grep inventory (closes GPT-6 E, Claude #4).
6. **v2 Whitespace-Only Sentinel (`STAB-W1-04`), Semantic Undo Assertion (`STAB-W1-05`), `BUG-24` / `DEC-21` Parity (`STAB-W1-01`), Feature-Freeze Cut (`STAB-W2-03`) & `-N` Test Compatibility (`STAB-W2-02`):** Incorporated all 5 Gemini Reviewer Binding Notes (`E-1..E-5`) and Claude's source-verified corrections on `MAP-021`, `MAP-028`, `MAP-035`, `MAP-038`, `MAP-054`, and `MAP-064`.
