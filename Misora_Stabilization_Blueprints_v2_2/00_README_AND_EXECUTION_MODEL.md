# MISORA: STORY EDITOR — MASTER STABILIZATION BLUEPRINT PACK (v2.2 — FINAL LOCKED)

**Document Status:** FINAL LOCKED LAYER-1 ARCHITECTURAL CONTRACT (NO FURTHER MULTI-AI BLUEPRINT CYCLES REQUIRED — NOT EXECUTION AUTHORIZATION)  
**Author:** Gemini (Technical Coordinator & Execution Gatekeeper)  
**Verified Across Independent Audits:** GPT-6-t-mini, Claude Sonnet 5.5 High, Gemini Reviewer, Qwen  
**Project Lead:** Cornelia (`ImaterialC`)  
**Date:** 2026-11-30  

> **Governance Notice:** This locked pack governs **architectural design only**. It does **NOT** authorize code edits, commits, or pushes. Every individual session requires an explicit Project Lead `Proceed` charter, and **`DEC-17..21`** (`07_DEC17_TO_DEC21_AND_LEDGER_DRAFT.md`) MUST be formally approved and recorded in `ImaterialC/Misora-Editor/docs/project/DECISIONS.md` before Wave 1 begins.

---

## 1. Authoritative Repository Pins (Post-`STAB-W0-01` Live Baseline)

1. **Repo A — Application & Tests (`ImaterialC/Misora-Editor`)**
   - URL: `https://github.com/ImaterialC/Misora-Editor`
   - Branch: `main`
   - **Live Post-`STAB-W0-01` HEAD:** `6176c162b1ddda730a9209d5993e47556fc1ee1b` (`Cloud Sync` on top of `STAB-W0-01` Commit 1 `4212a792` + N-4 Commit 2 `46b68304`)
   - Historical Pins (`8affb7c5` audit pin & `41282820` `DOCS-02` pin): Verified via Git blob comparison — **zero** production `.py` files (`misora.py`, `core/**`, `assets/**`) changed between `8affb7c5`, `41282820`, and `6176c162`.
   - Latest Public Released Version: `1.4.15`
   - **Current Internal Stabilization Version:** `1.4.15.1` (`STAB-W0-01` COMPLETED & PUSHED)
   - Current Verified Test Suite Baseline (`516` discovered): `split-run: 476 PASS, 35 SKIP, 3 FAIL, 2 ERROR` (`0` non-fixture fails; remaining `35 SKIP + 3 FAIL + 2 ERROR` are strictly missing proprietary fixture `storydata_1001005.unity3d`; monolithic `unittest discover` subject to `MAP-001` `Tcl_AsyncDelete`)
   - Symbol Index Status: `tools/generate_symbol_index.py --check` == `CHECK PASS` (`46b68304`)

2. **Repo B — Audit Evidence, Plans & References (`ImaterialC/Misora-Reference`)**
   - URL: `https://github.com/ImaterialC/Misora-Reference`
   - Branch: `main`
   - Pre-v2.2 Head: `9be84642d5d2f7a5e18eb36d1c8af4049c40bc3d`
   - **Directory Hygiene Rule (MANDATORY):** Extract/store this locked pack in its own directory **`Misora_Stabilization_Blueprints_v2_2/`** (do **NOT** overwrite files inside legacy `Misora_Stabilization_Blueprints_v1/`).
   - **`MASTER_AUDIT_MAP.md` Authoritative Provenance Commit:** `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (`audit_post_t04/MASTER_AUDIT_MAP.md`)
   - **Audit Artifacts Inventory Notice:** `audit_post_t04/` contains the 25 original immutable artifacts PLUS `audit_post_t04/Result/Benchmark.md` (added later in `3a2e6d56`, total `26` files). **ID-DRIFT WARNING:** `Benchmark.md` and `Misora_PostT04_Master_Map_Claude.md` use **superseded pre-`63035967` legacy `MAP-*` numbers** (e.g., citing `MAP-022` for bundle fingerprint and `MAP-029` for empty v2). NEVER mix their legacy IDs with canonical `MASTER_AUDIT_MAP.md @ 63035967`. NEVER modify any of the 25 original immutable artifacts.

### Mandatory ENV-01 Layering & Symbol-Anchor Rules
- **Read First (Layer 0 / Layer 1):** `AGENTS.md` (`§1–§8` only), `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/DECISIONS.md`, `docs/project/OPEN_ISSUES.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, and `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md` (`63035967`).
- **DO NOT load `docs/archive/`** or stale `Misora_ENV01_Kit_v2/drafts/OPEN_ISSUES.md`.
- **Anchor by Symbol, Re-Pin Lines Just-in-Time:** Re-verify exact line numbers by symbol name at live `HEAD` before every session `/plan`.

---

## 2. Two-Layer Execution Model & Dynamic Version Assignment

- **Layer 1 (This Locked Pack v2.2):** Reconciled 1:1 canonical architectural contract covering all **58 canonical `MAP-*` entries** (`MASTER_AUDIT_MAP.md @ 63035967`) + `CQ-01` + `STAB-EXTRA-01..03`.
- **Layer 2 (Per-Session Execution):** Antigravity executes each session under an explicit Project Lead `Proceed` charter, with Gemini enforcing **7 Mechanical Gates** (Pin/Provenance, Governance Parity, Minimal Diff/Hygiene, Hash+Ownership Rollback, TDD/Arithmetic Honesty, Zero-`.pyc` & Separate N-4 Symbol Index Commit, No-Auto-Push).
- **Dynamic 4-Part Versioning (`DEC-01A` / `DEC-16`):** Project-specific four-part stabilization versioning (`1.4.15.1`, `1.4.15.2`, ...; explicitly **NOT** SemVer 2.0.0). Future versions increment `+1` per completed code-change session; N-4 docs follow-ups do NOT bump version. **`v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`.**
- **Mandatory Escalation Rule:** Gemini MUST halt and re-engage external reviewers ONLY if an empirical probe (`MAP-001` bisect, `MAP-041` reuse probe, `MAP-065` isolated probe) disproves a blueprint assumption, or if any fix requires modifying `core/bundle_io.py` 7-gate atomic-write invariants (`AGENTS.md §4`) or `AGENTS.md §6` save/close safety beyond locked `DEC-18`.

---

## 3. Non-Negotiable Locks, Refuted Claims & Source-Verified Downgrades

- **Feature Freeze:** Strictly active throughout `1.4.15.x`. Deferred Big Features (`T-10`, `T-08/09`, `T-05/06/06b`, `T-07`, `T-11/13`, `T-12`, `T-14`, `DEF-10`) and optional UI compaction/redesigns are out of scope.
- **Wave 3 Dead Code Lock:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. Zero deletion authorized here. Permanently protected symbols: `has_jp_key` (`MAP-052`), `clear_icon_cache` (`MAP-052`), `find_and_update` (`MAP-022`, test-only API), `clone_boxes` (`core/story_ast.py:942-963`, test-only API), and LIVE function `build_xuat_index_async` (`core/xuat_index.py:488`, imported in `misora.py:72, 134`).
- **Refuted / Dismissed Claims (DO NOT RE-OPEN):**
  - GeminiNeon `SCAN-003` P0 destructive-span wipe (`core/story_ast.py:477` unconditional `break`; narrow real bug is `MAP-036`).
  - AST duplicate methods `misora.py:3143/3155` (`@property`/`@setter`).
  - Meta AI `SCAN-001/002/004/005/006`; `ZAIWeb.txt` (wrong task); `ChatGPT1.md` (stub).
  - `T-03` `_selected_boxes` hypothesis; 6 benign `except: pass` blocks; `T-12` S11b2 Option A sync waiver.
  - **`MAP-028` cross-document UID collision:** DISMISSED (UIDs are globally monotonic `itertools.count(1)`); keep only P4 unregister-on-close/reload cache hygiene.
  - **`MAP-035` `Box.__deepcopy__()` shared state:** DISMISSED (`Box.__deepcopy__` explicitly raises `TypeError`; cloning uses `BoxSnapshot`); close with 1 isolation guard test.
  - **`MAP-061` `_on_app_exit()` abort on flush failure:** DISMISSED as a safety defect (required by `AGENTS.md §6` / `F-GPT-03`); optional non-intrusive log/status note only without altering abort behavior.

---

## 4. Reconciled Canonical Coverage Matrix (58 Canonical `MAP-*` + `CQ-01` + 3 `STAB-EXTRA-*`)

| Session ID | Status | Wave | Exact Canonical IDs (`MASTER_AUDIT_MAP.md @ 63035967`) | Extra Non-MAP / Contract | Blueprint File |
|---|---|---|---|---|---|
| **`STAB-W0-01`** | **DONE (`v1.4.15.1` @ `4212a792`+`46b68304`)** | Wave 0 | 3 non-fixture hygiene fails, `test_v15_s02:253` docstring, `DEC-16` 4-part version | — | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W0-02`** | NEXT (`v1.4.15.2`) | Wave 0 | `MAP-001`, `MAP-002`, `MAP-005` *(erratum close)*, `MAP-007`, `MAP-008`, `MAP-009` | *(includes non-interactive `interactive=False` teardown signature on swept dialogs incl. `XuatCleanupDialog._on_close`)* | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W0-03`** | Planned | Wave 0 | `MAP-003`, `MAP-004`, `MAP-006` | — | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`PRE-W1-DOCS`** | Gate *(Docs-Only, NO version bump)* | Gov | Record `DEC-17..21` in `DECISIONS.md`; record `STAB-EXTRA-01..03`, `MAP-054` LIVE & `MAP-025` target errata in `OPEN_ISSUES.md` | `DEC-17..21` | `07_DEC17_TO_DEC21_AND_LEDGER_DRAFT.md` |
| **`STAB-W1-01`** | Planned | Wave 1 | `MAP-010`, `MAP-011` | `DEC-21` (`stale_disk_diverged`) | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-02`** | Planned | Wave 1 | — | `STAB-EXTRA-01` *(single-file Replace All)* | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-03`** | Planned *(MUST precede `STAB-W1-04`!)* | Wave 1 | `MAP-016`, `MAP-065` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-04`** | Planned *(after `STAB-W1-03`)* | Wave 1 | `MAP-064` | `CQ-01` (`DEC-17`) | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-05`** | Planned | Wave 1 | `MAP-036` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-06`** | Planned | Wave 1 | `MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-07`** | Planned | Wave 1 | `MAP-022` *(P4 test-only API)*, `MAP-038`, `MAP-063` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-08`** | Planned | Wave 1 | `MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061` *(UX log only / WAD)* | `STAB-EXTRA-02` *(`.json.tmp` cleanup)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-09`** | Planned | Wave 1 | `MAP-025` *(target: `insert_box`)*, `MAP-026`, `MAP-028` *(unregister hygiene only)*, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` | `DEC-19` | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-10`** | Planned | Wave 1 | `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` *(isolation guard & close)* | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-11`** | Planned *(Dedicated Bundle Session)* | Wave 1 | `MAP-020` | `DEC-18` *(respects `DEC-21` precedence)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W2-01`** | Planned | Wave 2 | `MAP-040`, `MAP-041` | — | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **`STAB-W2-02`** | Planned | Wave 2 | `MAP-042`, `MAP-044` | — | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **`STAB-W2-03`** | Planned | Wave 2 | `MAP-043`, `MAP-045` *(5 lines / 6 calls)*, `MAP-046` | — | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **`STAB-W3-01`** | **OPTIONAL — SEPARATE CHARTER** | Wave 3 | `MAP-050`, `MAP-051`, `MAP-052`, `MAP-053`, `MAP-054`, `MAP-055`, `MAP-056` | `STAB-EXTRA-03`, `DEC-20` | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |

**Exact Totals:** Wave 0 (`9`) + Wave 1 (`35`) + Wave 2 (`7`) + Wave 3 (`7`) = **58 canonical `MAP-*`** + **`CQ-01`** + **`STAB-EXTRA-01..03`**.

---

## 5. Summary of Final v2.1 -> v2.2 Surgical Hardening (6 Catches Closed)

1. **`STAB-W0-02` ↔ `STAB-W0-03` Teardown Signature Coupling Closed:** Pulled non-interactive `interactive=False` signature & idempotent cleanup of `XuatCleanupDialog._on_close()` (and swept child dialogs) into **`STAB-W0-02`** so sweeping `winfo_children()` cannot raise `TypeError` or hang.
2. **`DEC-21` ↔ `DEC-18` Double-Prompt Precedence Locked:** `on_save()` / `_save_document_entry()` checks `stale_disk_diverged` (`DEC-21`) **first**; once resolved via Reload or Confirmed Overwrite, the redundant `source_fingerprint` (`DEC-18`) prompt is skipped for that Save attempt.
3. **`MAP-025` Live Target Corrected:** Updated from test-only `clone_boxes` (`core/story_ast.py:942-963`) to live `insert_box` / `_records_from_snapshot` (`core/story_ast.py:679-710`) + `misora.py:9783-9786, 11105, 11437, 11662`; `clone_boxes` stays permanently protected (never delete).
4. **Source-Verified False-Positive & Reachability Dispositions Recorded:** `MAP-022` (`find_and_update`) confirmed test-only (`P4` test-API parity, never delete); `MAP-028` cross-doc collision dismissed (keep unregister hygiene); `MAP-035` deepcopy dismissed (close with 1 guard test); `MAP-061` abort confirmed `AGENTS.md §6` compliant; `MAP-045` exact count `5 lines / 6 calls` (`L13756` has 2 calls).
5. **`MAP-064` Golden-Fixture Preflight Added (`STAB-W1-04`):** Mandatory preflight grep across `tests/` verifying zero legacy v2 fixtures use whitespace-padded blank separator lines (`"   \n"`) before switching `not l.strip()` to `l == ""`.
6. **Repo B Hygiene & Ready-to-Approve `DEC-17..21` Draft Added:** Added `07_DEC17_TO_DEC21_AND_LEDGER_DRAFT.md`, flagged `Benchmark.md` legacy ID drift, and enforced dedicated directory `Misora_Stabilization_Blueprints_v2_2/`.
