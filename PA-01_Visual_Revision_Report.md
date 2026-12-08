# PA-01 Visual & UX Revision Pass — Windows 11 Verification Report

**Branch:** `feat/pa-01-menu-ribbon-layout`  
**Checked-out Head:** `7c40b71e564d5dd24ef44677198c3021c391f4e7` (all changes remain uncommitted in local working tree per `misora-safety.md` Rule 2; no `git commit` or `git push`)  
**Internal Version (`__init__.__version__`):** `1.4.15.38` (unchanged)  
**Environment:** Windows 11 · Python `3.12` (`py -3.12 -B -W error::SyntaxWarning`) · Display `1920x1080 @ 96 DPI (100%)` + simulated `125%` scaling (`tk scaling = 120.0 / 72.0`)  
**Date:** 2026-12-06  
**Screenshots Directory:** `D:\Reference\Misora-Reference\pa01_qa_screenshots\`

---

## 1. Part 1 — Deterministic Additive Vector-to-PNG Icon Pack

- Created [`tools/generate_pa01_icons.py`](file:///d:/Misora-Editor/tools/generate_pa01_icons.py), drawing flat vector line-art icons on a shared `256x256` coordinate grid (`PAD=32`, `STROKE=20`, `STROKE_THIN=16`, `RADIUS=24`) and downscaling via `Image.Resampling.LANCZOS` to `64x64` transparent RGBA PNGs under:
  - `assets/icons/pa01/light/` (26 PNGs)
  - `assets/icons/pa01/dark/` (26 PNGs)
- Legacy PNGs directly under `assets/icons/` were left completely untouched (DEC-04).
- Added [`get_pa01_icon()`](file:///d:/Misora-Editor/assets/icon.py#L207-L216) in `assets/icon.py` and [`load_pa01_icon()`](file:///d:/Misora-Editor/ui/pa01_layout.py#L39-L51) / [`refresh_pa01_theme_icons()`](file:///d:/Misora-Editor/ui/pa01_layout.py#L462-L553) in `ui/pa01_layout.py` to load `pa01/{light|dark}/<name>` at uniform `(16, 16)` with `dpi_aware=True` (16x16 @100% / 20x20 @125%), matched to each button's background luminance across Light and Dark themes.

---

## 2. Part 2 — Visual, Border & Layout Revision Summary

1. **Unified Seamless Borders & Equal Heights (Row 1, Row 3, Row 4):**
   - Outer cluster frames (`view_group`, `nav_capsule`, `text_actions_cluster`, `box_actions_cluster`, `history_actions_cluster`, `ribbon_frame`) use single 1px outer borders (`bd=1, relief="solid", highlightthickness=0`).
   - All inner buttons pack `side="left", fill="y", bd=0, relief="flat", highlightthickness=0` separated by 1px full-height vertical dividers (`tk.Label` backed by a 1x1 `tk.PhotoImage`).
   - Unified `("Segoe UI", 8, "bold")` across `B`, `I`, `U`, `S`, `Sub`, `Sup`, and `Size` (`Sub`/`Sup` height `20px` == `Size` height `20px`).
   - Re-tagged `btn_color`, `btn_grad`, and `btn_ruby` from `"ribbon_primary_btn"` to `"ribbon_btn"` so only `btn_ribbon_swatch` displays the active NGUI color.
2. **Row 1 Overhaul:**
   - Replaced emoji lock with vector `lock_open` / `lock_closed` icons while preserving `"🔓"` / `"🔒"` fallback `.cget("text")`.
   - Replaced the 2-button `[Dialogue | All Script]` pair with a single toggle switch button (`cb_cont`, aliased to `cb_dialogue_mode`) inside `view_group` (`mode_dialogue` + `"Dialogue"` ↔ `mode_all_script` + `"All Script"` with `#4b2e68` active highlight).
   - Replaced `Preview` checkbox (`cb_compiled`) with a frameless/flat toggle button (`indicatoron=False, bd=0, relief="flat"`) showing `preview_on` + `highlight_bg` when ON and `preview_off` when OFF (disabled in All Script per DEC-08).
   - Fused `Prev`, `lbl_box_counter`, and `Next` into unified single-bordered `nav_capsule` with 1px internal dividers and stationary fixed center width (`width=11` wide / `width=6` compact).
   - Box 0 displays **`Meta`** in the stationary center segment.
   - Snap Mode (`< 1000px`): collapses Row 1 controls to icon-only (`[lock] [mode] [eye] — [◀ | 1/4 | ▶]` or `[◀ | Meta | ▶] — [metric pill]`), with `right_rail` packed `before=v_paned` so both side rails stay visible at `768px`.
3. **Row 3 Box Cluster Overhaul & 3-Mode Select Toggle (`T-19`):**
   - Removed `New Box` (`btn_box_new`) and `Paste Box` (`btn_box_paste`) from Row 3 (retained unmapped compatibility attributes + `Ctrl+Alt+V` chooser `_show_box_paste_mode_dialog`).
   - Row 3 `box_actions_cluster` now holds 5 uniform buttons: `btn_box_select_toggle` | `Cut Box` | `Copy Box` | `Insert Box` (`on_box_paste(mode="insert")`) | `Replace Box` (`on_box_paste(mode="replace")`).
   - 3-Mode Select Toggle displays `box_sel_none` (`None selected`), `box_sel_partial` (passive display with `"Some selected"` preserved in tooltip per DEC-04), and `box_sel_all` (`All selected`, including Box 0 / `Meta`, `-1`). Clicking from `none` or `partial` calls `_on_select_all_boxes()` (selecting `{-1, 0..N-1}`); clicking from `all` calls `_on_deselect_all_boxes()` (`0 selected`). `test_bugfix_w1b` Box 0 Replace non-mutation protection remains untouched.
4. **Row 4 Full Collapse (`Player` Hides with NGUI):**
   - `_on_toggle_ngui_ribbon()` and startup visibility now pack/forget the entire `ribbon_actions_row` (`after=self.edit_toolbar_row`), collapsing Row 4 (including `Player`) completely when `View -> NGUI Formatting Row` is OFF.
5. **Unlabeled `Select Box` Checkbox + Clean `Meta` (Box 0) View + `57d x 5L` Metric:**
   - Removed visible `"Select Box"` text from `cb_sel_box_fallback` (`text=""`), keeping dynamic status in `ToolTip.set_text(...)`.
   - Removed the redundant `"Story Metadata & Cutscene Info (Box 0) — ..."` banner from `panel_box0_metadata`.
   - Added [`measure_box0_summary_metrics()`](file:///d:/Misora-Editor/ui/pa01_layout.py#L556-L600) measuring Box 0 `Synopsis / Summary` against **`57d x 5L`** (285 digits) and displaying **`X/57d · Y/5L`** in `lbl_char_overflow` (advisory display only per DEC-08; Auto Word Wrap immunity and zero editor overflow tags on Box 0 preserved).
6. **Residual Polish & Theme/Focus Fixes:**
   - Removed duplicate `accelerator="Ctrl+T"` from `View -> Toggle MTL Panel` in [`ui/mixins/chrome.py`](file:///d:/Misora-Editor/ui/mixins/chrome.py#L342) (kept solely on `Tools -> Translator Assistant...`).
   - Added [`set_tooltip_text()`](file:///d:/Misora-Editor/ui/pa01_layout.py#L19-L28) using `ToolTip.set_text(...)` with `.text` fallback for test doubles across `_update_dialogue_select_box_ui`, `update_voice_cue_badge`, and `sync_pa01_box_select_toggle`.
   - Synchronized `_on_select_all_boxes`, `_on_deselect_all_boxes`, and `T-19` 3-mode toggle counts/toasts.
   - Included `"actions_toolbar"` and `lbl_char_overflow` in dark-theme background updates in `_apply_theme_and_fonts_live` / `_update_char_overflow_indicator`.
   - Flushed pending focus events inside `_restore_speaker_entry_focus` in `ui/mixins/speaker_autocomplete.py` before clearing `_suppress_speaker_popup` so Windows autocomplete focus restoration stays deterministic.

---

## 3. Verification Results (Post-Final-Edit, Windows 11 / Python 3.12)

| Check | Command / Scope | Result | Notes |
|---|---|---|---|
| BOM-safe in-memory compile | `py -3.12 -B -W error::SyntaxWarning` (`utf-8-sig`) | **PASS (`148` Python files)** | Includes tracked `.py` files + `tools/generate_pa01_icons.py`; 0 warnings |
| 29 CI headless suites (`ci-headless.yml`) | `py -3.12 -B -W error::SyntaxWarning -m unittest ...` | **203 / 203 PASS** (`0 SKIP / 0 FAIL / 0 ERROR`, `14.547s`) | Includes `test_pa01_layout_helpers`, `test_pa01_layout_contract`, all 13 `test_mod_*`, `test_bugfix_w1..w3b`, `test_stab_w1_*` |
| 16 live Windows 11 Tk suites | `py -3.12 -B -m unittest ...` (15 PA-01/Tk suites + `test_phase5_mtl_security_preview`) | **145 run: 140 PASS, 5 SKIP, 0 FAIL, 0 ERROR** (`242.773s`) | 5 skips are pre-existing `storydata_1001005.unity3d` fixture skips in `test_misora_ui_integration` |
| `.pyc` hygiene | `Path('.').rglob('*.pyc')` | **0 new `.pyc`** (`152` pre-existing ignored `__pycache__` files) | All runs used `py -3.12 -B` |
| Version source parity | `__init__.__version__` | **`1.4.15.38`** | Unchanged |

---

## 4. Fresh QA Screenshots (`D:\Reference\Misora-Reference\pa01_qa_screenshots\`)

All 9 live Win32 `PrintWindow` captures and [`metrics.json`](file:///D:/Reference/Misora-Reference/pa01_qa_screenshots/metrics.json) were regenerated and visually inspected:

1. `01_wide_1280_dialogue_ngui_off.png` — Row 4 (`ribbon_actions_row` + `btn_player`) fully hidden (`01_row4_manager=""`), unlabeled `Select Box` checkbox (`""`), unified nav capsule (`Box 1 / 4`).
2. `02_wide_1280_dialogue_ngui_on_partial.png` — Row 3 & Row 4 flat uniform heights (`Sub` = `Size` = `20px`), neutral `Color`/`Grad`/`Ruby` (`ribbon_btn`), wide `ribbon_frame` (`517px <= 550px`), 3-mode `partial` (`[-]`) icon with `"Some selected (1/5)"` tooltip.
3. `03_wide_1280_ruler_on_all_selected.png` — Ruler ON with gutter checkbox checked and 3-mode `all` (`[✓]`) icon (`[-1, 0, 1, 2, 3]`).
4. `04_wide_1280_meta_box0.png` — Stationary `Meta` label in Row 1 nav capsule, no redundant Box 0 banner, `56/57d · 3/5L` right advisory pill.
5. `05_wide_1280_preview_on.png` — Open-eye `preview_on` icon with soft lavender highlight (`#e8dbfa`).
6. `06_snap_768_dialogue.png` — Snap `768x720`: icon-only Row 1 (`1/4`), both `left_rail` and `right_rail` visible, zero overlap (`06_768_overlap_lc=false`, `06_768_overlap_cr=false`) and zero clipping.
7. `07_wide_1280_all_script.png` — Switched single toggle showing `mode_all_script` stacked-bubbles icon + `"All Script"`, `Preview` disabled.
8. `08_wide_1280_dark_theme.png` — `Misora Classic (Dark)`: dark-mode vector icons, `#2a213b` Box cluster, dark `actions_bar` and metric pill.
9. `09_snap_960_125dpi_scaling.png` — Snap `960x720` @ simulated `125%` scaling (`tk scaling = 1.6667`), icon-only Row 1 (`1/4`), both side rails visible, zero overlap.

---

## 5. Modified & Added Files (Uncommitted on `feat/pa-01-menu-ribbon-layout`)

- **Added:** `tools/generate_pa01_icons.py`, `assets/icons/pa01/light/*.png` (26 files), `assets/icons/pa01/dark/*.png` (26 files)
- **Modified:** `assets/icon.py`, `misora.py`, `ui/pa01_layout.py`, `ui/mixins/panels.py`, `ui/mixins/all_script_view.py`, `ui/mixins/chrome.py`, `ui/mixins/speaker_autocomplete.py`
- **Updated Tests:** `tests/test_pa01_layout_helpers.py`, `tests/test_pa01_layout_contract.py`, `tests/test_v15_s04_layout_drawer_controls.py`, `tests/test_p3_s13_ribbon_shortcuts.py`, `tests/test_p3_s14_toolbar_search_ui.py`, `tests/test_p3_s15_selection_drawer_open.py`, `tests/test_stab_w2_03_t08b1_narrow_reachability.py`, `tests/test_t04_overflow_line4_numerator.py`, `tests/test_v15_s09_core_fixes_54d.py`, `tests/test_v15_s11d_import_ux_productivity.py`, `tests/test_v15_s11e_polish_splash_menu_tooltips.py`, `tests/test_misora_ui_integration.py`

*(Reminder: after the Project Lead reviews the screenshots and commits code changes on `feat/pa-01-menu-ribbon-layout`, regenerate the N-4 symbol index via `py -3.12 -B tools/generate_symbol_index.py` and `--check`.)*

---

## 6. Visual Hierarchy & Proportion Polish (`Row 1 > Row 3 > Row 4`)

Applied in `ui/mixins/panels.py`, `ui/pa01_layout.py`, `misora.py`, and updated `tests/test_pa01_layout_contract.py` (line 107 `sticky="ns"` match) on top of the uncommitted `feat/pa-01-menu-ribbon-layout` working tree (`__version__ = 1.4.15.38`, `PYC_COUNT: 152` with 0 new `.pyc`):

### Summary of Sizing Changes
1. **Row 1 — Primary Bar (`~31–32px`):**
   - Upgraded Row 1 icons (`lock_open`/`lock_closed`, `mode_dialogue`/`mode_all_script`, `preview_on`/`preview_off`, `nav_prev`/`nav_next`) to `(18, 18)` (`dpi_aware=True`), applied `("Segoe UI", 9, "bold")` and `pady=5` (`_pa01_pady = 5`), and used `sticky="nsw"` / `"ns"` / `"nse"` on `header_left` / `header_center` / `header_right` so every Row 1 capsule/button (`btn_lock_box`, `view_group`, `cb_compiled`, `nav_capsule`, `lbl_char_overflow`) stretches uniformly.
   - Preserved `lbl_char_overflow` font/bg in `_apply_theme_and_fonts_live()` in `misora.py`.
2. **Row 3 — Edit Toolbar (`26px`):**
   - Raised `text_actions_cluster`, `box_actions_cluster`, and `history_actions_cluster` buttons from `pady=0` (`18px`) to `pady=4` (`_pa01_pady = 4`, keeping `(16, 16)` icons and `fill="y"`), giving `24px` button height inside `bd=1` (`26px` total).
   - Fixed `apply_pa01_adaptive_controls()` in `ui/pa01_layout.py` to honor `getattr(widget, "_pa01_pady", 0)` and compute `height = image_pixel_height + 2 * tier_pady` for compact image-only classic Tk `Button`/`Checkbutton` widgets (resetting `height=0` when returning to wide mode), preventing compact/snap widths from collapsing Row 3 back down to `18px`.
3. **Row 4 — Secondary NGUI Bar (`22px`):**
   - Kept `ribbon_actions_row` (`btn_player`, `btn_ribbon_swatch`, `ribbon_frame` from `Color` through `Size`) compact at `pady=2` (`_pa01_pady = 2`, `(16, 16)` icons, `fill="y"`, `btn_ribbon_swatch` `font=("Segoe UI", 8)` `pady=0`) — `20px` inner buttons inside `bd=1` (`22px` total), strictly shorter than Row 3 with `Sub == Size == Color == Swatch == 20px`.

### Exact Measured Pixel Heights (`metrics.json`)

| Viewport / Mode | Row 1 (`gd_header` / `nav_capsule` / `view_group` / `lbl_char_overflow`) | Row 3 (`edit_toolbar_row` / `text`, `box`, `history` clusters) | Row 4 (`ribbon_actions_row` / `btn_player` / `ribbon_frame`) | Row 4 Children (`swatch` / `Color` / `Sub` / `Size`) | Header Overlap / Clipping |
|---|---|---|---|---|---|
| **Wide `1280x820` (Light)** (`02`) | **`32px`** | **`26px`** (`box_select_btn_h = 24px`) | **`22px`** | `20px / 20px / 20px / 20px` | None (`overlap=false`, `redo_right=1184 <= bar_right=1312`) |
| **Wide `1280x820` (Dark)** (`08`) | **`32px`** | **`26px`** (`box_select_btn_h = 24px`) | **`22px`** | `20px / 20px / 20px / 20px` | None (`overlap=false`, `redo_right=1183 <= bar_right=1312`) |
| **Snap `768x720` (`compact=True`)** (`06`) | **`31px`** | **`26px`** (`box_select_btn_h = 24px`) | **`22px`** | `20px / 20px / 20px / 20px` | None (`overlap=false`, `redo_right=405 <= bar_right=762`) |
| **Snap `960x720` @ 100%** | **`31px`** | **`26px`** (`box_select_btn_h = 24px`) | **`22px`** | `20px / 20px / 20px / 20px` | None (`overlap=false`, `redo_right=405 <= bar_right=954`) |
| **Snap `960x720` @ 125% scaling** (`09`) | **`31px`** | **`26px`** (`box_select_btn_h = 24px`) | **`22px`** | `20px / 20px / 20px / 20px` | None (`overlap=false`, `redo_right=405 <= bar_right=954`) |

### Post-Final-Edit Verification (`py -3.12 -B -W error::SyntaxWarning`)

- **BOM-safe compile (`utf-8-sig`):** **PASS** (`164` `.py` files, 0 BOMs, 0 `SyntaxWarning`, `__version__ = 1.4.15.38`, `PYC = 152`).
- **Requested 6 PA-01/UI unittest suites** (`test_pa01_layout_helpers`, `test_pa01_layout_contract`, `test_p3_s14_toolbar_search_ui`, `test_stab_w2_03_t08b1_narrow_reachability`, `test_v15_s04_layout_drawer_controls`, `test_misora_ui_integration`): **64 run: 59 PASS, 5 SKIP (`storydata_1001005.unity3d` missing fixture in `test_misora_ui_integration`), 0 FAIL, 0 ERROR** (`71.667s`).
- **Mixin extract guard suites** (`test_mod_06`, `test_mod_07`, `test_mod_09`, `test_mod_10`): **20 run: 20 PASS, 0 SKIP, 0 FAIL, 0 ERROR** (`2.098s`).
- **`.pyc` count:** **`152`** before and after all runs (**0 new `.pyc`**).
- **Refreshed Screenshots (visually inspected):**
  - [`02_wide_1280_dialogue_ngui_on_partial.png`](file:///D:/Reference/Misora-Reference/pa01_qa_screenshots/02_wide_1280_dialogue_ngui_on_partial.png)
  - [`06_snap_768_dialogue.png`](file:///D:/Reference/Misora-Reference/pa01_qa_screenshots/06_snap_768_dialogue.png)
  - [`08_wide_1280_dark_theme.png`](file:///D:/Reference/Misora-Reference/pa01_qa_screenshots/08_wide_1280_dark_theme.png)
  - [`09_snap_960_125dpi_scaling.png`](file:///D:/Reference/Misora-Reference/pa01_qa_screenshots/09_snap_960_125dpi_scaling.png)

