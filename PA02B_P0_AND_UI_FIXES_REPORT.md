# PA-02b P0 Data-Corruption Fixes & 4 UI/UX Corrections — Verification Report

**Date:** 2026-12-08  
**Branch:** `feat/pa-02b-dual-view-options-modal`  
**HEAD Baseline:** `05a4f3ed4033b7d2686d8bc4a38538c6a159e604` (no commits or pushes performed)  
**Internal Version:** `1.4.15.38` (unchanged)  
**Environment:** Windows 11 · Python 3.12 (`py -3.12 -B -W error::SyntaxWarning`)

---

## 1. Phase 0 — Root-Cause Trace (P0 Box-1 Wipe & Cross-File Text Bleed)

### Exact Root Cause
`open_file(file_path, reload_from_disk=False, refresh_ui=True)` in `misora.py` mutated `self.current_file_path`, `self.current_doc`, and `self.current_box_idx = 0` even when `refresh_ui=False`, while skipping `self._update_views()`. Consequently, `txt_dialogue`, `entry_speaker`/`speaker_var`, `txt_box0_summary`, and `txt_quick_edit` retained stale contents (either `""` on launch or the previous file's text/actor).

Every multi-open or staging caller that called `open_file(..., refresh_ui=False)` followed by another `open_file(...)` immediately triggered `self._flush_active_widget()` (`misora.py:4356`) before switching:
1. **`on_open_file()`** (`misora.py:9200` → `9209`): Called `open_file(p, refresh_ui=False)` for every selected file (including single-file opens), then `open_file(last_success, refresh_ui=True)` — flushing empty `""` (fresh launch) or File A's text (file switch) straight into the newly loaded file's `doc.boxes[0]`.
2. **`_deferred_restore()`** (`misora.py:810` → `827`/`834`): Restored each saved file with `refresh_ui=False`, so every subsequent file and the final activation flushed `""` into the previous restored file's Box 1, wiping Box 1 and marking every restored file dirty `*`.
3. **`_open_project_file()`** (`misora.py:11373` → `11423`): Shared the same `refresh_ui=False` staging hazard.
4. **Secondary Quick Edit & Speaker vectors:** `_on_quick_edit_changed()` auto-created a new session for `self.current_doc` if `_qe_session["doc"]` differed, and `_commit_speaker_edit()` read `speaker_var` and `txt_dialogue` without verifying ownership.

Because `raw_text_snapshot` was captured during initial file load *before* the second `open_file()` flushed stale widget text, Source / Raw Text kept the original Box 1 JP text while Target (`doc.boxes[0]`) was corrupted and marked dirty `*`.

### Captured Live Stack Traces (Before Patch)
- **Defect (A1) — Fresh launch → `on_open_file([fileA])`:**
  ```text
  Call 0: box_idx=0, old='FileA_Original_JP_Box1' -> new=''
    File "D:\Misora-Editor\misora.py", line 9209, in on_open_file
      self.open_file(last_success, refresh_ui=True)
    File "D:\Misora-Editor\misora.py", line 4356, in open_file
      if not self._flush_active_widget():
    File "D:\Misora-Editor\misora.py", line 4170, in _flush_active_widget
      self._commit_widget_edit(widget)
    File "D:\Misora-Editor\misora.py", line 7467, in _commit_widget_edit
      if self._on_dialogue_edited():
    File "D:\Misora-Editor\misora.py", line 7524, in _on_dialogue_edited
      self.current_doc.inject_box(idx, None, new_tx)
  ```
- **Defect (A2) — Startup `_deferred_restore([fileA, fileB])`:** Identical trace from `misora.py:810` and `misora.py:827`, wiping Box 1 on BOTH `fileA` and `fileB` (`dirty: True`).
- **Defect (B) — File A (`9500017`) displayed → `on_open_file([fileB])` (`1001012`):** Identical trace from `misora.py:9209`, injecting `'FileA_Original_JP_Box1'` into File B's Box 1 (`is_dirty: True`) while File B's snapshot retained `'FileB_Original_JP_Box1'`.

---

## 2. Summary of Applied Fixes

| # | Item | Modified Files | Summary |
|---|---|---|---|
| **1** | **P0 Box-1 Wipe & Cross-File Text/Actor Bleed** | `misora.py`, `tests/test_pa02b_live_tk.py` | Added structural `_widget_owners` tracking (`dialogue`, `box0`, `quick_edit`, `speaker`) keyed by `(doc_id, box_uid_or_marker, file_path)`. Cleared ownership on `open_file()` document swap, `_reset_editor_to_empty_state()`, `_close_all_documents_without_prompt()`, and view/mode switches; enforced ownership in `_flush_active_widget()`, `_commit_widget_edit()`, `_on_dialogue_edited()`, `_on_box0_metadata_edited()`, `_on_quick_edit_changed()`, and `_commit_speaker_edit()`. Updated `on_open_file()` to render the final selected file directly (`refresh_ui=is_last`). Synced off-tab Quick Edit mirror text and `_qe_session["old_snapshot"]`. |
| **2** | **Disable & Turn OFF `Preview` on Box 0 (`Meta`)** | `ui/mixins/panels.py`, `ui/pa01_layout.py`, `misora.py` | Extended `_sync_preview_toggle_availability()` and `sync_pa01_preview_button()` to disable `cb_compiled` (and View menu Preview) and force `var_preview_compiled.set(False)` whenever `is_box0_active` is `True` (matching `All Script`, per `DEF-04`). Added Box 0 guard in `_on_toggle_preview_compiled()` and synced on Box 0 transitions in `_update_views()` and `open_file()`. Preserved `PanelsMixin` 13-callable invariant (`test_mod_07`). |
| **3** | **Clean Box 0 Title/Subtitle in `All Script` (Option A)** | `ui/mixins/all_script_view.py`, `ui/dual_view.py` | Added module-level `_format_box0_meta_header(title, subtitle)` formatting values cleanly as `"{title}  ·  {subtitle}"` (or single value / `""` with no dangling separator and zero `"Title: "` / `"Subtitle: "` prefixes). Updated `_bind_as_box0_card()`, `_recompute_as_box0_height()`, and `DualViewController.populate_box0_card_source()`. Preserved `AllScriptViewMixin` 55-callable and 0-`tk.*Var` card invariants (`test_mod_10`). |
| **4** | **Replace `MeCab` Dropdown with Toggle Button** | `ui/mixins/bottom_dock.py`, `ui/dual_view.py`, `tests/test_pa02b_headless_contract.py`, `tests/test_pa02b_live_tk.py` | Replaced `ttk.Combobox(values=("Original", "MeCab"))` with compact `tk.Button` `btn_raw_text_mecab` (`text="MeCab"`, zero `"Original"` text shown; flat panel style OFF, accent `misora_pink` sunken style ON; 350 ms `ToolTip`). Preserved `var_raw_text_transform` (`"Original"` / `"MeCab"`) and compatibility aliases `cmb_raw_text_transform` and `dual.transform`. |
| **5** | **Fix Bottom Dock Control Visibility Rules** | `ui/mixins/bottom_dock.py`, `tests/test_pa02b_live_tk.py` | Updated `_sync_bottom_dock_right_controls()` so `[MeCab]` + `[↺]` show ONLY on `Raw Text` (Dual OFF) and `Raw Commands` / `Quick Edit` (Dual ON) — NEVER on `Log` (`debug_console`), even when Dual View is ON. On `Log`, ONLY `[↗ Pop-out]` + `[v/^]` are shown. Kept `[↺]` at the far-most corner with separator spacing and dirty-box `askyesno` confirmation. |

> **N-4 Symbol Index Note:** `docs/architecture/MISORA_SYMBOL_INDEX.md` was intentionally left untouched per Project Lead instructions for manual regeneration & `--check` immediately after Commit 1.

---

## 3. Verification Results

All commands executed on Windows 11 with `py -3.12 -B -W error::SyntaxWarning`.

### Failing-First P0 Probe
- **Before patch:** `tests.test_pa02b_live_tk.TestPA02bLiveTk.test_06_p0_fresh_open_startup_restore_and_cross_file_bleed_guard` **FAILED** with `AssertionError: '' != 'FileA_Original_JP_Box1'` (exact Phase 0 reproduction).
- **After patch:** **PASS** (`1/1 OK`).

### Compile, Version & Bytecode Hygiene
- `__version__ == "1.4.15.38"` (**PASS**)
- BOM-safe in-memory `compile()` (`utf-8-sig`): **158/158 Python files PASS** (`0` SyntaxWarnings)
- Bytecode count: `158` `.pyc` files (unchanged, `0` new `.pyc` generated by `-B` runs)

### Headless CI Gate (All 31 Suites from `.github/workflows/ci-headless.yml`)
- **Result:** **`234/234 PASS`** (`0 SKIP / 0 FAIL / 0 ERROR` in `7.075s`)
- Includes `test_mod_06` (16 vars), `test_mod_07` (13 callables), `test_mod_10` (55 callables, 0 `tk.*Var` on cards), `test_pa01_layout_contract`, `test_pa02a_headless_contract`, and `test_pa02b_headless_contract`.

### Live-Tk Verification Gate (All 12 Suites)
| Suite | Result | Notes |
|---|---|---|
| `tests.test_pa02b_live_tk` | **6/6 PASS** | Includes P0 probes (A1, A2, B, C), MeCab toggle, Log tab Dual visibility, Box 0 Preview disable, clean Box 0 sub-header, `weakref.ref(app)() is None` |
| `tests.test_pa02a_live_tk` | **4/4 PASS** | Bottom Dock, Debug Console, Raw Text restore, teardown weakref |
| `tests.test_p3_s06_doc_state_save` | **5/5 PASS** | Per-document state, locks, inactive save |
| `tests.test_p3_s07_undo_locks_raw` | **6/6 PASS** | Undo/Redo, locks, raw commands |
| `tests.test_p3_s16_misora_workspace` | **4/4 PASS** | `.misora` multi-file project restore (`_open_project_file()`) |
| `tests.test_p3_s18_game_preview` | **3/3 PASS** | Dialogue Preview frame, bleed, restore |
| `tests.test_s1_open_file_safety` | **3 PASS / 4 SKIP** | Skips are missing proprietary `.unity3d` fixture (`BLOCKED` per safety rules) |
| `tests.test_s2_dirty_contract` | **8 PASS / 4 SKIP** | Skips are missing proprietary `.unity3d` fixture |
| `tests.test_v15_s04_layout_drawer_controls` | **8/8 PASS** | PA-01 4-row layout, drawer controls, checkbox contrast |
| `tests.test_v15_s10_all_script_quick_edit` | **7/7 PASS** | Virtualized All Script & Quick Edit |
| `tests.test_v15_s11c_quick_edit_unified` | **9/9 PASS** | Unified Quick Edit, lock parity, Ctrl+Z/Y |
| `tests.test_stab_w0_02_teardown_lifecycle` | **9/9 PASS** | Full teardown & `weakref.ref(app)() is None` |

---

## 4. Updated QA Screenshots & `metrics.json`

Captured in `D:\Reference\Misora-Reference\pa02b_qa_screenshots\`:
- `01_dialogue_dual_1280_light.png` — Dialogue + Dual View (Light 1280×800): `MeCab` toggle button (OFF) + `↺`, intact Box 1 (`is_dirty_after_open: false`), `Preview` enabled on Box 1.
- `02_all_script_dual_1280_light.png` — All Script + Dual View (Light 1280×800): clean value-only Box 0 sub-header (`第1章 美食殿堂の朝  ·  始まりの挨拶` / `Chapter 1: Misora Guildhouse  ·  Morning Greeting`, `box0_has_title_prefix: false`), `MeCab` toggle button ON (`relief: sunken`, `var: "MeCab"`).
- `05_dialogue_dual_1280_dark.png` — Dialogue + Dual View (Dark 1280×800) on **`Log`** tab: ONLY `[↗ Pop-out]` + `[v]` (`mecab_mgr_on_dual_log: ""`, `restore_mgr_on_dual_log: ""`).
- `08_dialogue_box0_dual_1280_light.png` — Dialogue + Dual View on **Box 0 (`Meta`)**: `Preview` forced OFF & disabled (`preview_var_on_box0: false`, `preview_state_on_box0: "disabled"`), `↺` disabled.
- `09_multi_file_open_box1_intact.png` — Multi-file `on_open_file()` switch (`storydata_9500017.v2.txt` → `storydata_1001012.v2.txt`): File B Box 1 Target matches Source JP verbatim (`file_b_box1_matches_source: true`, `file_b_is_dirty: false`, `file_b_actor: "コッコロ"`).
- `metrics.json` — Updated with all live-measured verification metrics.
