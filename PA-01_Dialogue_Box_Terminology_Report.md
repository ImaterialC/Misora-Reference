# PA-01 Addendum — Official "Dialogue Box" Terminology Lock Report

**Branch:** `feat/pa-01-menu-ribbon-layout`  
**Checked-out Head:** `e538c67597df64ee50ed879d6e6b2c0565f8fca9` (all changes remain uncommitted in the local Windows 11 working tree per `misora-safety.md` Rule 2; no `git commit` or `git push`)  
**Internal Version (`__init__.__version__`):** `1.4.15.38` (unchanged)  
**Environment:** Windows 11 · Python `3.12` (`py -3.12 -B -W error::SyntaxWarning`)  
**Date:** 2026-12-06

---

## 1. Summary of Official Terminology Updates

All box-related tooltips and toast/status notifications in scope now explicitly use **"Dialogue Box"** / **"dialogue box"** / **"Dialogue Box(es)"** while keeping compact button labels short (`Select`, `Cut Box`, `Copy Box`, `Insert Box`, `Replace Box`, `Revert Box`, unlabeled selection checkboxes) and preserving DEC-04 (`"Some selected"`).

### 1.1 Tooltips (`ui/mixins/panels.py`, `ui/pa01_layout.py`, `ui/mixins/all_script_view.py`, `ui/mixins/chrome.py`)

- **Translation Lock (`btn_lock_box` in [`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L353)):**
  - `"Translation Lock (Ctrl+L) — Protect active dialogue box from batch/paste/replace"`
- **Navigation (`btn_prev`, `btn_next` in [`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L456-L457)):**
  - `"Previous Dialogue Box (Alt+Left / Alt+Up)"`
  - `"Next Dialogue Box (Alt+Right / Alt+Down)"`
- **3-Mode Select Toggle (`sync_pa01_box_select_toggle` in [`ui/pa01_layout.py`](file:///d:/Misora-Editor/ui/pa01_layout.py#L523-L529) & initial tooltip in [`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L955)):**
  - None: `"Select All Dialogue Boxes — 0 selected"`
  - Partial (DEC-04): `"Some selected — {k}/{n} dialogue boxes selected (click to select all dialogue boxes)"`
  - All: `"Deselect All Dialogue Boxes — All {n}/{n} dialogue boxes selected"`
- **Row-3 Box Cluster Buttons ([`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L975-L1046)):**
  - `btn_box_cut`: `"Cut Selected Dialogue Box(es) (Ctrl+Alt+X)"`
  - `btn_box_copy`: `"Copy Selected Dialogue Box(es) (Ctrl+Alt+C)"`
  - `btn_box_insert`: `"Insert Dialogue Box(es) from Clipboard"`
  - `btn_box_replace`: `"Replace Dialogue Box(es) from Clipboard"`
  - `btn_box_paste` (unmapped compatibility stub): `"Paste Dialogue Box(es) (Ctrl+Alt+V)"`
  - `btn_pin_speaker` ([`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L549)): `"Pin Speaker — Next/Prev jumps to same speaker; New Dialogue Box prefills pinned speaker"`
- **Always-Active Ruler-Corner & Fallback Checkboxes ([`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L1229-L1254) & [`_update_dialogue_select_box_ui`](file:///d:/Misora-Editor/ui/mixins/all_script_view.py#L346-L366)):**
  - Empty: `"Select Dialogue Box — Open a story file to select the active dialogue box"`
  - Dialogue Box: `"Select Dialogue Box — Dialogue Box #{n} is {selected|not selected} ({k} selected)"`
  - Meta (Box 0): `"Select Dialogue Box — Meta (Dialogue Box #0) is {selected|not selected} ({k} selected)"`
- **Metric Pill (`lbl_char_overflow` in [`ui/mixins/panels.py`](file:///d:/Misora-Editor/ui/mixins/panels.py#L465-L470)):**
  - `"Advisory dialogue box ruler marker: 54d · 3L (54 digit-widths). It does not change native width, wrapping, segmentation, or serialization rules.\nDialogue box line widths are shown using the active editor font against a fixed reference boundary; NGUI tags are excluded. Existing native validation remains authoritative; this compact metric is display guidance only."`
- **Footer Revert (`btn_revert` in [`ui/mixins/chrome.py`](file:///d:/Misora-Editor/ui/mixins/chrome.py#L736)):**
  - `"Revert Dialogue Box — Discard unsaved edits on the active dialogue box"`

### 1.2 Notifications & Toasts ([`ui/mixins/all_script_view.py`](file:///d:/Misora-Editor/ui/mixins/all_script_view.py) & [`misora.py`](file:///d:/Misora-Editor/misora.py))

- **Active-Box & All Script Card Toggle Toasts (`_on_dialogue_box_sel_toggle`, `_on_as_card_sel_click`, `_on_as_box0_sel_click` in `ui/mixins/all_script_view.py`):**
  - `"Dialogue Box #{n} selected ({k} selected)"` / `"Dialogue Box #{n} deselected ({k} selected)"`
  - `"Meta (Dialogue Box #0) selected ({k} selected)"` / `"Meta (Dialogue Box #0) deselected ({k} selected)"`
- **Bulk Selection Toasts (`_on_toggle_select_box_mode`, `_on_select_all_boxes`, `_on_deselect_all_boxes` in `ui/mixins/all_script_view.py`):**
  - `"Selected all {n} dialogue boxes (including Meta)"` (or `"Selected all {n} dialogue boxes"` when no Meta exists)
  - `"Deselected all dialogue boxes (0 selected)"`
  - `"Dialogue Box selection mode enabled"` / `"Dialogue Box selection mode disabled"`
- **Box Action Toasts & Status Messages (`misora.py`):**
  - Lock / Unlock (`on_toggle_lock_current_box`, `apply_ngui_wrapper`, `on_insert_ruby`, `on_insert_font_size`, `_commit_speaker_edit`):
    - `"Meta (Dialogue Box #0) cannot be locked."`
    - `"🔓 Dialogue Box #{n} unlocked"` / `"🔒 Dialogue Box #{n} locked from batch/paste edits"`
    - `"Dialogue Box #{n} is locked."` / `"Dialogue Box #{n} is locked; speaker rename blocked."`
    - `"Renamed Dialogue Box #{n} speaker to ..."`
  - New / Copy / Cut / Paste / Select Whole Story (`on_box_new`, `on_box_copy`, `on_box_cut`, `on_box_paste`, `_on_card_paste_caret`, `_copy_single_card_dialogue`, `on_copy_script`, `on_select_whole_story`):
    - `"➕ Created new Dialogue Box #{n}"`
    - `"📋 Copied dialogue from Dialogue Box #{n}"`
    - `"📋 Copied {n} dialogue boxes (CSIF format)"`
    - `"📋📦 Copied Meta (Dialogue Box #0) metadata (CSIF)"` / `"📋📦 Copied {n} dialogue box(es) (CSIF)"` (and matching clipboard failure/status strings)
    - `"🔒 Skipped {n} locked dialogue box(es)."` / `"✂📦 Cut {n} dialogue box(es)"`
    - `"Dialogue Box clipboard is empty"` / `"📥📦 Inserted {n} dialogue box(es)"`
    - `"No dialogue boxes selected to replace."` / `"Meta (Dialogue Box #0) cannot be replaced."`
    - `"Selected {k} dialogue boxes, but clipboard contains {m} dialogue boxes."`
    - `"Dialogue Box(es) ... are locked. No dialogue boxes replaced."` / `"🔄📦 Replaced {n} dialogue box(es)"`
    - `"🔒 All target dialogue boxes are locked against edits."` / `"Pasted across {n} dialogue box(es)"` / `"🔒 Target dialogue box(es) were locked; no edits applied."`
    - `"Selected all {n} dialogue boxes"` / `"Selected all text in current dialogue box"`
  - Unchanged where legacy regression suites pin exact non-box-action strings (e.g., `on_translate_current_box` `"🔒 Box 2 is locked against translation edits."`, `on_replace_next` `"Box 0 metadata"`, `_jump_to_speaker` `"Jumped to Box #..."`, XUAT `"XUAT skipped 1 box(es) without JP key"`).

---

## 2. Modified Files (Uncommitted on `feat/pa-01-menu-ribbon-layout`)

- **UI & Host Modules:**
  - `misora.py`
  - `ui/pa01_layout.py`
  - `ui/mixins/panels.py`
  - `ui/mixins/all_script_view.py`
  - `ui/mixins/chrome.py`
- **Updated Test Suites:**
  - `tests/test_pa01_layout_contract.py`
  - `tests/test_pa01_layout_helpers.py`
  - `tests/test_p3_s15_selection_drawer_open.py`
  - `tests/test_v15_s04_layout_drawer_controls.py`
  - `tests/test_v15_s09_core_fixes_54d.py`
  - `tests/test_v15_s11d_import_ux_productivity.py`

*(Note: `tools/generate_symbol_index.py --check` was not expected to pass while indexed Python files have uncommitted edits; regenerate the N-4 symbol index once the Project Lead commits on `feat/pa-01-menu-ribbon-layout`.)*

---

## 3. Verification Results (Post-Final-Edit, Windows 11 / Python 3.12)

| Check | Command / Scope | Result | Notes |
|---|---|---|---|
| BOM-safe in-memory compile | `py -3.12 -B -W error::SyntaxWarning` (`utf-8-sig` across `git ls-files`) | **PASS (`148` tracked `.py` files)** | 0 warnings, 0 errors |
| 29 CI headless suites (`ci-headless.yml`) | `py -3.12 -B -W error::SyntaxWarning -m unittest ...` | **203 / 203 PASS** (`6.219s`, `0 SKIP / 0 FAIL / 0 ERROR`) | Includes `test_pa01_layout_helpers`, `test_pa01_layout_contract`, all 13 `test_mod_*`, `test_bugfix_w1..w3b`, `test_stab_w1_*`, `test_script_codec`, `test_s9a_search_unicode` |
| 18 live Windows 11 Tk suites | `py -3.12 -B -W error::SyntaxWarning -m unittest ...` | **164 run: 159 PASS, 5 SKIP, 0 FAIL, 0 ERROR** (`243.421s`) | `test_misora_ui_integration`, `test_p3_s13_ribbon_shortcuts`, `test_p3_s14_toolbar_search_ui`, `test_p3_s15_selection_drawer_open`, `test_phase5_mtl_security_preview`, `test_stab_w2_01_t03_all_script_highlight`, `test_stab_w2_03_t08b1_narrow_reachability`, `test_stab_w2_04_t15_cross_file_clipboard_meta`, `test_t01_empty_state_overlay`, `test_t02_next_tooltip`, `test_t04_overflow_line4_numerator`, `test_t08a_tooltip_clamping`, `test_v15_s03_all_script_preview_paste`, `test_v15_s04_layout_drawer_controls`, `test_v15_s05_speaker_console_about`, `test_v15_s09_core_fixes_54d`, `test_v15_s11d_import_ux_productivity`, `test_v15_s11e_polish_splash_menu_tooltips`. The 5 skips are pre-existing missing proprietary `storydata_1001005.unity3d` fixture skips in `test_misora_ui_integration`. |
| `.pyc` hygiene | `(Get-ChildItem -Recurse -Filter *.pyc).Count` | **0 new `.pyc`** (`152` pre-existing before and after all runs) | All runs used `py -3.12 -B` |
| Version source parity | `__init__.__version__` | **`1.4.15.38`** | Unchanged |
