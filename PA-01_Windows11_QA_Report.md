# PA-01 Windows 11 / Python 3.12 Tk Regression & Visual QA Report

**Target PR:** `#30` (`feat/pa-01-menu-ribbon-layout`)  
**Checked-out Head:** `7c40b71e564d5dd24ef44677198c3021c391f4e7` (local working tree holds uncommitted Windows 11 QA fixes; not committed or pushed per `misora-safety.md` Rule 2)  
**Internal Version (`__init__.__version__`):** `1.4.15.38` (unchanged)  
**Environment:** Windows 11 · Python `3.12` (`py -3.12 -B -W error::SyntaxWarning`) · Host display `1920x1080` at `96 DPI` (`100%`, `tk scaling = 1.3333333333333333`) + simulated `125%` DPI scaling (`tk scaling = 120.0 / 72.0 = 1.6667`)  
**Date:** 2026-12-06  
**Report Path:** `D:\Reference\Misora-Reference\PA-01_Windows11_QA_Report.md`  
**Screenshots Directory:** `D:\Reference\Misora-Reference\pa01_qa_screenshots\`

---

## 1. Executive Summary

- **Requested Pre-Spotted Fixes Applied:**
  1. Removed `self.var_select_box_mode.set(bool(self._selected_boxes))` from `_on_toggle_select_box_mode()` in `ui/mixins/all_script_view.py` so legacy callers/tests (`tests/test_v15_s11d_import_ux_productivity.py`) setting `var_select_box_mode.set(True)` before selecting boxes retain `All` / `None` visibility while direct card/Box 0/Dialogue clicks remain synchronized.
  2. Replaced hardcoded `#4b2e68` (`"ribbon"`) on `box_actions_cluster` in `ui/mixins/panels.py` with `get_pa01_box_cluster_palette()` in `ui/pa01_layout.py` and dedicated `"box_cluster"` / `"ribbon_box_btn"` theme roles in `misora.py` (`_apply_theme_and_fonts_live()`). Verified soft lavender tint in light mode (`#ede4fa` cluster / `#e4d7f7` buttons) and deep lavender in dark mode (`#2a213b` cluster / `#35294c` buttons), with WCAG 2.1 contrast `>= 4.5:1` across all 4 `THEME_PRESETS`.
- **Additional Live Windows 11 / Tk Regressions Found & Fixed During QA:**
  3. **Ruler-corner `Select Box` widget deletion (`misora.py` `_draw_single_pixel_ruler`):** `canvas.delete("all")` deleted `self._pa01_select_box_canvas_item` on every ruler redraw/theme apply, orphaning `cb_sel_box_gutter` (`winfo_manager() == ""`). Fixed to preserve `self._pa01_select_box_canvas_item` and call `canvas.tag_raise(keep_item)` on `ruler_clean`.
  4. **Unrealized `1px` Tk startup sentinel triggering compact/narrow mode (`ui/pa01_layout.py`):** During withdrawn/pre-map `__init__`, `app.winfo_width() == 1` satisfied `0 < measured < 1000`, flipping `_pa01_compact_mode = True` on 1280px launch and erasing button text (`btn_select_all_boxes.cget("text") == ""`). Fixed by guarding `measured <= 1` in `apply_pa01_adaptive_controls`, `apply_pa01_responsive_panels`, and `sync_pa01_header_grid`.
  5. **Left rail `btn_reopen_left` manager state (`ui/mixins/panels.py`):** `_set_left_panel_visible()` now explicitly packs/forgets `btn_reopen_left` inside `left_rail` so `btn_reopen_left.winfo_manager() == ""` when expanded, preserving `test_s8b4_ui_polishing`, `test_p3_s15`, and `test_v15_s04` invariants.
  6. **Box 0 `Select Box` fallback strip ordering (`misora.py` + `ui/pa01_layout.py`):** Calling `sync_select_box_placement(self)` before `panel_box0_metadata.pack(...)` caused `before=panel_box0_metadata` to raise `TclError` silently, leaving `Select Box` missing on Box 0. Fixed by invoking `sync_select_box_placement(self)` after `panel_box0_metadata.pack(...)` and checking `anchor.winfo_manager() == "pack"`.
  7. **Initial `Dialogue` pill purple fill overwritten on startup (`misora.py`):** `_apply_theme_and_fonts_live()` overwrote `cb_dialogue_mode`/`cb_cont` (`"check_ribbon"`) without calling `sync_pa01_view_segments(self)`. Added `sync_pa01_view_segments(self)` at the end of `_apply_theme_and_fonts_live()`.
  8. **Wide 1280px `Redo` right-edge clipping & `right_rail` `"MTL"` clipping (`ui/pa01_layout.py`, `ui/mixins/panels.py`):** Reduced wide classic button horizontal padding (`padx=2` instead of `4`) and tightened cluster separators (`padx=1`/`2`), eliminating `Redo` clipping when Left Dock + `All`/`None` are visible (`1267 <= 1312` px; wide NGUI ribbon `525px <= 550px`). Widened `left_rail` (`30 -> 32`) and `right_rail` (`30 -> 36`) so `"MTL"` renders unclipped.
  9. **Test alignment fixes for live Tk behavior:**
     - `tests/test_v15_s11e_polish_splash_menu_tooltips.py`: fixed `_menu_items` tuple unpacking (`enumerate(_menu_items(...))`) in `test_probe_6_pa01_six_item_menu_inventory_and_live_routing`.
     - `tests/test_p3_s15_selection_drawer_open.py`: coerced `Tcl_Obj` returned by `cget("variable")` with `str(...)` on Python 3.12 Tk.
     - `tests/test_v15_s04_layout_drawer_controls.py`: updated `"Enabled Engines"` assertion to `"Enabled MTL Engines"` matching `ui/mixins/chrome.py`.
     - `tests/test_stab_w2_03_t08b1_narrow_reachability.py`: validated `winfo_reqwidth() > image_width` always and temporarily enabled `var_show_ngui_ribbon` to assert mapped `winfo_width() > image_width` for `btn_color` at `946px` and `768px`.
     - `tests/test_misora_ui_integration.py`: accepted `"Undo"`/`"↶"` and `"Redo"`/`"↷"` and checked both wide and compact (`800px`) ribbon widths `<= 550px`.
     - `tests/test_pa01_layout_helpers.py`: updated `clean_editor = FakeWidget(manager="pack")` and added unit tests for `get_pa01_box_cluster_palette` and the `1px` unrealized sentinel guard.

---

## 2. Verification Results (Post-Final-Edit, Windows 11 / Python 3.12)

| Check | Command | Result | Notes |
|---|---|---|---|
| BOM-safe in-memory compile (`utf-8-sig`, `-W error::SyntaxWarning`) | `py -3.12 -B -W error::SyntaxWarning -c ...` | **PASS (`148` tracked `.py` files)** | 0 warnings, 0 errors |
| 29 CI headless suites (`ci-headless.yml` Step D) | `py -3.12 -B -W error::SyntaxWarning -m unittest ...` | **201 / 201 PASS** (`0 SKIP / 0 FAIL / 0 ERROR`, `11.597s`) | Includes `test_pa01_layout_helpers` and `test_pa01_layout_contract` |
| 14 targeted PA-01 & live Tk suites (Step 3 list) | `py -3.12 -B -m unittest tests.test_pa01_layout_helpers ... tests.test_v15_s11e_polish_splash_menu_tooltips` | **90 / 90 PASS** (`0 SKIP / 0 FAIL / 0 ERROR`, `156.973s`) | All 14 suites green |
| 15 live Tk & PA-01 suites (`14 targeted + test_misora_ui_integration`) | `py -3.12 -B -m unittest ... tests.test_misora_ui_integration` | **117 run: 112 PASS, 5 SKIP (`test_misora_ui_integration` pre-existing skips), 0 FAIL, 0 ERROR** (`210.299s`) | Zero failures/errors |
| `unittest discover -s tests` count | `py -3.12 -B -c "import unittest; ... countTestCases()"` | **`788` discovered** | Pre-final-fix full run (`task-186`) reached `test_v15_s11e` before hitting the ~17m command timeout; post-final-edit verification used the full 29 CI headless suites + 15 live Tk suites above |
| `.pyc` hygiene | `Path('D:/Misora-Editor').rglob('*.pyc')` | **0 new `.pyc`** (`152` pre-existing ignored `__pycache__` files, `0` tracked) | All checks ran with `py -3.12 -B` |
| Version source parity | `__init__.__version__` | **`1.4.15.38`** | Unchanged |

---

## 3. Visual & DPI Calibration Summary (`pa01_qa_screenshots/`)

Captured via Win32 `PrintWindow` from live `MisoraApp` on Windows 11 (`metrics.json` recorded alongside screenshots):

1. **`01_wide_1280_dialogue_default.png`** (`1280x820`, `show_column_ruler=False`, NGUI off):
   - 6-item menubar (`File`, `Edit`, `View`, `Tools`, `Options`, `Help`).
   - Row 1: Lock + purple-filled `Dialogue` | `All Script` + `Preview`, centered `< Prev | Box: 1 / 4 | Next >`, `26/54d · 2/3L` pill (`1280_header_overlap_left_center=false`, `1280_header_overlap_center_right=false`).
   - Row 2: `Actor: Pecorine` + dropdown + pin + `🔊 vo_adv_0000011_00... (2 segs)`.
   - Row 3: `Select All | Cut | Copy | Paste` | soft-lavender Box cluster (`#ede4fa` / `#e4d7f7`) | `Undo | Redo` — zero clipping.
   - Row 4: `Player |` (NGUI off by default).
   - Default `Select Box` fallback strip visible above line-numbered Dialogue editor (`1280_default_fallback_mapped=true`).
2. **`02_wide_1280_dialogue_ngui_on_selected.png`** (`1280x820`, NGUI on, Box #1 selected):
   - `All` and `None` packed in `box_actions_cluster` (`1280_all_btn_mapped=true`), `Undo | Redo` unclipped (`1280_redo_clipped=false`, `1267 <= 1312`).
   - Row 4 NGUI ribbon width `525px`.
3. **`03_wide_1280_ruler_gutter_select.png`** (`1280x820`, `show_column_ruler=True`, `show_line_numbers=True`):
   - Ruler-corner `cb_sel_box_gutter` visible (`ruler_gutter_mapped=true`), fallback strip hidden (`ruler_fallback_mapped=false`).
4. **`04_wide_1280_box0_fallback.png`** (`1280x820`, Box 0 active):
   - `Box: 0 / 4 (Story Metadata)`, `Metadata (unmeasured)`, and `Select Box` fallback strip rendered above `Story Metadata & Cutscene Info (Box 0)` (`box0_fallback_mapped=true`).
5. **`05_snap_960_dialogue.png`** (`960x720`) & **`06_snap_768_dialogue.png`** (`768x720`):
   - Compact Left & Right side icon rails (`960_left_rail_mapped=true`, `960_right_rail_mapped=true`), `"MTL"` unclipped on `right_rail`.
   - Compact Row-3 & Row-4 icon controls with zero pixel clipping (`768_btn_box_new_w=32`, `768_btn_color_w=30`).
   - Centered Row-1 navigation with zero overlap.
6. **`07_wide_1280_all_script_card_select_toast.png`** (`1280x820`, All Script view):
   - `Preview` disabled (`all_script_preview_state="disabled"`), direct card `[x]` clicks update selection (`selected_boxes=[0, 1]`) and status bar (`Box #2 selected (2 selected)`).
7. **`08_wide_1280_dark_theme_box_cluster.png`** (`1280x820`, `Misora Classic (Dark)`):
   - Soft dark-lavender Box cluster (`#2a213b` frame / `#35294c` buttons, white foreground), clean contrast across all 4 rows.
8. **`09_snap_960_125dpi_scaling.png`** (`960x720`, simulated `125%` DPI scaling `tk scaling = 1.6667`):
   - Zero header overlap (`960_125dpi_header_overlap_left_center=false`, `960_125dpi_header_overlap_center_right=false`), zero icon clipping (`960_125dpi_btn_box_new_w=32`).
   - *Environment caveat:* Host Windows 11 desktop monitor is `1920x1080 @ 96 DPI (100%)`, so native OS `125%` DPI scaling was approximated via `tk scaling = 120.0 / 72.0`.

---

## 4. Modified Files & Pending Git / N-4 Actions (Not Committed or Pushed)

Per `misora-safety.md` Rule 2 (`NEVER run git commit or git push; the Project Lead controls all Git commits manually`), all changes are left staged/unstaged in the local `feat/pa-01-menu-ribbon-layout` working tree:

- `misora.py`
- `ui/pa01_layout.py`
- `ui/mixins/all_script_view.py`
- `ui/mixins/panels.py`
- `tests/test_misora_ui_integration.py`
- `tests/test_p3_s15_selection_drawer_open.py`
- `tests/test_pa01_layout_helpers.py`
- `tests/test_stab_w2_03_t08b1_narrow_reachability.py`
- `tests/test_v15_s04_layout_drawer_controls.py`
- `tests/test_v15_s11e_polish_splash_menu_tooltips.py`

**Note on `tools/generate_symbol_index.py`:** Running `py -3.12 -B tools/generate_symbol_index.py` exited with `ERROR: Indexed Python source files have uncommitted, untracked, or ignored changes` because the generator embeds the committed source SHA into `docs/architecture/MISORA_SYMBOL_INDEX.md`. Once the Project Lead commits the code changes on `feat/pa-01-menu-ribbon-layout`, run:

```powershell
py -3.12 -B tools/generate_symbol_index.py
py -3.12 -B tools/generate_symbol_index.py --check
```

Then commit `docs/architecture/MISORA_SYMBOL_INDEX.md` and push `feat/pa-01-menu-ribbon-layout` to `origin`.
