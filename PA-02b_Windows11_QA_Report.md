# PA-02b Windows 11 GUI/DPI QA & Live-Tk Polish Report

- **Target PR:** `#33` (`feat/pa-02b-dual-view-options-modal`)
- **Checked-out Base Commit (`HEAD`):** `05a4f3ed4033b7d2686d8bc4a38538c6a159e604` (local working tree holds uncommitted Part 1 live-Tk polish fixes + test updates + `tests/test_pa02b_live_tk.py`; NO `git commit` and NO `git push` per `misora-safety.md` Rule 2)
- **Internal Version (`__init__.__version__`):** `1.4.15.38` (unchanged)
- **Scope:** Strictly `PA-02b` (adaptive Dual View, 4-category `Options & Settings` modal, Right-Drawer `Customize` retirement; zero `PA-03`/`PA-05` placeholders)
- **Environment:** Windows 11 · Python `3.12` (`py -3.12 -B -W error::SyntaxWarning`) · Host display `96 DPI` (`100%`, `tk scaling = 1.3333`) + simulated `125%` DPI scaling (`tk scaling = 1.6683`)
- **Date:** `2026-12-07`
- **Screenshots Directory:** [pa02b_qa_screenshots/](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots) ([metrics.json](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/metrics.json))

---

## 1. Part 1 — Live-Tk Polish Items & Fixes Applied on Windows 11

1. **`ui/dialogs/options_modal.py` (Window Icon, Live Theme Refresh & Clean Cancel/Teardown):**
   - Applied `assets.icon.apply_window_icon(self.window)` via `resolve_legacy_callable` when opening `OptionsSettingsModal`.
   - Tagged modal `tk` frames, labels, spinboxes, and `preview_label` with `_modal_role` and added `_refresh_modal_theme()`, invoked from `show_category()`, `_apply_appearance()`, and `_restore_original_appearance()`. Previously, toggling `Live Preview (JP + EN)` and switching Light <-> Dark updated `ttk.Style` and `self.window` background while leaving `sidebar`, `content_wrap`, `_page`, `tk.Label`s, and `preview_label` on the old theme palette.
   - Deep-copied `app.prefs` into `_original_prefs` so `Cancel` / `WM_DELETE_WINDOW` / unchecking `Live Preview` restores both `MisoraApp` and modal widgets cleanly without leaking `StringVar` traces or `ToolTip` cycles (`weakref.ref(app)()` releases to `None`).
   - Added a `getattr(self, "window", None)` guard in `_refresh_modal_theme()` so headless `object.__new__(OptionsSettingsModal)` tests continue passing without a live `Toplevel`.

2. **`misora.py` (Dark `TEntry` Palette & `_apply_theme_preset` Compatibility):**
   - Added explicit `"TEntry"` `fieldbackground=t["bg_editor"]`, `foreground=fg_on_editor`, `insertcolor=t["misora_pink"]`, and `"disabled"`/`"readonly"` mappings in `_apply_styles()`. Previously `clam` inherited `foreground=fg_on_dark` (`#ffffff`) while keeping default white `fieldbackground`, rendering the 4 hex swatch `ttk.Entry` inputs blank white-on-white in Dark Theme (`05_dialogue_dual_1280_dark.png`).
   - Restored `MisoraApp._apply_theme_preset(self, preset_name: str)` in `misora.py` (kept retired from `ui/mixins/side_drawer.py` per `test_mod_08`) so existing programmatic theme-switch tests (`test_pa02a_live_tk`, `test_v15_s04_layout_drawer_controls::test_probe_6`) continue working without regression.

3. **`ui/dual_view.py` & `ui/mixins/all_script_view.py` (`All Script + Dual` Pool Sizing, Sash Parity & Narrow Source Header):**
   - Fixed `All Script + Dual` pooled card width clipping: previously `card.body_wrap` stayed locked at single-pane `_as_body_w` (`506px`), squeezing both `txt_source` and `txt_body` to `253px` each. Added `_apply_pool_card_dual_layout()` + `_as_current_card_w` tracking so `body_wrap` expands to full card width (`813px` at `1280px` -> `403px` source + `404px` target) when Dual is active in `All Script`, and cleanly reverts to `_as_body_w` (`506px`) when Dual is toggled OFF.
   - Added `_sync_header_compact()` on `source_frame <Configure>` and packed `restore_button` / `transform` before `source_title` so at `768px` @ 125% DPI (`dual_source_w = 315px`) the source header switches cleanly to `"Source (Read-Only)"` + `[Original]` + `[↺ Restore]` without pushing `[Original]` offscreen or clipping `"↺ Restore Dialogue Box"`.
   - Set `height=5` on `source_text` and updated `DualViewController.apply_theme()` to sync `self.split` (`dual_split` sash), `self.target_frame`, and active `All Script` pool cards on Light <-> Dark transitions.

4. **`ui/pa01_layout.py` & `ui/dual_view.py` (`620x560` Zero-Clipping Row 1 Alignment):**
   - Tightened Row 1 horizontal `padx` when `width < 760` (`PA01_COMPACT_TOOLBAR_WIDTH`) inside `sync_pa01_header_grid()`, `sync_pa01_view_segments()`, `sync_pa01_preview_button()`, and `DualViewController.on_width_changed()`, keeping every Row 1 label (`Dialogue`, `Preview`, `◫ Dual`, `Prev`, `Box X / N`, `Next`, `36/54d · 2/3L`) intact and `lbl_box_counter` at `width=11` with `actual_w == req_w` (zero clipping) at `620x560` while maintaining `Row 1 (32px) > Row 3 (26px) > Row 4 (22px)` across `1280px`, `960px`, `768px`, and `620px`.

5. **Test Suite Alignment with PA-02b `Options & Settings` Architecture & New Live-Tk Suite:**
   - Updated 3 pre-existing live-Tk test expectations that still referenced pre-PA-02b menu/Customize-drawer symbols retired by PR #33:
     - `tests/test_v15_s11e_polish_splash_menu_tooltips.py`: `"Toggle Customization Panel"` -> `"Appearance & Customize..."` in `view_menu`.
     - `tests/test_misora_ui_integration.py` (`test_18_custom_theme_apply`): updated from retired `var_preset` to `OptionsSettingsModal("appearance")` custom swatch + `apply_and_save()`.
     - `tests/test_v15_s04_layout_drawer_controls.py` (`test_probe_4`): updated from retired `translator_menu` / `mtl_engines_menu` to `options_menu` -> `"MTL & XUAT Settings"` / `OptionsSettingsModal("mtl")` `Enabled MTL Engines`.
   - Added `tests/test_pa02b_live_tk.py` (4 live-Tk tests covering `Dialogue + Dual`, `All Script + Dual` 1,000-card pool bound, `< 760px` auto-collapse + Row 1/3/4 hierarchy, and `Options & Settings` live Light <-> Dark preview, Cancel/Save, `Ctrl+,` / `Options -> *` / `_open_side_drawer("customize")` routing, and `weakref.ref(app)()` teardown).

---

## 2. Part 2 — Post-Final-Edit Test Gates (`py -3.12 -B -W error::SyntaxWarning`)

| Gate | Command / Scope | Result | Notes |
|---|---|---|---|
| **BOM-safe in-memory compile** | `utf-8-sig` `compile()` across 157 tracked `.py` files + `tests/test_pa02b_live_tk.py` | **PASS (`158` files)** | 0 warnings, 0 errors |
| **31 CI Headless Suites** (`.github/workflows/ci-headless.yml`) | `py -3.12 -B -W error::SyntaxWarning -m unittest ...` (incl. `test_pa02b_headless_contract`, `test_mod_07`, `test_mod_08`, `test_mod_10`, `test_pa01_layout_contract`, `test_pa02a_headless_contract`) | **234 / 234 PASS** (`6.813s`) | `0 SKIP / 0 FAIL / 0 ERROR` |
| **13 Live Windows 11 Tk Suites** | `test_s8b4_ui_polishing`, `test_v15_s02_fonts_ruler_metrics`, `test_v15_s04_layout_drawer_controls`, `test_v15_s11e_polish_splash_menu_tooltips`, `test_misora_ui_integration`, `test_pa02a_live_tk`, `test_pa02b_live_tk`, `test_stab_w0_02_teardown_lifecycle`, `test_stab_w0_03_timer_dialog_hygiene`, `test_stab_w2_03_t08b1_narrow_reachability`, `test_v15_s10_all_script_quick_edit`, `test_v15_s11c_quick_edit_unified`, `test_stab_w2_01_t03_all_script_highlight` | **119 run: 114 PASS, 5 SKIP (`storydata_1001005.unity3d` missing fixture), 0 FAIL, 0 ERROR** (`192.724s`) | `tests.test_pa02b_live_tk` (`4/4 PASS`); all 5 skips are pre-existing missing proprietary `storydata_1001005.unity3d` fixture skips |
| **Bytecode & Version Hygiene** | `.pyc` scan before & after `-B` test gates; `__init__.__version__` | **0 new `.pyc`** (`156` pre-existing ignored `__pycache__/*.pyc` unchanged); `__version__ = "1.4.15.38"` | `git commit` / `git push` not run |

---

## 3. Part 3 — Visual QA Screenshots & Measured Geometries (`pa02b_qa_screenshots/`)

Captured via Win32 `PrintWindow` (`PW_RENDERFULLCONTENT`) from live `MisoraApp` on Windows 11 ([metrics.json](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/metrics.json)):

| Screenshot | Geometry / Theme / Mode | Measured Geometries & Values | Visual Verification |
|---|---|---|---|
| [01_dialogue_dual_1280_light.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/01_dialogue_dual_1280_light.png) | `1280x800` · Light · `Dialogue + Dual` | `row1_h=32`, `row3_h=26`, `row4_h=22`; `dual_source_w=430`, `dual_target_w=443`; `source_bg="#f2f0f6"`, `target_bg="#faf8fe"`; `lbl_dual_target_mgr="pack"`, `raw_text_tab_mgr=""` | Row 1 `◫ Dual` active, `< Prev \| Box 1 / 3 \| Next >` centered (`nav_center_x=341`, `nav_w=219`), horizontal Source \| Target split with `54d` ruler + gutter checkbox, Bottom Dock `Raw Text` tab hidden. |
| [02_all_script_dual_1280_light.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/02_all_script_dual_1280_light.png) | `1280x800` · Light · `All Script + Dual` | `pool_len=8`, `visible_count=3`, `card0_w=841`, `card0_body_wrap_w=813`, `card0_src_w=403`, `card0_tgt_w=404`, `card0_src_bg="#f2f0f6"`, `card0_tgt_bg="#faf8fe"` | Virtualized cards display read-only tinted Source alongside Target at full card width with active card highlight and `Quick Edit` dock tab active. |
| [03_options_modal_appearance_light.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/03_options_modal_appearance_light.png) | `900x650` · Light · `Appearance & Customize` | `title="Options & Settings"`, `category_count=4`, `swatch_keys=["bg_panel", "bg_editor", "misora_pink", "fg_text"]`, `font="Global (Nunito Bold)"` | Misora window icon shown; 4 sidebar categories only; Theme Preset, 4 color swatches, Dialogue Font + `Fonts Folder...`, sizes, and `Live Preview (JP + EN)` sample legible. |
| [04_options_modal_paths_mtl_debug.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/04_options_modal_paths_mtl_debug.png) | `900x650` · Light · `Paths`, `MTL`, `Debug` | Distinct `Project`, `Game Folder`, `Translation Root`, `Backups` paths verified | `Paths & Folders` shows all 4 distinct path roles; `MTL & XUAT Settings` shows `Enabled MTL Engines`; `Debug & Console` shows log filters + `[↗ Pop-out Debug Console]`. |
| [05_dialogue_dual_1280_dark.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/05_dialogue_dual_1280_dark.png) | `1280x800` · Dark (`Misora Classic (Dark)`) · `Dialogue + Dual` + Modal | `app_bg_panel="#1e1e26"`, `dual_split_bg="#1e1e26"`, `dual_source_bg="#202028"`, `modal_window_bg=modal_sidebar_bg=modal_page_bg="#1e1e26"`, `modal_preview_bg="#181820"`, `modal_preview_fg="#ffffff"` | Full live Light -> Dark switch across main window, Dual split/sash, and modal sidebar/labels/`ttk.Entry` hex fields/`preview_label` with high contrast. |
| [06_snap_960_and_768_dual_125dpi.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/06_snap_960_and_768_dual_125dpi.png) | `960x720` & `768x720` @ simulated `125%` DPI (`tk scaling=1.6683`) · `Dual ON` | `960`: `row1_h=37 > row3_h=30 > row4_h=22`, `dual_w=54/54`, `src=410`, `tgt=421`; `768`: `row1_h=37 > row3_h=30 > row4_h=22`, `dual_w=54/54`, `src=315`, `tgt=324` | Row 1 unclipped (`actual == req`); at `768px`, Source header compacts to `"Source (Read-Only)"` + `[Original]` + `[↺ Restore]` so both transform dropdown and restore button remain 100% visible. |
| [07_min_620_dual_auto_collapsed.png](file:///D:/Reference/Misora-Reference/pa02b_qa_screenshots/07_min_620_dual_auto_collapsed.png) | `620x560` · Light · Auto-collapsed Dual | `actual_w=620`, `actual_h=560`, `row1_h=32 > row3_h=26 > row4_h=22`, `dual_active=false`, `dual_state="disabled"`, `dual_w=48/48`, `overflow_w=76/76`, `nav_w=197/197`, `lbl_dual_target_mgr=""`, `raw_text_tab_mgr="pack"` | `◫ Dual` disabled and collapsed, `lbl_dual_target` hidden, Bottom Dock `Raw Text` tab restored, zero Row 1 or footer clipping. |

---

## 4. Modified & Added Files (`D:\Misora-Editor`)

- `M` [misora.py](file:///D:/Misora-Editor/misora.py)
- `M` [ui/dialogs/options_modal.py](file:///D:/Misora-Editor/ui/dialogs/options_modal.py)
- `M` [ui/dual_view.py](file:///D:/Misora-Editor/ui/dual_view.py)
- `M` [ui/mixins/all_script_view.py](file:///D:/Misora-Editor/ui/mixins/all_script_view.py)
- `M` [ui/pa01_layout.py](file:///D:/Misora-Editor/ui/pa01_layout.py)
- `M` [tests/test_misora_ui_integration.py](file:///D:/Misora-Editor/tests/test_misora_ui_integration.py)
- `M` [tests/test_v15_s04_layout_drawer_controls.py](file:///D:/Misora-Editor/tests/test_v15_s04_layout_drawer_controls.py)
- `M` [tests/test_v15_s11e_polish_splash_menu_tooltips.py](file:///D:/Misora-Editor/tests/test_v15_s11e_polish_splash_menu_tooltips.py)
- `??` [tests/test_pa02b_live_tk.py](file:///D:/Misora-Editor/tests/test_pa02b_live_tk.py)

Working tree left uncommitted and unpushed for Project Lead visual sign-off (`__version__ = "1.4.15.38"` unchanged).
