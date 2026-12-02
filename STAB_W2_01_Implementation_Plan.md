# STAB-W2-01 Implementation Plan — `T-03` (`u-05`) All Script Stale Active-Card Highlight & Pool-Card Reuse Visual Invariant (`MAP-040`, `MAP-041`)

**Target Version:** `1.4.15.15` (project-specific 4-part internal stabilization sequence — NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Canonical Scope:** `T-03` (`u-05`) — `MAP-040` (pre-mutating navigation & lock-toggle callers) and `MAP-041` (pool-card reuse visual sync) — Wave 2 Start  
**Authoritative Grounding:** `D:\Reference\Misora-Reference\Misora_Stabilization_Blueprints_v2_2\05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` (`STAB-W2-01`), `AGENTS.md` (§1–§8), `PROJECT_STATE.md`, `docs/project/DECISIONS.md` (`DEC-16`, `DEC-20`), `docs/project/OPEN_ISSUES.md` (§A `T-03`, §K `MAP-040`/`MAP-041`), and live source at `HEAD` `607d1e41265441755b441e2171a80b5e9ac936ea`.

---

## 1. Mandatory Read-Only Preflight & Failing-First Probes

All checks below were executed read-only on `D:\Misora-Editor` (`py -3.12 -B`, zero `.pyc` creation, zero working-tree mutations):

- **Branch:** `main`
- **HEAD:** `607d1e41265441755b441e2171a80b5e9ac936ea`
- **Working Tree (`git -C D:\Misora-Editor status --short --untracked-files=all`):** Empty (`''`, 0 entries)
- **`CREATE ONLY` Target Check (`Test-Path D:\Misora-Editor\tests\test_stab_w2_01_t03_all_script_highlight.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B tools/generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` (rc `0`)
- **Discovered Test Count (`countTestCases()`):** `616`
- **Blueprint Erratum Recorded:** Blueprint §`STAB-W2-01` names `_clear_editor_to_empty_state()`; the live symbol in `misora.py` at `HEAD` `607d1e41` is `_reset_editor_to_empty_state()` (`L18031`).

### Baseline File Metrics & SHA-256

| File | Bytes | Native EOL | Bare CR | SHA-256 |
|---|---:|---|---:|---|
| `__init__.py` | 56 | `CRLF` | 0 | `2d27754f80e93dcac7d72939137e2fa3b07e99f49dd055d1a512ef36b089fea7` |
| `misora.py` | 1,221,037 | `CRLF` | 0 | `4d78db8c2f3e81bc61a4ebc1de759fdf00015958653afc7517248a770e355df2` |
| `AGENTS.md` | 5,212 | `LF_only` | 0 | `d44532ba33b0429d49da869075fc80e7b59c95ebce7392e52d4a8ffe04946058` |
| `PROJECT_STATE.md` | 6,582 | `CRLF` | 0 | `d3f2e7b9aeece2d0b5185146c032d919ea31ef7505bea23bf2fdfd9252a436f6` |
| `docs/project/OPEN_ISSUES.md` | 53,805 | `CRLF` | 0 | `afcb0c380a47d144d7f429d96181edc6f505e7ccc3440fab890d3ad6baccea09` |
| `CHANGELOG.md` | 179,115 | `LF_only` | 0 | `5bd51bf6414bdbf51850ae38b01ad4fdf5cca60e2603142e7f567f3136f17973` |
| `docs/architecture/MISORA_SYMBOL_INDEX.md` *(Step 2 N-4 only)* | 114,251 | `LF_only` | 0 | `b52886467d461c440a5826c002f039c0a2ed4d60f100082ba2fec8d4f8625cc` |

### Targeted Live-Code Audit Greps (Single-Writer Discipline)
1. **Callers of `_focus_continuous_box(`:** `L7116` (`_jump_to_speaker`), `L8872`, `L9154` (`_on_toggle_continuous_view`), `L10127`, `L10203`, `L13974` (`_navigate_pinned_speaker`), `L13992`/`L14000` (`on_prev_box`), `L14014`/`L14022` (`on_next_box`), `L15931`/`L15956`/`L15960`.
2. **Callers of `_set_as_active_card(`:** `L12796` (`_on_as_box0_click`), `L12819` (`_on_as_card_click`), `L12955` (`_focus_continuous_box`), `L13612` (`_apply_delta` / quick-edit sync).
3. **Callers of `_apply_as_card_visual_state(`:** ONLY `L12465` (`_patch_as_card_header`), `L12566`/`L12570` (`_set_as_active_card`).
4. **Callers of `_bind_as_pool_card(`:** ONLY `L12676`/`L12678` (`_layout_as_visible_cards`).
5. **Secondary writers in All Script region (`L11900-13100`):** Zero `<FocusIn>`/`<FocusOut>` bindings mutate card `bg`. Dialogue card `bg`/`highlightbackground` is written exclusively by `_apply_as_card_visual_state(self, card, is_active)` (`L12409-12436`), which configures `bg`, `highlightbackground`, `highlightcolor`, `highlightthickness`, and `lbl_badge` text (`▶`/`◆`) without altering `lbl_lock`/`cb_select` pack geometry or touching `_selected_boxes`.

### Failing-First Pre-Patch Probes (Run Read-Only at `HEAD` `607d1e41`)
1. **`MAP-040` Pin OFF + `2x on_next_box()`:** `highlighted = [0, 1, 2]` (`cur = 2`) — **REPRODUCED** (`3` stale highlighted cards).
2. **`MAP-040` Pin ON (`Kokkoro`) + `2x on_next_box()`:** `highlighted = [0, 2, 4]` (`cur = 4`) — **REPRODUCED** (`3` stale highlighted cards).
3. **`_on_toggle_card_lock(2)` from `4`:** `highlighted = [2, 4]` (`cur = 2`) — **REPRODUCED** (`2` stale highlighted cards because `on_toggle_lock_current_box()` calls `_patch_as_visible_card_header(b_idx)` without un-highlighting the previous active card).
4. **`MAP-041` Scroll-Driven Reuse (`1220x780`, 35 boxes):** Activate box `5` (`highlighted = [5]`) -> scroll to bottom (`highlighted = []`) -> activate box `25` (`highlighted = [25]`) -> scroll to top (`visible = [0, 1, 2, 3]`, `highlighted = []`). Confirms honestly that `_bind_as_pool_card()` already re-applies `_apply_as_card_visual_state()` on newly bound cards, while `_layout_as_visible_cards()`'s `force_rebind=False` reuse branch (`L12671-12679`) skips visual sync if a card stays in `reused_cards`.

---

## 2. Scope, Version Lock & Allowlist

### Commit 1 Allowlist (EXACTLY 7 Files — Zero `core/*.py` Edits)
1. `__init__.py` (`__version__ = "1.4.15.15"`, pure `CRLF`)
2. `misora.py` (`MAP-040`, `MAP-041` / `T-03` ONLY — pure `CRLF`, `bare_CR == 0`)
3. `tests/test_stab_w2_01_t03_all_script_highlight.py` (`CREATE ONLY`, pure `CRLF`, `<= 1` shared `MisoraApp(show_splash=False)` root in `setUpClass`/`tearDownClass`, `7` focused isolated test methods)
4. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
5. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD 607d1e41265441755b441e2171a80b5e9ac936ea; post-STAB-W2-01`; next planned work -> `STAB-W2-02` `MAP-042`, `MAP-044`)
6. `docs/project/OPEN_ISSUES.md` (resolve `MAP-040` and `MAP-041`, keep `T-03` Lifecycle `ACTIVE` / `MANUAL-PENDING` until Windows QA sign-off, pure `CRLF`)
7. `CHANGELOG.md` (`[1.4.15.15]` — `STAB-W2-01 — Internal Stabilization Patch, NOT a Public Release`, pure `LF_only`)

### Step 2 (Post-Commit N-4, NO Version Bump)
- Run `py -3.12 -B tools/generate_symbol_index.py` and `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

### Strictly Out of Scope
- `STAB-W2-02` (`MAP-042`, `MAP-044`), `STAB-W2-03` (`MAP-043`, `MAP-045`, `MAP-046`), `Wave 3` (`MAP-050..056`, `DEC-20`), `core/**`, `assets/**`, `tools/**`, `T-10` hover/multi-select features, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Design (Single Data-Driven Visual Invariant & Reuse-Path Sync)

1. **State Tracker (`MisoraApp.__init__`):** Initialize `self._as_highlighted_idx: Optional[int] = None` alongside `_as_pool_overscan`.
2. **Single Data-Driven Sweep (`_sync_as_active_highlight(self) -> None`, placed before `_set_as_active_card`):**
   - Computes `is_box0 = bool(getattr(self, "is_box0_active", False))` and `cur_idx = getattr(self, "current_box_idx", 0)`.
   - Syncs `_as_box0_card` via `self._bind_as_box0_card()` whenever `_as_box0_card` exists and `current_doc.has_metadata()` (ensuring Box 0 highlights on entry and un-highlights cleanly on exit even when `_layout_as_visible_cards()` runs before `_set_as_active_card()`).
   - Sweeps every `(b_idx, card)` in `self._as_visible_cards.items()` (~4–15 visible cards, $O(	ext{visible window})$, zero `update()` calls) and calls `self._apply_as_card_visual_state(card, (not is_box0) and (b_idx == cur_idx))` — never altering `lbl_lock`/`cb_select` pack geometry or `_selected_boxes`.
   - Sets `self._as_highlighted_idx = -1 if is_box0 else cur_idx`.
3. **Backward-Compatible `_set_as_active_card(old_idx, new_idx)`:** Preserves signature, syncs Box 0 if `old_idx == -1 or new_idx == -1`, and delegates to `_sync_as_active_highlight()`.
4. **`MAP-041` Reuse-Path Sync (`_layout_as_visible_cards`):** Adds `else:` branch when `card` is reused (`force_rebind=False` and same UID) calling `self._apply_as_card_visual_state(card, (not getattr(self, "is_box0_active", False)) and (b_idx == self.current_box_idx))`, and updates `self._as_highlighted_idx` (`None` on empty doc, `-1 if is_box0_active else current_box_idx` otherwise).
5. **Lock-Toggle Sync (`on_toggle_lock_current_box`):** Calls `self._sync_as_active_highlight()` after `self._patch_as_visible_card_header(b_idx)` in All Script mode so `_on_toggle_card_lock(box_idx)` un-highlights the previous active card.
6. **All 6 Lifecycle Reset Sites:** Reset `self._as_highlighted_idx = None` in `_clear_card_registry()`, `_render_continuous_view()`, `open_file()`, `close_file()` (when `is_active`), `_reset_editor_to_empty_state()`, and `_on_toggle_continuous_view()`.

---

## 4. Complete Explicit Unified Diffs (Commit 1 — All 7 Files)

### Projected Post-Patch File Sizes, `--numstat` & Native EOL Profiles

| File | Projected Bytes | `--numstat` (`+` / `-`) | Native EOL | Bare CR | Size Cap Check |
|---|---:|---|---|---:|---|
| `__init__.py` | 56 | `1 / 1` | `CRLF` | 0 | N/A |
| `misora.py` | 1,222,226 | `37 / 12` | `CRLF` | 0 | N/A |
| `tests/test_stab_w2_01_t03_all_script_highlight.py` | 15,454 | `363 / 0` | `CRLF` | 0 | `<= 1` shared root |
| `AGENTS.md` | 5,212 | `1 / 1` | `LF_only` | 0 | `<= 6,144` PASS |
| `PROJECT_STATE.md` | 5,995 | `10 / 10` | `CRLF` | 0 | `<= 15,360` PASS |
| `docs/project/OPEN_ISSUES.md` | 54,893 | `3 / 3` | `CRLF` | 0 | N/A |
| `CHANGELOG.md` | 180,751 | `9 / 0` | `LF_only` | 0 | N/A |

### Placeholder Resolution Checklist (To Be Resolved Post-Patch on `D:\Misora-Editor` Before Commit 1)
- `<PENDING_TARGETED_GATE_SUMMARY>` / `<PENDING_TARGETED_GATE_COUNT>` (`PROJECT_STATE.md`): Exact observed 7-suite targeted gate tally.
- `<PENDING_MONO_DISCOVER_SUMMARY>` / `<PENDING_MONO_DISCOVER_COUNT>` (`PROJECT_STATE.md`): Exact observed monolithic `discover -v` tally (plus standalone `test_v15_s11e` if GDI ceiling hits).
- `<PENDING_W2_01_PASS_COUNT>` (`PROJECT_STATE.md` `T-03`, `docs/project/OPEN_ISSUES.md` `T-03`/`MAP-040`/`MAP-041`): Exact observed `tests.test_stab_w2_01_t03_all_script_highlight` pass count (`7/7 PASS` expected).
- `<PENDING_VERIFICATION_SUMMARY>` (`CHANGELOG.md` `[1.4.15.15]`): Exact `countTestCases() == 623`, 7-suite targeted gate, and monolithic `discover -v` results on `D:\Misora-Editor`.
- `<RECORD_SHA256_AFTER_CREATION>` (Rollback script): Exact SHA-256 of `tests\test_stab_w2_01_t03_all_script_highlight.py` once created in `D:\Misora-Editor`.

### Unified Diff Patch (`git -C D:\Misora-Editor apply --check` Pre-Validated Exit `0`)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index dc672c2..f92661a 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.14` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.14`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.15` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.15`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index c17971e..4ccc74d 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,15 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.15] — 2026-12-02 (STAB-W2-01 — Internal Stabilization Patch, NOT a Public Release)
+- **`T-03` (`u-05`) All Script Stale Active-Card Highlight & Pool-Card Reuse Visual Invariant (`MAP-040`, `MAP-041` — `misora.py`):**
+  - Added `self._as_highlighted_idx: Optional[int] = None` in `MisoraApp.__init__()` and `_sync_as_active_highlight()` sweeping `_as_visible_cards` with `(not is_box0_active) and (b_idx == current_box_idx)` (plus `_bind_as_box0_card()` sync for Box 0 entry/exit) and delegated `_set_as_active_card()` to `_sync_as_active_highlight()`.
+  - Added `else:` active-visual sync in `_layout_as_visible_cards()` (`force_rebind=False` reuse branch), added `_sync_as_active_highlight()` in `on_toggle_lock_current_box()` (fixing `_on_toggle_card_lock` stale highlight), and reset `_as_highlighted_idx = None` across all 6 lifecycle sites (`_clear_card_registry`, `_render_continuous_view`, `open_file`, `close_file`, `_reset_editor_to_empty_state`, and `_on_toggle_continuous_view`).
+- **Regression Suite & Governance (`tests/test_stab_w2_01_t03_all_script_highlight.py`, `__init__.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w2_01_t03_all_script_highlight.py` (`7` tests on 1 shared withdrawn `MisoraApp` root with explicit `after`/`after_idle` teardown).
+  - Updated `__init__.__version__` (`1.4.15.15`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W2-02` `MAP-042`, `MAP-044`), and `docs/project/OPEN_ISSUES.md` (`MAP-040`/`MAP-041` resolved; `T-03` `MANUAL-PENDING` Windows QA).
+- **Verification:** `<PENDING_VERIFICATION_SUMMARY>`
+
 ## [1.4.15.14] — 2026-12-02 (STAB-W1-11 — Internal Stabilization Patch, NOT a Public Release)
 - **Load-Time External Bundle Fingerprint & Authoritative Save Verification (`MAP-020`, `DEC-18` Option B1, `DEC-21` — `core/bundle_io.py`, `core/__init__.py`, `misora.py`):**
   - Added `FileFingerprint(size, mtime_ns, sha256)`, `ExternalBundleModifiedError(BundleIOError)`, single-FD 64 KiB streaming `compute_file_fingerprint()` with `fstat` stability retry, and zero-TOCTOU `load_bundle_story_with_fingerprint()` while preserving thin 4-tuple `load_bundle_story()` stamping `doc._source_fingerprint` and `BUG-04` env disposal.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index de8709b..0c92c25 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-02 `STAB-W1-11` (`MAP-020`, `DEC-18`, `E.3`) on `v1.4.15.14` (base HEAD `70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c`; post-STAB-W1-11)<br>
+**Last reconciled:** 2026-12-02 `STAB-W2-01` (`T-03`, `MAP-040`, `MAP-041`) on `v1.4.15.15` (base HEAD `607d1e41265441755b441e2171a80b5e9ac936ea`; post-STAB-W2-01)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.14` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.15` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-11 on `v1.4.15.14` — Wave 1 COMPLETE)
+## 2. Verification baseline (STAB-W2-01 on `v1.4.15.15` — `T-03` Automated Fix, `MANUAL-PENDING`)
 
-`616` discovered test methods (`countTestCases() == 616`, `+8` in `test_stab_w1_11_bundle_external_fingerprint`, `0` Tk roots / `0` GDI handles): targeted 14-suite gate `108 PASS + 10 SKIP + 0 FAIL + 0 ERROR` (`17/17` `skipped=3` in `28.848s` + `42/42` `skipped=7` in `70.685s` + `49/49` in `43.677s`; `test_s2_dirty_contract::test_07` PASS); monolithic `unittest discover -s tests -v` cleared `557 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; hit Windows GDI `Fail to create pixmap with Tk_GetPixmap` in trailing `test_v15_s11e`; standalone `test_v15_s11e` passed `9/9 OK` in `27.892s`). `MAP-020` (`DEC-18` Option B1 load-time bundle fingerprint + authoritative `save_bundle_story` SHA-256 verification + `DEC-21` precedence) and `E.3` (`test_s2_dirty_contract::test_07` fixture drift) resolved with **0 non-fixture failures**, completing **Wave 1** (all 35 canonical Wave 1 entries + `STAB-EXTRA-01/02` resolved).
+`623` discovered test methods (`countTestCases() == 623`, `+7` in `test_stab_w2_01_t03_all_script_highlight` on 1 shared withdrawn `MisoraApp` root): targeted 7-suite gate `<PENDING_TARGETED_GATE_SUMMARY>`; monolithic `unittest discover -s tests -v`: `<PENDING_MONO_DISCOVER_SUMMARY>`. `MAP-040` and `MAP-041` (`T-03` All Script stale highlight) resolved via `_sync_as_active_highlight()` + `_layout_as_visible_cards()` reused-card sync + `_on_toggle_card_lock` active sync (`MANUAL-PENDING` Windows QA `M-1..M-6`).
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | `616` |
-| Targeted 14-suite gate | `108 PASS + 10 SKIP + 0 FAIL + 0 ERROR` |
-| Monolithic `discover -v` | `557 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; trailing `test_v15_s11e` `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | `623` |
+| Targeted 7-suite gate | `<PENDING_TARGETED_GATE_COUNT>` |
+| Monolithic `discover -v` | `<PENDING_MONO_DISCOVER_COUNT>` |
 
-**`616` is the total discovered count, not `616` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`; `test_s2_dirty_contract::test_07` resolved).
+**`623` is the total discovered count, not `623` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -35,7 +35,7 @@
 
 - **T-08a (`BUG-UI-TOOLTIP-CLIP-01`):** `ACTIVE`. ToolTip clamping is `QA-VERIFIED` (`10/10` TDD + Windows QA `M-1..M-6 PASS` @ `215bfe8`/`8488fe1`); main-window off-screen `_deferred_restore()` / `sanitize_window_geometry()` sub-item remains open (`MAP-042`).
 - **T-08b:** `ACTIVE` (`CONFIRMED` @ `3edf43e` + `ROOT-CAUSE: SOURCE-OBSERVED` at `minsize(980, 620)` / non-wrapping action bar, `MAP-043`).
-- **T-03 (`u-05`):** `ACTIVE` (`CONFIRMED` Windows 8 reproductions / 4 screenshots + `ROOT-CAUSE: SOURCE-OBSERVED` in `_set_as_active_card()` / pre-mutating callers `MAP-040` and pool-card recycling `MAP-041`; `_selected_boxes` hypothesis disproven).
+- **T-03 (`u-05`):** `ACTIVE` (`MANUAL-PENDING` Windows QA `M-1..M-6`; automated `MAP-040` / `MAP-041` fix + TDD `<PENDING_W2_01_PASS_COUNT>` in `STAB-W2-01` via `_sync_as_active_highlight()` and `_layout_as_visible_cards()`).
 
 Three non-fixture test-hygiene failures resolved in `STAB-W0-01` (`v1.4.15.1`): `test_phase3_performance_config.py::test_05`, `test_s9c_workspace_safety.py::test_04`, and `test_v15_s01_stability_remediation.py::test_probe_8_rebrand_and_derived_version`.
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Wave 1 COMPLETE (`STAB-W1-01`..`STAB-W1-11` closed). Next planned work: `Wave 2 / STAB-W2-01` (`MAP-040..046`: `T-03`, `T-08a`, `T-08b`, `MAP-044` — NOT AUTHORIZED for code edits until explicit Project Lead charter & `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W2-02` (`MAP-042`, `MAP-044`: `T-08a` startup geometry + Win32 x64 `HMONITOR` — NOT AUTHORIZED for code edits until explicit Project Lead charter & `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index f1e4924..b5df207 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.14"
+__version__ = "1.4.15.15"
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 705443c..6a5b831 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -17,7 +17,7 @@ An item may carry multiple evidence notes, e.g. `REPORTED + NEEDS-REPRO`. Do not
 |---|---|---|---|---|
 | **T-01** | `BUG-UI-EMPTY-STATE-01` | `CONFIRMED` | `HISTORICAL-REFERENCE` | **Closed (automated TDD `11/11 PASS` + Windows Manual QA `M-1..M-12 PASS` on `v1.4.15`).** Root cause: `_update_empty_state_visibility()` (`misora.py:9763-9786`) used `winfo_ismapped()` across 8 checks, returning `0` while root `Tk()` was withdrawn (startup / splash / `_deferred_restore()`), leaving `gd_scroll_wrap` and `empty_state_frame` dual-packed. Fixed via 8 `winfo_manager() == "pack"` / `!= "pack"` checks (`8	8	misora.py`, `23912` lines preserved), protected by `tests/test_t01_empty_state_overlay.py`. **Manual QA (`T-01_Walkthrough.md` M-1..M-11 PASS, noting Plan-vs-Walkthrough M-11/M-12 remap; M-12 operator sign-off):** OS Windows 11 (`Microsoft Windows [Version 10.0.26100.6725]`), Display/DPI `1920x1080`, `125% DPI`, Build/HEAD `v1.4.15` @ `33b6f7dc10dcb86b853aa71ab833864eeb843dfa`, Operator Project Lead. |
 | **T-02** | `u-08` | `CONFIRMED` | `HISTORICAL-REFERENCE` | **Closed (automated TDD `8/8 PASS` + Windows Manual QA `M-1..M-4 PASS` on `v1.4.15`).** Overflow indicator tooltip (`lbl_char_overflow`, adjacent to `btn_next`; `btn_next` tooltip was already correct) displayed stale `"50 x 3"` / `"50 digit-widths"` instead of `"54d x 3"` / `"54 digit-widths"` after S09 calibration changed `DIALOGUE_MAX_DIGITS` from `50` to `54`. Fixed (`5	5	misora.py`, `23912` lines preserved): `misora.py:5577` converted to dynamic f-string (`DIALOGUE_MAX_DIGITS`/`DIALOGUE_MAX_LINES`), `misora.py:5578` updated to describe dual-font measurement (`active editor font` line widths against `fixed reference boundary`), and 3 stale docstrings (`_get_ruler_measure_font`, `_update_char_overflow_indicator`, `_draw_single_pixel_ruler`) updated from `50d`/`50` to `54d`/`54`. Protected by `tests/test_t02_next_tooltip.py` (`4` Probes + `4` Guards). **Windows Manual QA (`M-1..M-4 PASS`):** `v1.4.15` @ `3edf43e11b3479ac6ab1b20adb03a6e6ad8abfcd`, Windows 11 `10.0.26100.6725`, `1920x1080` 100% & 125% DPI, Project Lead. M-1/M-2 (tooltip text `"Native 54d x 3 dialogue rule..."`) confirmed at both DPI scales; M-3 (Next/Prev tooltips unaffected) confirmed; M-4 (label dynamic update) confirmed `54/54d · 1/3L` with red indicator on overflow. **T-02 addressed the stale tooltip/docstring only; it is not the same scope as T-08a (window position/DPI layout).** `tools/generate_symbol_index.py --check` → `CHECK PASS` at `3edf43e`. |
-| **T-03** | `u-05` | `CONFIRMED` + `ROOT-CAUSE: SOURCE-OBSERVED` | `ACTIVE` | **Report:** Pin in All Script turns speaker jumps into multi-select, leaving orphaned purple highlight cards. **Windows 8 reproductions (4 screenshots) on `v1.4.15` @ `3edf43e`, Windows 11 `10.0.26100.6725`, `1920x1080` 100% DPI, Project Lead.** RAW observations (Dialogue → All Script then back): (i) Initial Dialogue → All Script switch renders 1 active card cleanly. (ii) Switching Dialogue and back clears accumulated highlights. **Repro 1:** `#004` active/white, `#003`/`#005`/`#007` orphaned purple. **Repro 5:** `#003` active/white, `#002`/`#004`/`#005`/`#006` orphaned purple. **Repro 6/7:** Clicking `#003` then `#006` turns ONLY the immediately-previous active `#003` white while earlier orphans `#002`/`#004`/`#005` remain purple. **Repro 8:** Shortcuts navigate `#006..#010` purple with Pin OFF & Select Box OFF while `[ ]` checkbox stays empty. **Root cause (`SOURCE-OBSERVED`, `MAP-040` / `MAP-041`):** `_selected_boxes` hypothesis **DISPROVEN** (Select Box ops do not drive card `highlight_bg`). Primary cause (`MAP-040`): `on_next_box` (`misora.py:13409-13412`), `on_prev_box` (`13387-13392`), `_navigate_pinned_speaker` (`13348-13364`), and `_jump_to_speaker` (`7016-7019`) mutate `current_box_idx` / `is_box0_active` *before* calling `_focus_continuous_box` (`12459`), so `_set_as_active_card(old_idx, new_idx)` (`12087-12101`) receives `old_idx == new_idx` and skips un-highlighting the previous card. Secondary cause (`MAP-041`): `_bind_as_pool_card` / `_layout_as_visible_cards` (`12114-12220`) do not reset recycled card visual state. |
+| **T-03** | `u-05` | `CONFIRMED` + `AUTOMATED-FIXED` + `MANUAL-PENDING` | `ACTIVE` | **Automated fix + TDD (`<PENDING_W2_01_PASS_COUNT>` on `v1.4.15.15`, `STAB-W2-01`; Windows manual QA `M-1..M-6` `MANUAL-PENDING` before closure).** **Report:** Pin in All Script turns speaker jumps into multi-select, leaving orphaned purple highlight cards. **Windows 8 reproductions (4 screenshots) on `v1.4.15` @ `3edf43e`, Windows 11 `10.0.26100.6725`, `1920x1080` 100% DPI, Project Lead.** RAW observations (Dialogue → All Script then back): (i) Initial Dialogue → All Script switch renders 1 active card cleanly. (ii) Switching Dialogue and back clears accumulated highlights. **Repro 1:** `#004` active/white, `#003`/`#005`/`#007` orphaned purple. **Repro 5:** `#003` active/white, `#002`/`#004`/`#005`/`#006` orphaned purple. **Repro 6/7:** Clicking `#003` then `#006` turns ONLY the immediately-previous active `#003` white while earlier orphans `#002`/`#004`/`#005` remain purple. **Repro 8:** Shortcuts navigate `#006..#010` purple with Pin OFF & Select Box OFF while `[ ]` checkbox stays empty. **Root cause (`SOURCE-OBSERVED`, `MAP-040` / `MAP-041`):** `_selected_boxes` hypothesis **DISPROVEN** (Select Box ops do not drive card `highlight_bg`). Primary cause (`MAP-040`): `on_next_box` (`misora.py:13409-13412`), `on_prev_box` (`13387-13392`), `_navigate_pinned_speaker` (`13348-13364`), and `_jump_to_speaker` (`7016-7019`) mutate `current_box_idx` / `is_box0_active` *before* calling `_focus_continuous_box` (`12459`), so `_set_as_active_card(old_idx, new_idx)` (`12087-12101`) receives `old_idx == new_idx` and skips un-highlighting the previous card. Secondary cause (`MAP-041`): `_bind_as_pool_card` / `_layout_as_visible_cards` (`12114-12220`) do not reset recycled card visual state. |
 | **T-04** | `u-02` | `CONFIRMED` | `HISTORICAL-REFERENCE` | **Closed (automated TDD `12/12 PASS` + Windows Manual QA `M-1..M-9 PASS` on `v1.4.15` @ `02de57f148747d9dbf71574e0748fa66c80a8925`, Project Lead).** Root cause: (1) `_apply_overflow_highlights()` (`misora.py:13639-13668`) tagged only horizontal `overflow_raw_start` tails and omitted full-line highlights for lines `>= 4`; (2) `_update_char_overflow_indicator()` (`misora.py:13613-13637`) rounded sub-digit width overflow (`pixel_width > safe_w` with `round(max_px / digit_w) <= 54`) to `54/54d` without a `>` prefix. Fixed (`7	4	misora.py`, `24,004` lines): added `if ln >= 4:` full-line `line_overflow` branch in `_apply_overflow_highlights()` + `d_prefix = ">"` when `has_width_overflow and d_equiv <= DIALOGUE_MAX_DIGITS` in `_update_char_overflow_indicator()`. Protected by `tests/test_t04_overflow_line4_numerator.py` (`4` Probes + `8` Guards, `12/12 OK`); targeted suites `31/31 OK`; combined split coverage across `516` methods: `473 PASS + 35 SKIP + 6 FAIL + 2 ERROR` (monolithic `discover` hit pre-existing `Tcl_AsyncDelete` teardown abort; `0` new regressions). `tools/generate_symbol_index.py --check` drift is transient N-4 (regeneration deferred to Project Lead post-commit). |
 
 ## B. T-05..T-10 — proposals requiring triage/design sign-off
@@ -196,8 +196,8 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 
 | ID | Sev | Evidence | Target | Summary |
 |---|---|---|---|---|
-| **MAP-040** | P2 | `SOURCE-OBSERVED` (symptom `CONFIRMED`) | `misora.py:7016-7019, 12087-12101, 12459, 13348-13412` | **`T-03` primary root cause:** Nav callers (`on_next_box`, `on_prev_box`, `_navigate_pinned_speaker`, `_jump_to_speaker`) mutate `current_box_idx` before `_focus_continuous_box()`, so `_set_as_active_card(old_idx, new_idx)` sees `old_idx == new_idx` and skips un-highlighting. (`_selected_boxes` disproven.) |
-| **MAP-041** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:12041-12060, 12114-12220` | **`T-03` secondary:** `_bind_as_pool_card` / `_layout_as_visible_cards` recycle pool cards without resetting active highlight styling. |
+| **MAP-040** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W2-01` `2026-12-02`; `T-03` `MANUAL-PENDING`) | `misora.py:MisoraApp._sync_as_active_highlight, _set_as_active_card, on_toggle_lock_current_box, _clear_card_registry, _render_continuous_view, open_file, close_file, _reset_editor_to_empty_state, _on_toggle_continuous_view` | **RESOLVED (automated TDD; Windows QA `MANUAL-PENDING`):** Added `_as_highlighted_idx` tracker and `_sync_as_active_highlight()` sweeping `_as_visible_cards` with `(not is_box0_active) and (b_idx == current_box_idx)` (syncing `_bind_as_box0_card()` when entering/leaving Box 0), delegated `_set_as_active_card()` to `_sync_as_active_highlight()`, synced active highlight in `on_toggle_lock_current_box()` (fixing `_on_toggle_card_lock` stale highlight), and reset `_as_highlighted_idx` across all 6 lifecycle sites. Verified by `tests/test_stab_w2_01_t03_all_script_highlight.py` (`<PENDING_W2_01_PASS_COUNT>`). |
+| **MAP-041** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W2-01` `2026-12-02`) | `misora.py:MisoraApp._layout_as_visible_cards` | **RESOLVED:** Pre-patch probe confirmed `_bind_as_pool_card()` already re-applied `_apply_as_card_visual_state()` on newly bound cards, while `_layout_as_visible_cards()`'s `force_rebind=False` reuse branch skipped visual sync. Added `else:` visual sync in `_layout_as_visible_cards()` plus `_as_highlighted_idx` sync, ensuring reused visible cards always match `(not is_box0_active) and (b_idx == current_box_idx)`. Verified by `tests/test_stab_w2_01_t03_all_script_highlight.py` (`<PENDING_W2_01_PASS_COUNT>`). |
 | **MAP-042** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:734-763, 2417-2512, 3067` | **`T-08a` open sub-item:** `sanitize_window_geometry()` regex rejects `+-N` offsets, clamps to primary screen only (ignoring `_get_work_area()`), and `_deferred_restore()` does not re-clamp after `deiconify()`. |
 | **MAP-043** | P2 | `SOURCE-OBSERVED` (symptom `CONFIRMED`) | `misora.py:2121-2125, 9092-9132` | **`T-08b` snap-half (~960px):** `minsize(980, 620)` exceeds 960 px half-screen width and right action bar does not wrap. |
 | **MAP-044** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:7132-7167` | `_get_monitor_work_area()` calls Win32 `MonitorFromPoint` / `GetMonitorInfoW` without `argtypes`/`restype` (64-bit `HMONITOR` truncation risk). |
diff --git a/misora.py b/misora.py
index c527c97..7262775 100644
--- a/misora.py
+++ b/misora.py
@@ -2267,6 +2267,7 @@ class MisoraApp(tk.Tk):
         self._as_body_w: int = 480
         self._as_body_h: int = 68
         self._as_pool_overscan: int = 3
+        self._as_highlighted_idx: Optional[int] = None
         self._bottom_tab: str = "raw"
         self._qe_session: Optional[Dict[str, Any]] = None
         self._qe_seg_widgets: List[tk.Text] = []
@@ -9130,6 +9131,7 @@ class MisoraApp(tk.Tk):
     def _on_toggle_continuous_view(self) -> None:
         """Switch Game Display between Dialogue mode and Virtualized All Script mode (U-05 / S10)."""
         self._flush_quick_edit_session()
+        self._as_highlighted_idx = None
         if self.var_continuous_view.get():
             char_offset = 0
             try:
@@ -9882,6 +9884,7 @@ class MisoraApp(tk.Tk):
         self.current_text_obj = staged["obj"]
         self.is_bundle_file = is_bundle
         self._plain_text_content = plain_text
+        self._as_highlighted_idx = None
 
         if staged["kind"] == "cache":
             entry = staged["entry"]
@@ -10847,6 +10850,7 @@ class MisoraApp(tk.Tk):
         self._card_widgets.clear()
         if hasattr(self, "_as_visible_cards"):
             self._as_visible_cards.clear()
+        self._as_highlighted_idx = None
         if hasattr(self, "_as_slots"):
             self._as_slots.clear()
         if hasattr(self, "_as_slot_offsets"):
@@ -12553,21 +12557,31 @@ class MisoraApp(tk.Tk):
             if card.winfo_exists() and card.bound_box_idx == b_idx:
                 self._patch_as_card_header(card, b_idx)
 
-    def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:
-        """Update active box highlight in-place on only the old and new visible cards (U-04)."""
+    def _sync_as_active_highlight(self) -> None:
+        """Enforce the single-active-card visual invariant across all visible All Script cards (MAP-040/041)."""
+        is_box0 = bool(getattr(self, "is_box0_active", False))
+        cur_idx = getattr(self, "current_box_idx", 0)
+        target_idx: int = -1 if is_box0 else cur_idx
+
         box0 = getattr(self, "_as_box0_card", None)
         if box0 is not None and box0.winfo_exists() and self.current_doc and self.current_doc.has_metadata():
-            if old_idx == -1 or new_idx == -1:
-                self._bind_as_box0_card()
+            self._bind_as_box0_card()
+
         vis_cards = getattr(self, "_as_visible_cards", {})
-        if old_idx is not None and old_idx >= 0 and old_idx != new_idx:
-            old_card = vis_cards.get(old_idx)
-            if old_card is not None and old_card.winfo_exists() and old_card.bound_box_idx == old_idx:
-                self._apply_as_card_visual_state(old_card, False)
-        if new_idx >= 0:
-            new_card = vis_cards.get(new_idx)
-            if new_card is not None and new_card.winfo_exists() and new_card.bound_box_idx == new_idx:
-                self._apply_as_card_visual_state(new_card, True)
+        for b_idx, card in list(vis_cards.items()):
+            if card is not None and card.winfo_exists() and card.bound_box_idx == b_idx:
+                is_active = (not is_box0) and (b_idx == cur_idx)
+                self._apply_as_card_visual_state(card, is_active)
+
+        self._as_highlighted_idx = target_idx
+
+    def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:
+        """Update active box highlight in-place across visible cards via single data-driven sweep (MAP-040)."""
+        if old_idx == -1 or new_idx == -1:
+            box0 = getattr(self, "_as_box0_card", None)
+            if box0 is not None and box0.winfo_exists() and self.current_doc and self.current_doc.has_metadata():
+                self._bind_as_box0_card()
+        self._sync_as_active_highlight()
 
     def _update_as_scrollbar_thumb(self, viewport_h: int) -> None:
         if not hasattr(self, "cont_scroll_y") or not self.cont_scroll_y.winfo_exists():
@@ -12591,6 +12605,7 @@ class MisoraApp(tk.Tk):
             return
         if not self.current_doc or not self._as_slots:
             self._as_visible_cards.clear()
+            self._as_highlighted_idx = None
             for card in self._as_card_pool:
                 card.bound_box_idx = None
                 card.bound_box_uid = None
@@ -12676,6 +12691,9 @@ class MisoraApp(tk.Tk):
                 self._bind_as_pool_card(card, b_idx)
             elif force_rebind or card.bound_box_uid != _get_box_uid(self.current_doc.boxes[b_idx]):
                 self._bind_as_pool_card(card, b_idx)
+            else:
+                is_active = (not getattr(self, "is_box0_active", False)) and (b_idx == self.current_box_idx)
+                self._apply_as_card_visual_state(card, is_active)
             new_visible[b_idx] = card
             self.cont_canvas.coords(card.win_id, pad_x, int(round(s_top - self._as_scroll_y)))
             self.cont_canvas.itemconfigure(card.win_id, state="normal", width=card_w, height=s_h)
@@ -12687,6 +12705,7 @@ class MisoraApp(tk.Tk):
                 self.cont_canvas.itemconfigure(card.win_id, state="hidden")
 
         self._as_visible_cards = new_visible
+        self._as_highlighted_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
 
     def _on_as_scrollbar(self, *args: Any) -> None:
         """Scrollbar command driving virtualized All Script scroll offset."""
@@ -12842,6 +12861,7 @@ class MisoraApp(tk.Tk):
         editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
 
         try:
+            self._as_highlighted_idx = None
             self._card_widgets.clear()
             self._all_script_block_ranges.clear()
             self._all_script_line_to_box.clear()
@@ -14078,6 +14098,8 @@ class MisoraApp(tk.Tk):
         if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
             if hasattr(self, "_patch_as_visible_card_header"):
                 self._patch_as_visible_card_header(b_idx)
+            if hasattr(self, "_sync_as_active_highlight"):
+                self._sync_as_active_highlight()
             self._update_raw_view()
         else:
             self._update_views()
@@ -18048,6 +18070,7 @@ class MisoraApp(tk.Tk):
             self._selected_boxes.clear()
         if hasattr(self, "_reset_speaker_pin"):
             self._reset_speaker_pin(notify=False)
+        self._as_highlighted_idx = None
         if hasattr(self, "_clear_card_registry"):
             self._clear_card_registry()  # S4: prune stale card refs before view reset
         if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
@@ -18095,6 +18118,8 @@ class MisoraApp(tk.Tk):
                 if not self._save_document_entry(doc_key):
                     return False
 
+        if is_active:
+            self._as_highlighted_idx = None
         if is_active and hasattr(self, "_cancel_mtl_all_batch"):
             self._cancel_mtl_all_batch()
 
diff --git a/tests/test_stab_w2_01_t03_all_script_highlight.py b/tests/test_stab_w2_01_t03_all_script_highlight.py
new file mode 100644
index 0000000..1a7c1fa
--- /dev/null
+++ b/tests/test_stab_w2_01_t03_all_script_highlight.py
@@ -0,0 +1,363 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w2_01_t03_all_script_highlight.py
+=================================================
+Regression suite for STAB-W2-01 (T-03 / MAP-040 / MAP-041):
+  - Single-active-card highlight invariant across All Script navigation,
+    speaker pin, direct card clicks, Box 0 entry/exit, pool-card scroll reuse,
+    lock-toggle / structural edits / lifecycle resets, S15 multi-select
+    preservation, reserved lock slot x-position parity, and O(1) nav perf.
+  - Uses ONE shared MisoraApp(show_splash=False) root in setUpClass/tearDownClass
+    with explicit after/after_idle cancellation, destroy(), _default_root=None,
+    and gc.collect().
+"""
+
+from __future__ import annotations
+
+import gc
+import shutil
+import sys
+import tempfile
+import tkinter as tk
+import unittest
+from pathlib import Path
+from unittest.mock import patch
+
+REPO_ROOT = Path(__file__).resolve().parent.parent
+if str(REPO_ROOT) not in sys.path:
+    sys.path.insert(0, str(REPO_ROOT))
+
+import misora  # noqa: E402
+from core.story_ast import BoxSnapshot, Record, StoryDocument  # noqa: E402
+
+
+class TestStabW201T03AllScriptHighlight(unittest.TestCase):
+    """Real-root regression tests for T-03 (MAP-040 / MAP-041)."""
+
+    tmp_dir: Path
+    config_path: Path
+    orig_config_path: Path
+    patches: list
+    app: misora.MisoraApp
+
+    @classmethod
+    def setUpClass(cls) -> None:
+        cls.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_w2_01_"))
+        cls.config_path = cls.tmp_dir / "misora_config.json"
+        cls.config_path.write_text("{}", encoding="utf-8")
+        cls.orig_config_path = misora.CONFIG_PATH
+        cls.patches = [
+            patch.object(misora, "CONFIG_PATH", cls.config_path),
+            patch.object(misora.messagebox, "askyesno", return_value=True),
+            patch.object(misora.messagebox, "askyesnocancel", return_value=False),
+            patch.object(misora.messagebox, "showinfo", return_value=None),
+            patch.object(misora.messagebox, "showwarning", return_value=None),
+            patch.object(misora.messagebox, "showerror", return_value=None),
+        ]
+        for p in cls.patches:
+            p.start()
+        try:
+            cls.app = misora.MisoraApp(restore_session=False, show_splash=False)
+            cls.app._test_bypass_dialogs = True
+            cls.app.geometry("1220x780+40+40")
+            cls.app.withdraw()
+            cls.app.backup_folder = str(cls.tmp_dir / "backups")
+            cls.app.update_idletasks()
+        except Exception:
+            for p in reversed(cls.patches):
+                try:
+                    p.stop()
+                except Exception:
+                    pass
+            misora.CONFIG_PATH = cls.orig_config_path
+            shutil.rmtree(cls.tmp_dir, ignore_errors=True)
+            raise
+
+    @classmethod
+    def tearDownClass(cls) -> None:
+        app = getattr(cls, "app", None)
+        if app is not None:
+            try:
+                if hasattr(app, "logger") and app.logger:
+                    app.logger.close()
+            except Exception:
+                pass
+            try:
+                for job_id in app.tk.call("after", "info"):
+                    try:
+                        app.after_cancel(job_id)
+                    except Exception:
+                        pass
+            except Exception:
+                pass
+            try:
+                app.destroy()
+            except Exception:
+                pass
+        tk._default_root = None
+        for p in reversed(getattr(cls, "patches", [])):
+            try:
+                p.stop()
+            except Exception:
+                pass
+        misora.CONFIG_PATH = cls.orig_config_path
+        shutil.rmtree(cls.tmp_dir, ignore_errors=True)
+        gc.collect()
+
+    def setUp(self) -> None:
+        app = self.app
+        app.is_dirty = False
+        app.open_documents.clear()
+        app.current_box_idx = 0
+        app.is_box0_active = False
+        app._selected_boxes.clear()
+        app._is_speaker_pinned = False
+        app._pinned_speaker_name = None
+        app._as_highlighted_idx = None
+        app.var_select_box_mode.set(False)
+        app.var_continuous_view.set(False)
+        self._load_story(n_boxes=12, with_meta=True, name="w2_01_story.v2.txt")
+        app.var_continuous_view.set(True)
+        app._on_toggle_continuous_view()
+        app.update_idletasks()
+
+    def _load_story(self, n_boxes: int = 12, with_meta: bool = True, name: str = "story.v2.txt") -> Path:
+        recs: list[Record] = []
+        if with_meta:
+            recs.extend([
+                Record(cmd_id=0, cmd_name="fade", args=["Episode Title"]),
+                Record(cmd_id=1, cmd_name="log", args=["Synopsis text."]),
+                Record(cmd_id=32, cmd_name="cmd_32", args=["Chapter Sub"]),
+            ])
+        speakers = ["Pecorine", "Kokkoro", "Kyaru"]
+        for i in range(n_boxes):
+            if i > 0:
+                recs.append(Record(cmd_id=10, cmd_name="touch", args=[]))
+            recs.append(Record(cmd_id=6, cmd_name="print", args=[speakers[i % 3], f"Box {i + 1} line."]))
+        doc = StoryDocument(recs)
+        p = self.tmp_dir / name
+        p.write_text(doc.to_v2_text(), encoding="utf-8")
+        self.app.open_file(p, reload_from_disk=True)
+        self.app.update_idletasks()
+        return p
+
+    def _highlighted_visible_indices(self) -> list[int]:
+        hl = self.app.theme["highlight_bg"]
+        out: list[int] = []
+        for b_idx, card in sorted(self.app._as_visible_cards.items()):
+            if card.winfo_exists() and card.cget("bg") == hl:
+                out.append(b_idx)
+        return out
+
+    def _assert_single_active(self, expected_idx: int) -> None:
+        hl_list = self._highlighted_visible_indices()
+        self.assertEqual(hl_list, [expected_idx], f"Expected strictly [{expected_idx}] highlighted, got {hl_list}")
+        card = self.app._as_visible_cards[expected_idx]
+        self.assertEqual(card.cget("highlightbackground"), self.app.theme["misora_pink"])
+        self.assertIn("▶", card.lbl_badge.cget("text"))
+        for b_idx, c in self.app._as_visible_cards.items():
+            if b_idx != expected_idx and c.winfo_exists():
+                self.assertEqual(c.cget("bg"), self.app.theme["bg_panel"])
+                self.assertIn("◆", c.lbl_badge.cget("text"))
+
+    def test_01_repro1_repro2_pin_on_navigation_single_active(self) -> None:
+        """Repro 1 & 2: Pin ON + on_next_box/on_prev_box keeps strictly 1 active card and leaves _selected_boxes empty."""
+        app = self.app
+        for sel_mode in (False, True):
+            with self.subTest(select_box_mode=sel_mode):
+                app.var_select_box_mode.set(sel_mode)
+                app._on_toggle_select_box_mode()
+                app._selected_boxes.clear()
+                app._is_speaker_pinned = True
+                app._pinned_speaker_name = "Pecorine"
+                app._focus_continuous_box(0)
+                self._assert_single_active(0)
+
+                app.on_next_box()
+                self._assert_single_active(3)
+                app.on_next_box()
+                self._assert_single_active(6)
+                app.on_prev_box()
+                self._assert_single_active(3)
+                app.on_prev_box()
+                self._assert_single_active(0)
+
+                self.assertEqual(app._selected_boxes, set())
+                for c in app._as_visible_cards.values():
+                    if c.winfo_exists():
+                        txt = c.lbl_sel.cget("text")
+                        self.assertNotIn("[x]", txt)
+
+    def test_02_repro8_pin_off_navigation_and_jump_index0_safe(self) -> None:
+        """Repro 8: Pin OFF + Select Box OFF navigation and _jump_to_speaker preserve strictly 1 active card (incl. idx 0)."""
+        app = self.app
+        self._assert_single_active(0)
+
+        # 0 -> 1 -> 2 -> 1 -> 0 (guards index-0 `is not None` discipline)
+        app.on_next_box()
+        self._assert_single_active(1)
+        app.on_next_box()
+        self._assert_single_active(2)
+        app.on_prev_box()
+        self._assert_single_active(1)
+        app.on_prev_box()
+        self._assert_single_active(0)
+
+        # _jump_to_speaker across visible cards
+        app._jump_to_speaker("Kyaru")
+        self._assert_single_active(2)
+        app._jump_to_speaker("Pecorine")
+        self._assert_single_active(0)
+
+    def test_03_repro6_repro7_card_click_interleaved_with_nav(self) -> None:
+        """Repro 6 & 7: Direct _on_as_card_click interleaved with on_next_box/Pin leaves zero orphan highlights."""
+        app = self.app
+        app._on_as_card_click(app._as_visible_cards[2])
+        self._assert_single_active(2)
+        app.on_next_box()
+        self._assert_single_active(3)
+        app._on_as_card_click(app._as_visible_cards[0])
+        self._assert_single_active(0)
+
+        app._is_speaker_pinned = True
+        app._pinned_speaker_name = "Kokkoro"
+        app.on_next_box()
+        self._assert_single_active(1)
+        app._on_as_card_click(app._as_visible_cards[2])
+        self._assert_single_active(2)
+
+    def test_04_box0_entry_exit_zero_dialogue_highlighted(self) -> None:
+        """Entering Box 0 leaves 0 dialogue cards highlighted and preserves Box 0 styling; returning restores 1."""
+        app = self.app
+        self._assert_single_active(0)
+
+        app.on_prev_box()  # enters Box 0
+        self.assertTrue(app.is_box0_active)
+        self.assertEqual(self._highlighted_visible_indices(), [])
+        self.assertEqual(app._as_highlighted_idx, -1)
+        self.assertEqual(app._as_box0_card.hdr.cget("bg"), app.theme["highlight_bg"])
+
+        app.on_next_box()  # returns to Box 0 -> Dialogue 0
+        self.assertFalse(app.is_box0_active)
+        self._assert_single_active(0)
+        self.assertNotEqual(app._as_box0_card.hdr.cget("bg"), app.theme["highlight_bg"])
+
+        app._on_as_box0_click()
+        self.assertTrue(app.is_box0_active)
+        self.assertEqual(self._highlighted_visible_indices(), [])
+        app._focus_continuous_box(2)
+        self._assert_single_active(2)
+
+    def test_05_map041_real_canvas_scroll_reuse_force_rebind_false(self) -> None:
+        """MAP-041: Scrolling off-screen and back (force_rebind=False) never leaves stale highlight on recycled cards."""
+        app = self.app
+        self._load_story(n_boxes=35, with_meta=True, name="w2_01_scroll35.v2.txt")
+        app.var_continuous_view.set(True)
+        app._render_continuous_view()
+        app.update_idletasks()
+
+        # Activate box 1 (visible at top), scroll far down, activate box 25, scroll back to top
+        app._focus_continuous_box(1)
+        app.update()
+        self._assert_single_active(1)
+
+        app._as_scroll_y = float(app._as_total_height)
+        app._layout_as_visible_cards()
+        app.update()
+        self.assertEqual(self._highlighted_visible_indices(), [])
+
+        app._focus_continuous_box(25)
+        app.update()
+        self._assert_single_active(25)
+
+        app._as_scroll_y = 0.0
+        app._layout_as_visible_cards()
+        app.update()
+        self.assertIn(1, app._as_visible_cards)
+        self.assertEqual(app._as_visible_cards[1].cget("bg"), app.theme["bg_panel"])
+        self._assert_single_active(25 if 25 in app._as_visible_cards else -999) if 25 in app._as_visible_cards else self.assertEqual(self._highlighted_visible_indices(), [])
+
+        # Also test force_rebind=False reuse branch directly when card stays in reused_cards
+        app._focus_continuous_box(1)
+        app.update()
+        self._assert_single_active(1)
+        app.current_box_idx = 2
+        app._layout_as_visible_cards(force_rebind=False)
+        self._assert_single_active(2)
+
+    def test_06_lock_toggle_structural_shift_and_lifecycle_resets(self) -> None:
+        """_on_toggle_card_lock, structural insert/delete, and open/close/view-toggle reset highlight cleanly."""
+        app = self.app
+        app._focus_continuous_box(2)
+        self._assert_single_active(2)
+
+        # Clicking lock on non-active card 0 moves active to 0 and clears 2
+        app._on_toggle_card_lock(0)
+        self._assert_single_active(0)
+
+        # Structural insert at 0 shifts cards; re-render preserves strictly 1 active card
+        snap = BoxSnapshot(speaker="Pecorine", voice_cue="", kind="print", seg_texts=["Inserted"])
+        app.current_doc.insert_box(0, snap)
+        app.current_box_idx = 1
+        app._render_continuous_view()
+        self._assert_single_active(1)
+
+        # View toggle resets _as_highlighted_idx
+        app.var_continuous_view.set(False)
+        app._on_toggle_continuous_view()
+        self.assertIsNone(app._as_highlighted_idx)
+        app.var_continuous_view.set(True)
+        app._on_toggle_continuous_view()
+        self._assert_single_active(1)
+
+        # Lifecycle open_file & close_file reset stale _as_highlighted_idx cleanly
+        p2 = self._load_story(n_boxes=4, with_meta=False, name="w2_01_second.v2.txt")
+        self._assert_single_active(0)
+        app.is_dirty = False
+        app.open_documents[p2]["dirty"] = False
+        self.assertTrue(app.close_file(p2))
+        self._assert_single_active(1)
+        # Closing remaining file resets to empty state with _as_highlighted_idx == None
+        for rem in list(app.open_documents.keys()):
+            app.is_dirty = False
+            app.open_documents[rem]["dirty"] = False
+            self.assertTrue(app.close_file(rem))
+        self.assertIsNone(app._as_highlighted_idx)
+
+    def test_07_s15_multiselect_lock_slot_parity_and_o1_perf(self) -> None:
+        """S15 multi-select preserved, lock slot x-position unchanged, and 0 _render_continuous_view calls on nav."""
+        app = self.app
+        app.var_select_box_mode.set(True)
+        app._on_toggle_select_box_mode()
+        app.update()
+
+        card0 = app._as_visible_cards[0]
+        lock_x_on = card0.lbl_lock.winfo_rootx()
+
+        # Select boxes 0 and 2, then navigate with Pin ON & OFF
+        app._on_as_card_sel_click(app._as_visible_cards[0])
+        app._on_as_card_sel_click(app._as_visible_cards[2])
+        self.assertEqual(app._selected_boxes, {0, 2})
+
+        with patch.object(app, "_render_continuous_view", wraps=app._render_continuous_view) as spy_render:
+            app.on_next_box()
+            self._assert_single_active(1)
+            app._is_speaker_pinned = True
+            app._pinned_speaker_name = "Pecorine"
+            app.on_next_box()
+            self._assert_single_active(3)
+            app._on_as_card_click(app._as_visible_cards[0])
+            self._assert_single_active(0)
+            self.assertEqual(spy_render.call_count, 0, "Navigation must NOT call _render_continuous_view()")
+
+        self.assertEqual(app._selected_boxes, {0, 2})
+        app.var_select_box_mode.set(False)
+        app._on_toggle_select_box_mode()
+        app.update()
+        lock_x_off = app._as_visible_cards[0].lbl_lock.winfo_rootx()
+        self.assertEqual(lock_x_on, lock_x_off, "S15 reserved lock slot x-position must not shift")
+
+
+if __name__ == "__main__":
+    unittest.main()
```

---

## 5. Windows Manual QA Checklist (`M-1..M-6` — `MANUAL-PENDING`) & Execution Gates

### Windows Manual QA Checklist (`M-1..M-6` — Maps All 8 `T-03` Repros in `OPEN_ISSUES.md` §A)
- **M-1 (Dialogue -> All Script switch):** Open a multi-box `.unity3d`/`.v2.txt` script, toggle All Script ON; confirm strictly 1 active card is highlighted.
- **M-2 (Repro 1 & 5 — Pin ON + Prev/Next):** Enable Speaker Pin, press Next/Prev Box 5+ times; confirm strictly 1 card moves its purple highlight and `[ ]` checkboxes remain unchecked.
- **M-3 (Repro 8 — Pin OFF & Select Box OFF):** Disable Pin and Select Box, navigate across boxes `#006..#010` via shortcuts; confirm strictly 1 card is highlighted at every step.
- **M-4 (Repro 6 & 7 — Card Click + Nav/Lock Interleave):** Click card `#003` -> click `#006` -> press Next -> click lock icon on `#002`; confirm zero orphaned purple cards.
- **M-5 (Box 0 Entry/Exit & Scroll Recycle):** Step backward into Box 0 (0 dialogue cards highlighted) and back to Box 1, then scroll a 30+ box script off-screen and back; confirm zero stale highlights.
- **M-6 (All Script -> Dialogue -> All Script & Multi-Select):** Select 2 boxes (`[x]`), navigate with Pin ON, toggle Dialogue and back to All Script; confirm selections preserved and strictly 1 active card.

### Sandbox Pre-Validation Results (`%TEMP%\misora_w2_01_sandbox`, cleaned up)
- `git -C D:\Misora-Editor apply --check`: **EXIT 0**
- BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning`: **PASSED**
- Sandbox `countTestCases()`: **`623`** (`616 + 7`)
- New suite (`tests.test_stab_w2_01_t03_all_script_highlight`, 1 shared root): **Ran 7 tests in 14.402s — OK**
- Existing 6 All Script suites (`test_p3_s15`, `test_v15_s03`, `test_v15_s04`, `test_v15_s10`, `test_v15_s11b`, `test_v15_s11c`): **Ran 44 tests in 98.310s — OK**
- Sandbox N-4 (`tools/generate_symbol_index.py` + `--check`): **CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md**

### Post-Proceed Execution Gates (On `D:\Misora-Editor`)
1. Apply Commit 1 (`7` files) preserving native EOLs (`bare_CR == 0`, `AGENTS.md <= 6,144`, `PROJECT_STATE.md <= 15,360`).
2. Run BOM-safe `utf-8-sig` `compile()` (`-W error::SyntaxWarning`) on `__init__.py`, `misora.py`, and `tests/test_stab_w2_01_t03_all_script_highlight.py`.
3. Run 7-suite targeted regression gate (`test_stab_w2_01_t03_all_script_highlight`, `test_p3_s15_selection_drawer_open`, `test_v15_s03_all_script_preview_paste`, `test_v15_s04_layout_drawer_controls`, `test_v15_s10_all_script_quick_edit`, `test_v15_s11b_scanner_save_preview`, `test_v15_s11c_quick_edit_unified`).
4. Run `1x` verbose monolithic `py -3.12 -B -m unittest discover -s tests -v > "$env:TEMP\w2_01_discover.log" 2>&1`, parse verbatim `FAIL`/`ERROR` list confirming ZERO non-fixture failures (and standalone `test_v15_s11e` if Windows GDI ceiling hits), then delete log.
5. Resolve all `<PENDING_*>` placeholders, commit Commit 1 (`1.4.15.15`), then run Step 2 N-4 (`tools/generate_symbol_index.py` + `--check`) and commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 6. Hash-Verified File-Scoped Rollback

Pinned strictly to baseline SHA `607d1e41265441755b441e2171a80b5e9ac936ea` (NO `HEAD`, NO `git reset --hard`, NO `git clean`):

```powershell
$ErrorActionPreference = 'Stop'
cd D:\Misora-Editor
$BASE_SHA = "607d1e41265441755b441e2171a80b5e9ac936ea"
$CREATED_BY_STAB_W2_01 = "tests\test_stab_w2_01_t03_all_script_highlight.py"
$EXPECTED_NEW_TEST_SHA256 = "<RECORD_SHA256_AFTER_CREATION>"

$MODIFIED_FILES = @(
    "__init__.py",
    "misora.py",
    "AGENTS.md",
    "PROJECT_STATE.md",
    "docs/project/OPEN_ISSUES.md",
    "CHANGELOG.md",
    "docs/architecture/MISORA_SYMBOL_INDEX.md"
)

if (Test-Path $CREATED_BY_STAB_W2_01 -PathType Leaf) {
    $actualSha = (Get-FileHash -Algorithm SHA256 -Path $CREATED_BY_STAB_W2_01).Hash.ToLowerInvariant()
    if ($actualSha -ne $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        throw "Refusing to remove $CREATED_BY_STAB_W2_01: SHA-256 mismatch ($actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
    Remove-Item -LiteralPath $CREATED_BY_STAB_W2_01 -Force
}

git checkout $BASE_SHA -- @MODIFIED_FILES
git status --short --untracked-files=all
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
