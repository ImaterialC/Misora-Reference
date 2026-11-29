# MISORA: STORY EDITOR — MASTER STABILIZATION BLUEPRINT PACK (v2 — RECONCILED)

**Document Status:** REVISED v2 FOR FINAL DELTA-CHECK / CLEARANCE (Layer 1 Architectural Contract)  
**Author:** Gemini (Technical Coordinator & Execution Gatekeeper)  
**Incorporated Independent Reviews (5 Panels):** Claude Sonnet 5.5 High, Gemini Neon High, Qwen, GPT-6-t-mini, Gemini MCP/Drive  
**Project Lead:** Cornelia (`ImaterialC`)  
**Date:** 2026-11-29  

---

## 1. Authoritative Repository Pins (Post-`STAB-W0-01` Live Baseline)

All sessions from `STAB-W0-02` onward MUST anchor against these exact verified GitHub commits:

1. **Repo A — Application & Tests (`ImaterialC/Misora-Editor`)**
   - URL: `https://github.com/ImaterialC/Misora-Editor`
   - Branch: `main`
   - **Live Post-`STAB-W0-01` HEAD:** `6176c162b1ddda730a9209d5993e47556fc1ee1b` (`Cloud Sync` on top of `STAB-W0-01` Commit 1 `4212a792` + N-4 Commit 2 `46b68304`)
   - Historical `DOCS-02` Pin (audited by reviewers): `41282820ce0554694fb92c39c7ea8fe7e6202cd5` (production `.py` files `misora.py`, `core/*.py`, `assets/*.py` are 100% byte-identical between `41282820` and `6176c162`)
   - Latest Public Released Version: `1.4.15`
   - **Current Internal Stabilization Version:** `1.4.15.1` (`STAB-W0-01` COMPLETED & PUSHED)
   - Current Verified Test Suite Baseline (`516` discovered): `split-run: 476 PASS, 35 SKIP, 3 FAIL, 2 ERROR` (`0` non-fixture fails remaining; remaining `35 SKIP + 3 FAIL + 2 ERROR` are strictly missing proprietary fixture `storydata_1001005.unity3d`; monolithic `unittest discover` still aborts with `Tcl_AsyncDelete` — `MAP-001`)
   - Symbol Index Status: `tools/generate_symbol_index.py --check` == `CHECK PASS` (regenerated in `46b68304`)

2. **Repo B — Audit Evidence, Plans & References (`ImaterialC/Misora-Reference`)**
   - URL: `https://github.com/ImaterialC/Misora-Reference`
   - Branch: `main`
   - Pre-v2 Head: `e89fd71b0f3be8cb0cb67e5ff112e93aa3b70f3b` (v1 blueprint pack; superseded by v2)
   - **`MASTER_AUDIT_MAP.md` Authoritative Provenance Commit:** `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (`audit_post_t04/MASTER_AUDIT_MAP.md`)
   - Protected Immutable Audit Artifacts: `25` files (`17` in `audit_post_t04/Result/` + `7` numbered `00..05` + `scan_static_ast.py`) — NEVER modify.

### Mandatory ENV-01 Layering & Governance Rules
- **Layer 0 / Layer 1 Reading Order:** `AGENTS.md` (note: contains `§1–§8` only), `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/DECISIONS.md`, `docs/project/OPEN_ISSUES.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, and `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md` (`63035967`).
- **DO NOT load `docs/archive/`** by default.
- **Anchor by Symbol, Re-Pin Lines Just-in-Time:** Every session that edits `misora.py` shifts line numbers. All blueprint line numbers are anchored to `6176c162` (`41282820` identical production `.py`) and MUST be re-verified by symbol name at live `HEAD` before each session's `/plan`.

---

## 2. Two-Layer Execution Model & Dynamic Version Assignment

### Layer 1 — Reconciled Architectural Blueprints (This Pack v2)
- Contains 100% 1:1 reconciled canonical `MAP-001..065` mappings (verbatim from `MASTER_AUDIT_MAP.md @ 63035967`), plus `CQ-01` and 3 separately tracked non-MAP source findings (`STAB-EXTRA-01..03`) under the permanent `SPLIT-SOURCE RULE`.
- Locks all **4 Open Contract Decisions** (`A1`, `B1` on `MAP-020`, `C1` on `MAP-060`, and Wave 3 `KEEP STRICTLY GATED`) unanimously endorsed across all 5 reviewers.
- **No Hard-Coded Future Version Numbers:** Sessions are identified by immutable **Session IDs** (`STAB-W0-02`, `STAB-W1-01`, ...). The 4th version segment (`1.4.15.2`, `1.4.15.3`, ...) is assigned sequentially (`+1` per completed code-change session) at each session's commit charter so any future split never breaks downstream references.

### Layer 2 — Just-in-Time Session Execution (Antigravity <-> Gemini Sole Gatekeeper)
Gemini enforces **7 Mandatory Mechanical Gates** on every session:
1. **Pin & Provenance Gate:** Live `HEAD` pin match, clean working tree, zero local `file:///D:/...` links, exact `63035967` provenance.
2. **Governance Parity Gate:** `__init__.__version__`, `AGENTS.md` (`<= 6,144` bytes, `§1–§8`), `PROJECT_STATE.md` (`<= 15,360` bytes), `DECISIONS.md`, `OPEN_ISSUES.md` (closing ONLY verified canonical `MAP-*` IDs), and `CHANGELOG.md` remain 100% aligned; `v1.5.0` stays `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`.
3. **Minimal Diff & Code Hygiene Gate:** Explicit allowlist, `git apply --check` exit `0`, BOM-safe in-memory `compile()`, pure native EOL (`bare_CR == 0`), and `try...finally` teardown wrapping ALL post-creation dialog assertions.
4. **Rollback Safety Gate:** File-scoped `git checkout <PINNED_SHA> -- <files>` (NEVER `HEAD`, NEVER `git reset --hard`); newly created files require `CREATE ONLY` preflight + post-create SHA-256 verification + session-ownership flag.
5. **TDD & Test Arithmetic Honesty Gate:** Failing-first probes/tests, all affected suites executed, zero residual placeholders, zero false claims about monolithic `unittest discover` passing until proven by statistical repeated runs in `STAB-W0-02`.
6. **Zero-`.pyc` & N-4 Symbol Index Gate:** `py -3.12 -B` on every Python command, `post_pyc_count == pre_pyc_count`, zero edits to `tools/**`, and separate post-commit N-4 `docs/architecture/MISORA_SYMBOL_INDEX.md` regeneration commit (NO version bump).
7. **No-Auto-Push Gate:** Antigravity NEVER runs `git push`; Project Lead pushes only after Gemini audits verbatim outputs.

### Mandatory Escalation Rule (Mid-Wave Re-Review Trigger)
Gemini MUST halt execution and escalate back to external reviewers if:
- An empirical probe (`MAP-001` bisect, `MAP-041` pool-reuse probe, `MAP-065` isolated probe) disproves a blueprint assumption;
- Any fix requires altering `core/bundle_io.py` 7-gate atomic-write invariants (`AGENTS.md §4`) or `AGENTS.md §6` save/close safety beyond locked Decision B1;
- Any Wave 1 session discovers a previously uncatalogued P0/P1 corruption mechanism.

---

## 3. Non-Negotiable Locks & Refuted Claims (DO NOT RE-OPEN)

- **Versioning (`DEC-01A` / `DEC-16`):** Project-specific four-part stabilization versioning (`1.4.15.1`, `1.4.15.2`, ...; explicitly **NOT** SemVer 2.0.0); latest public release `1.4.15`; N-4 docs follow-ups do NOT bump version; `v1.5.0` `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`.
- **Feature Freeze:** Strictly active. Deferred Big Features (`T-10`, `T-08/09`, `T-05/06/06b`, `T-07`, `T-11/13`, `T-12`, `T-14`, `DEF-10`) are out of scope.
- **Wave 3 Dead Code Lock:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. Zero deletion authorized in this pack. Permanently protected symbols: `has_jp_key` (`MAP-052`), `clear_icon_cache` (`MAP-052`), `find_and_update` (`MAP-022`), `clone_boxes`, and LIVE function `build_xuat_index_async` (`core/xuat_index.py:488`, imported in `misora.py:72, 134`).
- **Refuted Claims:** GeminiNeon `SCAN-003` P0 destructive-wipe (`core/story_ast.py:477` unconditional `break`; narrow real bug is `MAP-036`), AST duplicate methods `misora.py:3143/3155` (`@property`/`@setter`), Meta AI `SCAN-001/002/004/005/006`, `T-03` `_selected_boxes` hypothesis, 6 benign `except: pass` blocks, and `T-12` S11b2 Option A sync waiver.

---

## 4. Reconciled Canonical Coverage Matrix (58 Canonical `MAP-*` + `CQ-01` + 3 `STAB-EXTRA-*`)

Every canonical ID below matches `MASTER_AUDIT_MAP.md @ 63035967` **1:1** with zero reused slots and zero omitted entries:

| Session ID | Status | Wave | Exact Canonical IDs (`MASTER_AUDIT_MAP.md @ 63035967`) | Extra Non-MAP / Contract | Blueprint File |
|---|---|---|---|---|---|
| **`STAB-W0-01`** | **DONE (`v1.4.15.1` @ `4212a792`+`46b68304`)** | Wave 0 | 3 non-fixture hygiene fails, `test_v15_s02:253` docstring, `DEC-16` 4-part version | — | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W0-02`** | NEXT (`v1.4.15.2`) | Wave 0 | `MAP-001`, `MAP-002`, `MAP-005` *(erratum close)*, `MAP-007`, `MAP-008`, `MAP-009` | *(pull `MAP-004` sub-items if Phase 2A bisect implicates them)* | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W0-03`** | Planned | Wave 0 | `MAP-003`, `MAP-004`, `MAP-006` | — | `02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` |
| **`STAB-W1-01`** | Planned | Wave 1 | `MAP-010`, `MAP-011` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-02`** | Planned | Wave 1 | — | `STAB-EXTRA-01` *(single-file Replace All batch/order/multi-seg)* | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-03`** | Planned *(MUST precede `STAB-W1-04`!)* | Wave 1 | `MAP-016`, `MAP-065` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-04`** | Planned *(after `STAB-W1-03`)* | Wave 1 | `MAP-064` | `CQ-01` *(Decision A1)* | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-05`** | Planned | Wave 1 | `MAP-036` | — | `03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` |
| **`STAB-W1-06`** | Planned | Wave 1 | `MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-07`** | Planned | Wave 1 | `MAP-022`, `MAP-038`, `MAP-063` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-08`** | Planned | Wave 1 | `MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061` | `STAB-EXTRA-02` *(`.json.tmp` cleanup on `os.replace` fail)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-09`** | Planned | Wave 1 | `MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` | *(Decision C1)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-10`** | Planned | Wave 1 | `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` | — | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
| **`STAB-W1-11`** | Planned *(Dedicated Bundle Session)* | Wave 1 | `MAP-020` | *(Decision B1)* | `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` |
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
- **Remaining Stabilization Sessions (Waves 0–2):** `16` focused code sessions (`STAB-W0-02`..`STAB-W2-03`), plus `1` optional gated Wave 3 session (`STAB-W3-01`).

---

## 5. Summary of v1 -> v2 Blocker Resolutions

1. **100% Canonical `MAP-*` ID Reconciliation:** Every single session rebuilt verbatim from `MASTER_AUDIT_MAP.md @ 63035967`; all 7 omitted canonical entries (`MAP-005`, `009`, `019`, `035`, `038`, `046`, `061`) restored; 3 extra source findings separated as `STAB-EXTRA-01..03`.
2. **Escape Corruption Eliminated:** Generated with Python raw strings, preserving literal `\r\n`, `\n`, `\r`, `\0`, `\e`, and exact `MAP-037` mixed-EOL fixture `b"# comment\nJP=EN\r\n"`.
3. **Critical Session Ordering Fixed:** `STAB-W1-03` (`MAP-016`/`MAP-065`, fixing `misora.py:18959` `new_segs = [new_blk.text]`) now strictly precedes `STAB-W1-04` (`CQ-01` A1 `ValueError`), eliminating a guaranteed Redo crash.
4. **Wave 0 & Wave 1 Technical Blockers Closed:** `box.segments` -> `box.segs`; `AGENTS.md §16` -> `§3/§4/§5/§6`; per-generation `_mtl_drawer_pending` isolation (`MAP-003`); daemon worker queue + subprocess exit timeout for `MAP-004` executor; `XuatCleanupDialog` `L22382` closure leak; strictly ASCII CR/LF splitter + `newline=None` (NO `str.splitlines()`!) for `MAP-024/033/034/037`; reconciled `escape_xuat_value`/`unescape_xuat_value` + lazy import for `MAP-063`; dedicated session for `MAP-020` Decision B1; `STAB-W1-09`/`10`/`11` permanent split.
5. **Wave 2 & Wave 3 Technical Fixes Closed:** `is_box0_active` & `_on_toggle_card_lock` & reused-card probe for `T-03`; center-point `(x+w//2, y+h//2)` monitor lookup + `state() == "normal"` guard + backward-compatible `work_area=None` for `T-08a`; right-first pack order in `_build_status_bar()` + `946x720`/`768x720` bbox tests for `T-08b-1`; `build_xuat_index_async` removed from dead code.
