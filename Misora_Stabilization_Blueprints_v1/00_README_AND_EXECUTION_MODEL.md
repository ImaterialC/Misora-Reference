# MISORA: STORY EDITOR — MASTER STABILIZATION BLUEPRINT PACK (v1)

**Document Status:** DRAFT FOR EXTERNAL INDEPENDENT REVIEW (Layer 1 Architectural Review)  
**Author:** Gemini (Technical Coordinator & Execution Gatekeeper)  
**Target Reviewers:** GPT-6, Qwen (and optional panel members: ClaudeSonnet, ZAIAgent, Mistral)  
**Project Lead:** Cornelia (`ImaterialC`)  
**Date:** 2026-11-29  

---

## 1. Authoritative Repository Pins (Source of Truth)

All reviewers MUST ground every code reference, line number, and governance check against these exact GitHub commits:

1. **Repo A — Application & Tests (`ImaterialC/Misora-Editor`)**
   - URL: `https://github.com/ImaterialC/Misora-Editor`
   - Branch: `main`
   - Pinned Baseline Commit: `41282820ce0554694fb92c39c7ea8fe7e6202cd5` (post-`DOCS-02`)
   - Latest Public Released Version: `1.4.15`
   - Discovered Test Suite Baseline: `516` tests (`split-run: 473 PASS, 35 SKIP, 6 FAIL, 2 ERROR`; monolithic `unittest discover` currently aborts with `Tcl_AsyncDelete` — tracked as `MAP-001`)
   - Symbol Index Status: `tools/generate_symbol_index.py --check` == `CHECK PASS`

2. **Repo B — Audit Evidence, Plans & References (`ImaterialC/Misora-Reference`)**
   - URL: `https://github.com/ImaterialC/Misora-Reference`
   - Branch: `main`
   - Current Head (with Session 1 Plan Rev 2): `3a2e6d568340a8617e2c81636096bf9ab13e5b5d`
   - `MASTER_AUDIT_MAP.md` Provenance Commit: `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (`audit_post_t04/MASTER_AUDIT_MAP.md`)
   - Protected Immutable Audit Artifacts: `25` files (`17` in `audit_post_t04/Result/` + `7` numbered `00..05` + `scan_static_ast.py`) — NEVER modify.

### Mandatory ENV-01 Reading Order (Layering Rule)
- **Read first (Layer 0 / Layer 1):** `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/DECISIONS.md`, `docs/project/OPEN_ISSUES.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, and `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md`.
- **DO NOT load `docs/archive/`** unless explicitly investigating historical context.

---

## 2. Two-Layer Stabilization Execution Model (Why This Pack Exists)

Executing 14–16 stabilization sessions with separate full-diff multi-AI review loops per session would require 40+ copy-paste round-trips and cause severe diff rot on `misora.py` (~24,000 lines). Therefore, the Project Lead has approved a **2-Layer Model**:

### Layer 1 — Batch Architectural Blueprints (Reviewed Once per Wave by External AIs)
- This ZIP pack contains the architectural blueprints for **all 58 canonical audit entries (`MAP-001`..`MAP-065`) + `CQ-01`** across Waves 0, 1, 2, and 3, plus the 3 Open Contract Decisions (`CQ-01`, `MAP-022`, `MAP-060`).
- External reviewers (GPT-6 / Qwen) audit **design correctness, edge cases, invariants, regression risks, probe methodology, TDD coverage, and contract decisions** — NOT brittle line-by-line diffs for future sessions.
- Once a Wave Blueprint is marked `CLEARED`, its architectural rules become binding for execution.

### Layer 2 — Just-in-Time Session Execution (Antigravity <-> Gemini Sole Gatekeeper)
- For each individual session (`1.4.15.1`, `1.4.15.2`, ...), Antigravity reads the live `HEAD`, implements the exact cleared blueprint with failing-first TDD, and reports verbatim logs to Gemini.
- Gemini enforces **7 Mandatory Mechanical Gates** before recommending `Proceed` or `git push`:
  1. **Pin & Provenance Gate:** Exact commit SHA match, clean tree, zero local `file:///D:/...` links, accurate provenance tags.
  2. **Governance Parity Gate:** `__init__.__version__`, `AGENTS.md` (`<= 6,144` bytes), `PROJECT_STATE.md` (`<= 15,360` bytes), `DECISIONS.md`, `OPEN_ISSUES.md`, and `CHANGELOG.md` remain 100% consistent (no duplicate headings, no stale active charters, no SemVer 2.0.0 mislabeling, `v1.5.0` stays `CANCELLED`).
  3. **Minimal Diff & Code Hygiene Gate:** Explicit allowlist, `git apply --check` exit `0`, BOM-safe in-memory `compile()`, pure native EOL (`bare_CR == 0`), and `try...finally` teardown on all UI/dialog assertions.
  4. **Rollback Safety Gate:** File-scoped `git checkout <PINNED_SHA> -- <files>` (NEVER `HEAD`, NEVER `git reset --hard`); newly created files require `CREATE ONLY` preflight + post-create SHA-256 verification + session-ownership flag before deletion.
  5. **TDD & Test Arithmetic Honesty Gate:** Failing-first baseline, all impacted suites executed, zero `<POPULATE_ONLY_AFTER...>` placeholders left in docs, and zero false claims about monolithic `unittest discover` passing while `MAP-001` remains open.
  6. **Zero-`.pyc` & N-4 Symbol Index Gate:** `py -3.12 -B` on every Python command, `post_pyc_count == pre_pyc_count`, zero edits to `tools/**`, and post-commit N-4 regeneration of `docs/architecture/MISORA_SYMBOL_INDEX.md` in a separate follow-up commit (with NO version bump).
  7. **No-Auto-Push Gate:** Antigravity NEVER runs `git push`; Project Lead pushes only after Gemini audits post-execution verbatim outputs.

### Mandatory Escalation Rule (When to Re-Engage External Reviewers Mid-Wave)
Gemini MUST halt and escalate back to GPT-6 / Qwen if:
- An empirical probe (e.g., `MAP-001` `Tcl_AsyncDelete` bisect or `MAP-065` isolated probe) disproves the blueprint hypothesis and requires an unreviewed architectural change;
- A fix requires modifying `core/bundle_io.py` 7-gate atomic write invariants or `AGENTS.md §6` save/close safety beyond the cleared decision;
- A Wave 1 fix uncovers a previously unknown P0/P1 data-corruption mechanism.

---

## 3. Non-Negotiable Governance & Versioning Lock

- **Project-Specific Four-Part Stabilization Versioning (NOT SemVer 2.0.0):**
  - Latest public released version: `1.4.15`
  - Internal stabilization sequence: `1.4.15.1`, `1.4.15.2`, ..., `1.4.15.15` (incremented once per completed code-change stabilization session).
  - Docs-only follow-up commits (such as N-4 `MISORA_SYMBOL_INDEX.md` regeneration) do **NOT** increment the version.
  - **`v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`.**
- **Feature Freeze:** Strictly active throughout `1.4.15.x`. Deferred Big Features (`T-10`, `T-08/09`, `T-05/06/06b`, `T-07`, `T-11/13`, `T-12`, `T-14`, `DEF-10`) are strictly out of scope.
- **Wave 3 Dead Code Lock:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. Zero deletion is authorized until a separate Project Lead charter approves Session 15. Protected test-only symbols (`clear_icon_cache`, `has_jp_key`, `find_and_update`, `clone_boxes`) MUST NEVER be deleted.
- **Refuted / Rejected Claims (DO NOT RE-OPEN):**
  - GeminiNeon `SCAN-003` P0 destructive-span wipe (refuted by unconditional `break` at `core/story_ast.py:477`; real narrower defect is `MAP-036`).
  - AST duplicate methods `misora.py:3143` & `3155` (valid `@property`/`@setter`).
  - Meta AI `SCAN-001/002/005/006` (refuted by source).
  - `T-03` `_selected_boxes` root-cause hypothesis (disproven).
  - 6 benign `except: pass` blocks (`L2620/2622, L3100, L15665/15673, L15684/16032, L16337, L21800`).
  - `T-12` synchronous XUAT `batch_sync` (~2.899s on UI thread) remains under S11b2 Option A waiver.

---

## 4. Complete Stabilization Session Index & Canonical Coverage Matrix

Every single one of the **58 canonical `MAP-*` entries** (57 individual entries + 1 diagnostic umbrella `MAP-001`) plus **`CQ-01`** is mapped below:

| Session | Target Version | Wave | Canonical IDs Covered | Blueprint File |
|---|---|---|---|---|
| **Session 1** (`STAB-W0-01`) | `1.4.15.1` | Wave 0 | 3 non-fixture hygiene fails, `test_v15_s02:253` docstring, 4-part version activation | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` *(Rev 2 plan already in Repo B @ `3a2e6d56`)* |
| **Session 2** (`STAB-W0-02`) | `1.4.15.2` | Wave 0 | `MAP-001`, `MAP-004`, `MAP-007`, `MAP-008`, `MAP-009` | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **Session 3** (`STAB-W0-03`) | `1.4.15.3` | Wave 0 | `MAP-002`, `MAP-003`, `MAP-005`, `MAP-006` | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **Session 4** (`STAB-W1-01`) | `1.4.15.4` | Wave 1 | `MAP-010`, `MAP-011`, `MAP-020` | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **Session 5** (`STAB-W1-02`) | `1.4.15.5` | Wave 1 | `MAP-012`, `MAP-038`, `MAP-039` | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **Session 6** (`STAB-W1-03`) | `1.4.15.6` | Wave 1 | `MAP-029`, `MAP-036`, `CQ-01` | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **Session 7** (`STAB-W1-04`) | `1.4.15.7` | Wave 1 | `MAP-016`, `MAP-017`, `MAP-061`, `MAP-065` | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **Session 8** (`STAB-W1-05`) | `1.4.15.8` | Wave 1 | `MAP-023`, `MAP-026`, `MAP-037` | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **Session 9** (`STAB-W1-06`) | `1.4.15.9` | Wave 1 | `MAP-024`, `MAP-025`, `MAP-027`, `MAP-063` | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **Session 10** (`STAB-W1-07`) | `1.4.15.10` | Wave 1 | `MAP-018`, `MAP-019`, `MAP-021`, `MAP-032`, `MAP-033`, `MAP-034`, `MAP-064` | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **Session 11** (`STAB-W1-08` — *may split into 11a/11b*) | `1.4.15.11` | Wave 1 | `MAP-013`, `MAP-014`, `MAP-015`, `MAP-022`, `MAP-028`, `MAP-030`, `MAP-031`, `MAP-035`, `MAP-060` | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **Session 12** (`STAB-W2-01`) | `1.4.15.12` | Wave 2 | `MAP-040` (`T-03`) | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **Session 13** (`STAB-W2-02`) | `1.4.15.13` | Wave 2 | `MAP-041`, `MAP-044`, `MAP-045`, `MAP-046` (`T-08a` open sub-item + Win32 x64) | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **Session 14** (`STAB-W2-03`) | `1.4.15.14` | Wave 2 | `MAP-042`, `MAP-043` (`T-08b-1` + `winfo_ismapped` watch) | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |
| **Session 15** (`STAB-W3-01` — *Optional, Separate Charter*) | `1.4.15.15` | Wave 3 | `MAP-050`, `MAP-051`, `MAP-052`, `MAP-053`, `MAP-054`, `MAP-055`, `MAP-056` | `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` |

**Coverage Verification:**
- Wave 0: 9 entries (`MAP-001`..`MAP-009`)
- Wave 1: 35 entries (`MAP-010`..`MAP-039`, `MAP-060`, `MAP-061`, `MAP-063`, `MAP-064`, `MAP-065`)
- Wave 2: 7 entries (`MAP-040`..`MAP-046`)
- Wave 3: 7 entries (`MAP-050`..`MAP-056`)
- Total Canonical Entries: **58** (`57` individual + `1` diagnostic umbrella `MAP-001`) + **1** separate non-defect contract note (`CQ-01`).

---

## 5. Contents of This Blueprint Archive

1. `00_README_AND_EXECUTION_MODEL.md` — Governance, pins, 2-layer model, 7 gatekeeper rules, coverage matrix.
2. `01_OPEN_CONTRACT_DECISIONS.md` — 4 explicit architectural/policy rulings requested from reviewers & Project Lead (`CQ-01`, `MAP-022`, `MAP-060`, Wave 3 policy).
3. `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` — Wave 0 (`1.4.15.1` – `1.4.15.3`).
4. `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` — Wave 1 Part 1 (`1.4.15.4` – `1.4.15.7`).
5. `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` — Wave 1 Part 2 (`1.4.15.8` – `1.4.15.11`).
6. `05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` — Wave 2 (`1.4.15.12` – `1.4.15.14`) & Wave 3 (`1.4.15.15`).
7. `06_OPENING_PROMPT_EXTERNAL_REVIEWERS.txt` — Ready-to-paste opening prompt (full-pack & wave-by-wave variants) for GPT-6 / Qwen so they retain complete context across both GitHub repositories.
8. `SHA256SUMS.txt` — Checksum manifest for all files in this archive.
