# Right Rail Wide-Window Symmetry Fix Report

**Date:** 2026-12-10  
**Target Repo:** `D:\Misora-Editor` (uncommitted local working tree on `main`)  
**Scope:** Live UX fix for `right_rail` (`MTL` / `AI` / `文` / `⚙`) disappearing on wide/maximized windows (`>= 1000px`) whenever the Right Drawer is closed.

## Root Cause
1. `apply_pa01_responsive_panels` (`ui/pa01_layout.py`) unconditionally called `right_rail.pack_forget()` in its wide (`>= PA01_NARROW_WIDTH`) branch, even when `_side_drawer_visible` was `False`.
2. `_build_main_panels` (`ui/mixins/panels.py`), `_open_side_drawer`, and `_close_side_drawer` (`ui/mixins/side_drawer.py`) did not synchronize `right_rail` visibility with `_side_drawer_visible`.
3. All four `right_rail` buttons unconditionally called `self._set_left_panel_visible(False)` regardless of window width, collapsing the left dock even on wide screens.

## Changes Implemented
- **[ui/pa01_layout.py](file:///D:/Misora-Editor/ui/pa01_layout.py)**:
  - Added `is_pa01_narrow_mode(app)` and `collapse_left_panel_if_narrow(app)`.
  - Added `sync_right_rail_visibility(app)` to pack `right_rail` (`before=v_paned`) whenever `not _side_drawer_visible` and hide it when `_side_drawer_visible` is `True`.
  - Updated `apply_pa01_responsive_panels(app, width)` to delegate `right_rail` visibility to `sync_right_rail_visibility(app)` across both wide and narrow widths.
- **[ui/mixins/panels.py](file:///D:/Misora-Editor/ui/mixins/panels.py)**:
  - Synced `right_rail` visibility during `_build_main_panels`.
  - Updated `btn_rail_mtl`, `btn_rail_ai`, `btn_rail_glossary`, and `btn_rail_options` to call `collapse_left_panel_if_narrow(self)` instead of unconditionally closing the left panel.
  - Removed redundant unconditional `self._close_side_drawer()` from `btn_rail_search` / `btn_rail_files` so `_set_left_panel_visible(True)` handles narrow-only exclusion via `is_pa01_narrow_mode(self)`.
- **[ui/mixins/side_drawer.py](file:///D:/Misora-Editor/ui/mixins/side_drawer.py)**:
  - Wired `collapse_left_panel_if_narrow(self)` and `sync_right_rail_visibility(self)` into `_open_side_drawer` and `_close_side_drawer`.
- **Tests**:
  - Updated stale wide-screen `right_rail` assertion in `tests/test_stab_w2_03_t08b1_narrow_reachability.py` (`test_04_pa01_snap_rails_centered_navigation_and_adaptive_controls`).
  - Added headless tests in `tests/test_pa01_layout_helpers.py` and live-Tk regression `test_08_right_rail_wide_close_reopen_symmetry_and_narrow_auto_collapse` in `tests/test_stab_w2_03_t08b1_narrow_reachability.py`.

## Verification Summary
- **Headless CI suites (`python -B -W error::SyntaxWarning`)**: 33 suites / 256 tests PASS.
- **BOM-safe compile**: `COMPILE PASS: 167 files`.
- **Live-Tk suites (`python -B -W error::SyntaxWarning`)**:
  - `tests.test_stab_w2_03_t08b1_narrow_reachability` + `tests.test_pa03_live_tk`: 12/12 PASS.
  - `tests.test_pa02b_live_tk`: 7/7 PASS.
  - `tests.test_v15_s04_layout_drawer_controls` + `tests.test_s8b4_ui_polishing`: 16/16 PASS.
- **Visual QA screenshots** (`right_rail_qa_screenshots/`):
  - `01_maximized_closed.png`: Maximized (`1920x1007`), drawer closed -> `right_rail` visible and unclipped on the right edge.
  - `02_maximized_open.png`: Maximized (`1920x1007`), drawer opened via `btn_rail_mtl` -> drawer open, `right_rail` hidden, left panel remains open.
  - `03_maximized_reclosed.png`: Maximized (`1920x1007`), drawer closed via `✕` -> `right_rail` reappears.
  - `04_narrow_946.png`: Narrow (`946x720`), drawer closed -> both `left_rail` and `right_rail` visible and symmetric.
