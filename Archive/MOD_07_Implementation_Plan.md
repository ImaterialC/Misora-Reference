# `MOD-07` Pre-PR Blueprint, Seam Inventory & Implementation Plan

**Target Repository:** `D:\Misora-Editor` (strictly read-only audit)  
**Baseline:** `main` @ `38bebc539c3f5712cd1d6f7fcd3d496ada318ac6` (`v1.4.15.25`)  
**Target Module:** `ui/mixins/panels.py` (`PanelsMixin`, unblocking post-freeze `T-08` ribbon redesign)  
**Date:** 2026-12-04  

---

## 1. Preflight Check (Verified)

| Check | Observed Value | Status |
|---|---|---|
| `git rev-parse HEAD` | `38bebc539c3f5712cd1d6f7fcd3d496ada318ac6` | PASS |
| `git branch --show-current` | `main` | PASS |
| `git status --short --untracked-files=all` | *(empty)* | PASS |
| `__init__.__version__` | `1.4.15.25` | PASS |
| `pre_pyc_count` | `139` | RECORDED |
| `misora.py` line count | `19,741` | PASS |

---

## 2. Exact Candidate Method Inventory in `MisoraApp` (`misora.py`)

### 2.1 Core Panel Builder & Presentation Helpers (Prompt-Named Candidates)

| Symbol | Lines | Count | Decorators | Exact Signature | Immediate Neighboring Methods |
|---|---|---|---|---|---|
| `_build_main_panels` | `L3268–L4845` | 1578L | *(none)* | `def _build_main_panels(self) -> None:` | Prev: `_apply_styles` (`L2896–L3253`); Next: `_on_debug_settings_changed` (`L4850–L4861`) |
| `_set_ribbon_colors` | `L5506–L5515` | 10L | *(none)* | `def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:` | Prev: `_shortcut_redo` (`L5502–L5504`); Next: `_apply_active_ribbon_color` (`L5517–L5519`) |
| `_apply_active_ribbon_color` | `L5517–L5519` | 3L | *(none)* | `def _apply_active_ribbon_color(self) -> None:` | Prev: `_set_ribbon_colors` (`L5506–L5515`); Next: `_apply_active_ribbon_gradient` (`L5521–L5524`) |
| `_apply_active_ribbon_gradient` | `L5521–L5524` | 4L | *(none)* | `def _apply_active_ribbon_gradient(self) -> None:` | Prev: `_apply_active_ribbon_color` (`L5517–L5519`); Next: `on_open_color_picker` (`L5526–L5539`) |
| `on_open_color_picker` | `L5526–L5539` | 14L | *(none)* | `def on_open_color_picker(self) -> None:` | Prev: `_apply_active_ribbon_gradient` (`L5521–L5524`); Next: `apply_ngui_wrapper` (`L5541–L5562`, **KERNEL — DO NOT MOVE**) |
| `_sync_preview_toggle_availability` | `L5564–L5579` | 16L | *(none)* | `def _sync_preview_toggle_availability(self) -> None:` | Prev: `apply_ngui_wrapper` (`L5541–L5562`, **KERNEL**); Next: `_update_top_header_title` (`L5581–L5591`) |
| `_update_top_header_title` | `L5581–L5591` | 11L | *(none)* | `def _update_top_header_title(self) -> None:` | Prev: `_sync_preview_toggle_availability` (`L5564–L5579`); Next: `_on_toggle_ngui_ribbon` (`L5593–L5610`) |
| `_on_toggle_ngui_ribbon` | `L5593–L5610` | 18L | *(none)* | `def _on_toggle_ngui_ribbon(self) -> None:` | Prev: `_update_top_header_title` (`L5581–L5591`); Next: `_on_dialogue_preview_configure` (`L5612–L5621`) |
| `_update_empty_state_visibility` | `L7870–L7893` | 24L | *(none)* | `def _update_empty_state_visibility(self) -> None:` | Prev: `open_file` (`L7583–L7868`); Next: `_update_views` (`L7895–L8091`) |
| `_on_toggle_left_panel` | `L15766–L15769` | 4L | *(none)* | `def _on_toggle_left_panel(self) -> None:` | Prev: `_set_left_panel_visible` (`L15726–L15764`); Next: `_toggle_dock_collapse` (`L15771–L15774`) |

### 2.2 Immediately Adjacent Panel / Ribbon / Dock Presentation Helpers (Disposition Audit)

| Symbol | Lines | Count | Decorators | Exact Signature | Immediate Neighbors & Recommendation |
|---|---|---|---|---|---|
| `_shortcut_wrap` | `L5494–L5496` | 3L | *(none)* | `def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:` | Prev: `_highlight_secret_whitespace` (`L5484–L5489`); Next: `_shortcut_undo`. Keyboard shortcut delegator -> **KEEP in `misora.py`**. |
| `_shortcut_undo` | `L5498–L5500` | 3L | *(none)* | `def _shortcut_undo(self) -> str:` | Prev: `_shortcut_wrap`; Next: `_shortcut_redo`. Keyboard shortcut delegator -> **KEEP in `misora.py`**. |
| `_shortcut_redo` | `L5502–L5504` | 3L | *(none)* | `def _shortcut_redo(self) -> str:` | Prev: `_shortcut_undo`; Next: `_set_ribbon_colors`. Keyboard shortcut delegator -> **KEEP in `misora.py`**. |
| `_on_dialogue_preview_configure` | `L5612–L5621` | 10L | *(none)* | `def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:` | Prev: `_on_toggle_ngui_ribbon`; Next: `_hide_dialogue_preview_and_restore_editor`. Pure `<Configure>` scrollregion callback bound at `L4330` -> **MOVE with `_build_main_panels` (or keep if minimal scope)**. |
| `_hide_dialogue_preview_and_restore_editor` | `L5623–L5632` | 10L | *(none)* | `def _hide_dialogue_preview_and_restore_editor(self) -> None:` | Prev: `_on_dialogue_preview_configure`; Next: `_render_dialogue_preview_frame` (`L5634+`). Pure pack-order swap helper called by `_update_views` (`L7909, L7952, L8028`) -> **OPTIONAL MOVE** (or keep next to `_render_dialogue_preview_frame`). |
| `_switch_dock_tab` | `L15707–L15724` | 18L | *(none)* | `def _switch_dock_tab(self, tab_name: str) -> None:` | Prev: `_on_close_all` / file-ops (`L15701` end); Next: `_set_left_panel_visible`. Switches `tab_search_frame`/`tab_files_frame` and calls `_refresh_opened_files_list()`. |
| `_set_left_panel_visible` | `L15726–L15764` | 39L | *(none)* | `def _set_left_panel_visible(self, visible: bool) -> None:` | Prev: `_switch_dock_tab`; Next: `_on_toggle_left_panel`. Underlying implementation called **exclusively** by `_on_toggle_left_panel` (`L15769`) and `_toggle_dock_collapse` (`L15774`) -> **RECOMMEND MOVE WITH `_on_toggle_left_panel`**. |
| `_toggle_dock_collapse` | `L15771–L15774` | 4L | *(none)* | `def _toggle_dock_collapse(self) -> None:` | Prev: `_on_toggle_left_panel`; Next: `_refresh_opened_files_list` (`L15776+`). 4L wrapper calling `_set_left_panel_visible(is_collapsed)` -> **RECOMMEND MOVE WITH `_on_toggle_left_panel`**. |
| `_on_size_dropdown_clicked` | `L10053–L10066` | 14L | *(none)* | `def _on_size_dropdown_clicked(self) -> None:` | Ribbon `Size` popup menu (`<size=...>`). Adjacent to `on_insert_font_size` (`L10068+`). Recommend **KEEP** near `on_insert_font_size` (or move only if ribbon dropdown moves in `T-08`). |

### 2.3 Internal Section Breakdown of `_build_main_panels` (`L3268–L4845`, 1578L)

| # | Region | Lines | Length | Key Widgets Created (`self.*`) |
|---|---|---|---|---|
| 1 | Setup & Horizontal PanedWindow | `L3268–L3287` | 20L | `self.h_paned` |
| 2 | Left Dock (Tab Bar + Search Results + Opened Files) | `L3288–L3480` | 193L | `self.left_frame`, `self.dock_tab_bar`, `self.btn_tab_search`, `self.btn_tab_files`, `self.btn_dock_pin`, `self.tab_search_frame`, `self.lbl_results_title`, `self.btn_clear_res`, `self.tree_container`, `self.txt_results`, `self.tab_files_frame`, `self.lbl_files_title`, `self.btn_open_more`, `self.files_container`, `self.txt_opened_files` |
| 3 | Center/Right Frame & Vertical PanedWindow | `L3482–L3508` | 27L | `self.right_frame`, `self.btn_reopen_left`, `self.v_paned` |
| 4 | Top View & `gd_header` (Lock, Title, Selection, View Group, MTL, AI, Nav, Overflow, Counter) | `L3509–L3721` | 213L | `self.top_view`, `self.btn_lock_box`, `self.lbl_gd_title`, `self.cb_dialogue_select`, `self.btn_select_all_boxes`, `self.btn_deselect_all_boxes`, `self.lbl_box_counter`, `self.lbl_char_overflow`, `self.btn_next`, `self.btn_prev`, `self.btn_ai_prompt`, `self.btn_translate`, `self.view_group`, `self.cb_sel_box`, `self.cb_cont`, `self.cb_compiled` |
| 5 | Speaker Row (`speaker_view_row`) & Local Palette Vars | `L3723–L3807` | 85L | `self.speaker_view_row`, `self.speaker_var`, `self.entry_speaker`, `self.btn_speaker_dropdown`, `self.btn_pin_speaker`, `self.lbl_voice_cue`, `self.lbl_segs_badge` (and computes `btn_bg`, `btn_hover`, `btn_fg`, `accent_bg`, `accent_hover`, `fg_accent` mid-block at `L3789–L3795`) |
| 6 | NGUI Ribbon (`ribbon_actions_row`, `ribbon_frame`) & `btn_dash` | `L3809–L3996` | 188L | `self.ribbon_actions_row`, `self.ribbon_frame`, `self.btn_ribbon_swatch`, `self.btn_eyedropper`, `self.btn_ruby`, `self.btn_dash` (parented to `self`, unmapped), `self.btn_format_buttons`, `self.btn_size` |
| 7 | Edit Action Toolbar (`actions_bar` docked in `speaker_view_row`) | `L3998–L4141` | 144L | `self.actions_bar`, `self.btn_sel_story`, `self.btn_cut`, `self.btn_copy`, `self.btn_paste`, `self.btn_box_new`, `self.btn_box_cut`, `self.btn_box_copy`, `self.btn_box_paste`, `self.btn_player`, `self.btn_ribbon_undo`, `self.btn_ribbon_redo` |
| 8 | Initial Ribbon Pack-Forget & Gutter Colors | `L4143–L4149` | 7L | Hides `ribbon_frame`/`ribbon_actions_row` if `not var_show_ngui_ribbon.get()`; computes `gutter_bg`, `gutter_fg` |
| 9 | Empty State Frame (`empty_state_frame`) | `L4151–L4187` | 37L | `self.empty_state_frame`, `self.btn_empty_open`, `self.lbl_empty_dnd_hint` |
| 10 | Dialogue View (`gd_scroll_wrap`, Editor, Preview Canvas, Box 0 Metadata) | `L4189–L4482` | 294L | `self.gd_scroll_wrap`, `self.gd_canvas`, `self.gd_inner`, `self.ruler_clean`, `self.clean_editor_row`, `self.clean_scroll_x`, `self.gutter_clean`, `self.txt_dialogue`, `self.dialogue_preview_canvas`, `self.txt_dialogue_preview`, `self.panel_box0_metadata`, `self.entry_box0_title`, `self.entry_box0_subtitle`, `self.lbl_box0_summary_len`, `self.txt_box0_summary` |
| 11 | All Script View (`continuous_wrap`, Virtualized Canvas, `txt_continuous`, `txt_all_script`) | `L4484–L4649` | 166L | `self.continuous_wrap`, `self.ruler_cont`, `self.cont_editor_row`, `self.cont_canvas`, `self.cont_scroll_y`, `self.cont_stream_frame`, `self.gutter_cont`, `self.txt_continuous`, `self.txt_all_script` |
| 12 | Bottom View (Quick Edit & Raw Commands Tabs) | `L4651–L4845` | 195L | `self.bottom_view`, `self.bottom_tab_bar`, `self.btn_tab_quick_edit`, `self.btn_tab_raw_commands`, `self.tab_quick_edit_frame`, `self.lbl_qe_title`, `self.lbl_qe_segs_badge`, `self.qe_body_wrap`, `self.qe_scroll_y`, `self.qe_scroll_x`, `self.txt_quick_edit`, `self.lbl_qe_placeholder`, `self._qe_seg_widgets`, `self.tab_raw_frame`, `self.lbl_raw_title`, `self.btn_edit_raw`, `self.btn_cancel_raw`, `self.btn_apply_raw`, `self.txt_raw` |

#### Local Variables Shared Across Region Boundaries in `_build_main_panels` (Exact AST Inventory: 15 Variables)

| Local Variable | Defined In (Line) | Read In Regions (Lines) | Notes for Wholesale Move vs Sub-Builder Split |
|---|---|---|---|
| `t` | `setup_and_hpaned` (`L3269`) | All regions except `ribbon_init_and_gutter_colors` | `self.theme` dict; every sub-builder would need `t` (or read `self.theme`). |
| `u_sz` | `setup_and_hpaned` (`L3273`) | `left_dock`, `top_view_and_gd_header`, `speaker_row`, `edit_action_toolbar`, `empty_state_frame`, `dialogue_view`, `bottom_view` | `int(self.prefs["ui_font_size"])`. |
| `d_fam` | `setup_and_hpaned` (`L3270`) | `speaker_row`, `dialogue_view`, `all_script_view` | `self.prefs["dialogue_font_family"]`. |
| `d_sz` | `setup_and_hpaned` (`L3271`) | `speaker_row`, `dialogue_view`, `all_script_view` | `int(self.prefs["dialogue_font_size"])`. |
| `r_sz` | `setup_and_hpaned` (`L3272`) | `bottom_view_qe_and_raw` (`L4831`) | `int(self.prefs["raw_font_size"])` — only used in Raw Commands! |
| `top_view` | `top_view_and_gd_header` (`L3510`) | `top_view_and_gd_header`, `speaker_row` (`L3724`), `ngui_ribbon_row` (`L3810`), `empty_state_frame` (`L4152`), `dialogue_view` (`L4190`), `all_script_view` (`L4485`) | Also stored as `self.top_view = top_view` (`L3511`). |
| `btn_bg` | `speaker_row` (`L3790`) | `speaker_row` (`L3792`), `ngui_ribbon_row` (`L3884, 3927, 3959, 3982`), `edit_action_toolbar` (`L4008..4130`) | Computed mid-way inside `speaker_row` between `btn_pin_speaker` and `lbl_voice_cue`! |
| `btn_hover` | `speaker_row` (`L3791`) | `ngui_ribbon_row` (`L3885, 3929, 3961, 3984`), `edit_action_toolbar` (`L4008..4131`) | Same palette block. |
| `btn_fg` | `speaker_row` (`L3792`) | `ngui_ribbon_row` (`L3883..3985`), `edit_action_toolbar` (`L4008..4132`) | Same palette block. |
| `accent_bg` | `speaker_row` (`L3793`) | `speaker_row` (`L3795`), `ngui_ribbon_row` (`L3840, 3861, 3905`) | Same palette block. |
| `accent_hover` | `speaker_row` (`L3794`) | `ngui_ribbon_row` (`L3842, 3863, 3907`) | Same palette block. |
| `fg_accent` | `speaker_row` (`L3795`) | `ngui_ribbon_row` (`L3841, 3843, 3862, 3864, 3906, 3908`) | Same palette block. |
| `gutter_bg` | `ribbon_init_and_gutter_colors` (`L4148`) | `dialogue_view` (`L4224, 4246`), `all_script_view` (`L4491, 4528`) | Depends on `self._is_light_theme()`. |
| `gutter_fg` | `ribbon_init_and_gutter_colors` (`L4149`) | `dialogue_view` (`L4247`), `all_script_view` (`L4529`) | Depends on `self._is_light_theme()`. |
| `d_font_tuple` | `dialogue_view` (`L4241`) | `dialogue_view` (`L4245, 4266`), `bottom_view_qe_and_raw` (`L4719`) | `self._get_dialogue_font_tuple(d_sz)` reused for `txt_quick_edit`. |

*Architecture decision note:* Wholesale moving `_build_main_panels` into `PanelsMixin` first (pure Strangler Fig move, matching `MOD-06`'s wholesale move of `_build_menu` and `_build_search_bar`) avoids refactoring 15 shared locals during extraction; splitting `_build_main_panels` into `_build_ribbon_row` / `_build_actions_bar` sub-builders can then happen cleanly inside `ui/mixins/panels.py` (or in `T-08`) with zero `misora.py` churn. Note also that `self.actions_bar` (`L3999`) is parented to `self.speaker_view_row` (`L3724`), while `self.ribbon_actions_row` (`L3810`) is packed into `top_view` right after `speaker_view_row` (`L5601`), and `edit_action_toolbar` (`L3998–L4141`) sits *after* `ngui_ribbon_row` (`L3809–L3996`) in source order before `L4144–L4146` packs/forgets `ribbon_frame` and `ribbon_actions_row`.

### 2.4 Explicit Kernel Exclusion Audit: `apply_ngui_wrapper`

- **Exact location:** `misora.py:L5541–L5562` (22 lines), signature `def apply_ngui_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`.
- **Nested/local dependencies:** **NONE** (`nested defs = []`). It has no shared local variables with `on_open_color_picker` (`L5526–L5539`) or `_sync_preview_toggle_availability` (`L5564–L5579`).
- **Active callers across repo (must remain functional via `self.apply_ngui_wrapper` on `MisoraApp`):**
  - `misora.py:L3936` (`btn_dash` command inside `_build_main_panels`)
  - `misora.py:L3969` (`mini_style_buttons` command inside `_build_main_panels`)
  - `misora.py:L5495` (`_shortcut_wrap`)
  - `misora.py:L5519` (`_apply_active_ribbon_color`)
  - `misora.py:L5524` (`_apply_active_ribbon_gradient`)
  - `misora.py:L6656` (`_card_shortcut_wrap`? Wait: `misora.py:6656` / `L8815-8825` area) — actually `misora.py:6656` and `misora.py:12321` (`on_insert_playername`)
  - `ui/mixins/chrome.py:L266, L267, L268, L272` (`edit_menu` commands)
  - `ui/widgets.py:L776, L783` (`NguiColorPickerPopup` insert color/gradient callbacks)
  - `tests/test_p3_s13_ribbon_shortcuts.py:L135, L163, L189`
- **Verdict:** `apply_ngui_wrapper` **STAYS** in `misora.py` kernel; `PanelsMixin` calls `self.apply_ngui_wrapper(...)` transparently through MRO.

### 2.5 `super()`, Class-Body Aliases & Collision Audit

- **`super()` calls inside candidate methods:** **0** across all 10 primary candidates and all 6 adjacent panel helpers.
- **Class-body aliases on `MisoraApp`:** None of the candidate or adjacent panel helper names are aliased on `MisoraApp` (`MisoraApp` class-body assigns are solely `_TK_VAR_ATTRS` at `L1279`, `_prompt_insert_ruby = on_insert_ruby` at `L6864`, `on_copy_script_triple_enter = on_copy_script` at `L8857`, `_MTL_DRAWER_*` at `L16888–L16897`, `on_apply_translation_clipboard = on_paste_cross_box` at `L19292`).
- **Name collisions with `ChromeMixin`, `tk.Tk`, `tk.Misc`, `tk.Wm`:** **0 collisions** (`False` for all 10 primary candidates and all 6 adjacent helpers against `ChromeMixin`, `tk.Tk`, `tk.Misc`, `tk.Wm`).

---

## 3. Exhaustive Free-Global, Import & State Dependency Map

### 3.1 Module-Level Globals / Imports Referenced Inside Candidate Methods

| Symbol | Used In (Candidate Methods) | Current Definition / Import in `misora.py` | Canonical Origin Module | Recommended Resolution in `ui/mixins/panels.py` |
|---|---|---|---|---|
| `tk` | `_build_main_panels`, `_on_dialogue_preview_configure` | `L28: import tkinter as tk` | stdlib `tkinter` | Direct import (`import tkinter as tk`) |
| `ttk` | `_build_main_panels` | `L34: from tkinter import ..., ttk` | stdlib `tkinter.ttk` | Direct import (`from tkinter import ttk`) |
| `List` | `_build_main_panels` | `L35: from typing import ..., List` | stdlib `typing` | Direct import (`from typing import List`) |
| `Optional` | `_on_dialogue_preview_configure` | `L35: from typing import ..., Optional` | stdlib `typing` | Direct import (`from typing import Optional`) |
| `DIALOGUE_MAX_DIGITS` | `_build_main_panels` (`L3598, L3606`) | `L167–173: from ui.dialogs.common import DIALOGUE_MAX_DIGITS` | `ui/dialogs/common.py:L23` | `resolve_legacy_symbol("DIALOGUE_MAX_DIGITS", DIALOGUE_MAX_DIGITS)` inside `_build_main_panels` |
| `DIALOGUE_MAX_LINES` | `_build_main_panels` (`L3598, L3606`) | `L167–174: from ui.dialogs.common import DIALOGUE_MAX_LINES` | `ui/dialogs/common.py:L24` | `resolve_legacy_symbol("DIALOGUE_MAX_LINES", DIALOGUE_MAX_LINES)` inside `_build_main_panels` |
| `best_contrast_fg` | `_build_main_panels` (`L3407, L3523, L3792, L3795, L4162, L4164, L4312, L4710, L4711`), `_switch_dock_tab` (`L15711–15712`) | `L63–68: from ui.theme_utils import best_contrast_fg` | `ui/theme_utils.py:L98` | `resolve_legacy_callable("best_contrast_fg", best_contrast_fg)` inside method body |
| `HEX_COLOR_RE` | `_set_ribbon_colors` (`L5507, L5514`) | `L63–64: from ui.theme_utils import HEX_COLOR_RE` | `ui/theme_utils.py:L7` | `resolve_legacy_symbol("HEX_COLOR_RE", HEX_COLOR_RE)` inside `_set_ribbon_colors` |
| `create_tooltip` | `_build_main_panels` (23 call sites) | `L72–74: from ui.widgets import create_tooltip` | `ui/widgets.py:L195` | `resolve_legacy_callable("create_tooltip", create_tooltip)` inside `_build_main_panels` |
| `NguiColorPickerPopup` | `on_open_color_picker` (`L5535`) | `L72–75: from ui.widgets import NguiColorPickerPopup` | `ui/widgets.py:L201` | `resolve_legacy_callable("NguiColorPickerPopup", NguiColorPickerPopup)` inside `on_open_color_picker` |

*(Note: `PRICONNE_SWATCHES`, `THEME_PRESETS`, `_ensure_wcag_fg`, `_wcag_muted_fg`, and `Path` are **NOT** referenced in `_build_main_panels` or any of the candidate panel/ribbon presentation helpers.)*

### 3.2 Tk Variables (`tk.*Var`) Created or Referenced in Candidate Methods

#### Created inside candidate methods (2 variables, both inside `_build_main_panels`):

| Attribute | Tk Type | Creation Line | `master=self` Verified? | In `MisoraApp._TK_VAR_ATTRS` (`L1279–L1290`)? |
|---|---|---|---|---|
| `self.var_dialogue_box_sel` | `tk.BooleanVar` | `misora.py:L3548` (`self.var_dialogue_box_sel = tk.BooleanVar(master=self, value=False)`) | YES (`master=self`) | YES (`L1285`) |
| `self.speaker_var` | `tk.StringVar` | `misora.py:L3732` (`self.speaker_var = tk.StringVar(master=self)`) | YES (`master=self`) | YES (`L1289`) |

#### Referenced (read/written) inside candidate methods (created elsewhere, all in `_TK_VAR_ATTRS`):

| Attribute | Origin | Used In Candidate Methods | In `_TK_VAR_ATTRS`? |
|---|---|---|---|
| `var_select_box_mode` | `MisoraApp.__init__` (`L845`) | `_build_main_panels` (`L3658`) | YES (`L1288`) |
| `var_continuous_view` | `ChromeMixin._build_menu` | `_build_main_panels` (`L3682`), `_sync_preview_toggle_availability` (`L5566`), `_update_top_header_title` (`L5585`), `_update_empty_state_visibility` (`L7883`) | YES (`L1281`) |
| `var_preview_compiled` | `ChromeMixin._build_menu` | `_build_main_panels` (`L3706`), `_sync_preview_toggle_availability` (`L5567–5568`), `_update_top_header_title` (`L5586`) | YES (`L1281`) |
| `var_show_ngui_ribbon` | `ChromeMixin._build_menu` | `_build_main_panels` (`L4144`), `_on_toggle_ngui_ribbon` (`L5597`) | YES (`L1282`) |
| `var_show_left_panel` | `ChromeMixin._build_menu` | `_set_left_panel_visible` (`L15735–15736, L15757–15758`), `_on_toggle_left_panel` (`L15768`) | YES (`L1282`) |
| `var_box0_title` | `MisoraApp.__init__` (`L778`) | `_build_main_panels` (`L4376`) | YES (`L1288`) |
| `var_box0_subtitle` | `MisoraApp.__init__` (`L779`) | `_build_main_panels` (`L4410`) | YES (`L1288`) |

### 3.3 `after()` / `after_idle()` / `after_cancel()` & Timer Attribute Cross-Check

All calls exist inside `_build_main_panels` (zero in the smaller candidate helpers):

| Line | Call Type | Timer Attribute / Context | Cross-Check vs `_teardown_app_resources()` (`L1292–L1448`) |
|---|---|---|---|
| `L3751` | `self.after_idle(...)` | Bound to `entry_speaker <Button-1>` (`self._on_speaker_entry_clicked`) | UI-thread event binding only; swept by `self.tk.call("after", "info")` (`L1326`) |
| `L3759` | `self.after_idle(...)` | Bound to `entry_speaker <<Cut>>` (`self._on_speaker_virtual_edit`) | UI-thread event binding only; swept at `L1326` |
| `L3760` | `self.after_idle(...)` | Bound to `entry_speaker <<Paste>>` (`self._on_speaker_virtual_edit`) | UI-thread event binding only; swept at `L1326` |
| `L4286` | `self.after_idle(...)` | Bound to `txt_dialogue <<Cut>>` (`self._commit_widget_edit`) | UI-thread event binding only; swept at `L1326` |
| `L4287` | `self.after_idle(...)` | Bound to `txt_dialogue <<Paste>>` (`self._commit_widget_edit`) | UI-thread event binding only; swept at `L1326` |
| `L4515` | `self.after_cancel(self._cont_resize_job)` | Inside `_on_cont_canvas_configure` | Explicitly cancelled & cleared at `_teardown_app_resources` `L1342` (`"_cont_resize_job"`) |
| `L4518` | `self._cont_resize_job = self.after(15, ...)` | Inside `_on_cont_canvas_configure` | Explicitly cancelled & cleared at `_teardown_app_resources` `L1342` (`"_cont_resize_job"`) |
| `L4749` | `self.after_idle(...)` | Bound to `txt_quick_edit <<Paste>>` (`self._on_quick_edit_changed`) | UI-thread event binding only; swept at `L1326` |
| `L4750` | `self.after_idle(...)` | Bound to `txt_quick_edit <<Cut>>` (`self._on_quick_edit_changed`) | UI-thread event binding only; swept at `L1326` |

> **Important `MOD-06` parity note:** `test_mod_06_ui_mixins_chrome_extract.py:L227-230` asserted `0` `after_idle` calls in `chrome.py` because `ChromeMixin` happened to have none; `PanelsMixin._build_main_panels` legitimately installs 7 widget event-bound `after_idle` callbacks on the UI thread (zero in worker threads), so `test_mod_07` must NOT blindly copy that `after_idle == 0` assertion, while verifying `_cont_resize_job` teardown parity.

### 3.4 `self.<attr>` Writes/Reads & `self.<method>()` Callbacks

- **Aggregate counts inside `_build_main_panels` (`L3268–L4845`):**
  - `self.<attr>` writes: **140** unique non-method attributes (`h_paned`, `left_frame`, `right_frame`, `v_paned`, `top_view`, `bottom_view`, `btn_*`, `ico_*`, `lbl_*`, `cb_*`, `txt_*`, `entry_*`, `ruler_*`, `gutter_*`, `_cont_resize_job`, `_dialogue_preview_win`, `_dock_pin_tooltip`, `_gd_canvas_win`, `_preview_saved_editor_state`, `_qe_seg_widgets`, `_raw_edit_mode`, etc.).
  - `self.<attr>` non-method reads: **143** unique attributes (`_active_ngui_color`, `_cont_resize_job`, `_left_dock_tab`, `_left_dock_width`, `prefs`, `show_column_ruler`, `show_line_numbers`, `theme`, `var_box0_subtitle`, `var_box0_title`, `var_continuous_view`, `var_preview_compiled`, `var_select_box_mode`, `var_show_ngui_ribbon`, plus widgets/icons configured/packed after creation).
  - `self.<method>()` direct calls: **31** unique methods (`_commit_widget_edit`, `_configure_editor_rich_tags`, `_get_dialogue_font_tuple`, `_install_shortcuts_bindtag`, `_is_dark_color`, `_is_light_theme`, `_on_as_viewport_resized`, `_on_box0_metadata_edited`, `_on_quick_edit_changed`, `_on_results_step`, `_on_speaker_focus_in`, `_redraw_pixel_rulers`, `_shift_hex`, `_shortcut_redo`, `_shortcut_undo`, `_shortcut_wrap`, `_switch_bottom_tab`, `_switch_dock_tab`, `_sync_continuous_gutter_scroll`, `_tag_role`, `after`, `after_cancel`, `after_idle`, `apply_ngui_wrapper`, `get_icon`, `on_next_box`, `on_open_file`, `on_paste_cross_box`, `on_prev_box`, `on_select_whole_story`, `on_show_find`).
  - `self.<method>` callback references (`command=` / `.bind()` / scroll commands): **58** additional unique methods (`_apply_active_ribbon_color`, `_apply_active_ribbon_gradient`, `_on_as_mousewheel`, `_on_as_scrollbar`, `_on_continuous_*`, `_on_deselect_all_boxes`, `_on_dialogue_box_sel_toggle`, `_on_dialogue_key_down`, `_on_dialogue_key_up`, `_on_dialogue_preview_configure`, `_on_gd_mousewheel`, `_on_gd_scrollbar`, `_on_opened_files_*`, `_on_quick_edit_focus_out`, `_on_results_*`, `_on_select_all_boxes`, `_on_size_dropdown_clicked`, `_on_speaker_*`, `_on_toggle_continuous_view`, `_on_toggle_pin_speaker`, `_on_toggle_preview_compiled`, `_on_toggle_select_box_mode`, `_sync_gd_scroll_bounds`, `_toggle_dock_collapse`, `on_apply_raw_commands`, `on_box_*`, `on_cancel_raw_edit_mode`, `on_clear_search`, `on_copy_ai_prompt`, `on_enter_raw_edit_mode`, `on_insert_playername`, `on_insert_ruby`, `on_open_color_picker`, `on_open_translator_assistant`, `on_redo`, `on_text_*`, `on_toggle_lock_current_box`, `on_undo`) — **89** unique `MisoraApp`/`ChromeMixin` method references total.
- **Counts for the smaller candidate helpers:**
  - `_update_empty_state_visibility`: 0 writes, 7 reads (`continuous_wrap`, `current_doc`, `current_file_path`, `empty_state_frame`, `gd_scroll_wrap`, `open_documents`, `var_continuous_view`), 0 calls.
  - `_set_ribbon_colors`: 2 writes (`_active_ngui_color`, `_active_ngui_grad_end`), 2 reads (`_active_ngui_color`, `btn_ribbon_swatch`), 0 calls.
  - `_apply_active_ribbon_color`: 0 writes, 1 read (`_active_ngui_color`), 1 call (`apply_ngui_wrapper`).
  - `_apply_active_ribbon_gradient`: 0 writes, 2 reads (`_active_ngui_color`, `_active_ngui_grad_end`), 1 call (`apply_ngui_wrapper`).
  - `on_open_color_picker`: 1 write (`_color_picker_win`), 4 reads (`_active_ngui_color`, `_active_ngui_grad_end`, `_color_picker_win`, `logger`), 0 calls. (Note `_color_picker_win` is cleaned up in `_teardown_app_resources` `L1430`.)
  - `_on_toggle_ngui_ribbon`: 0 writes, 4 reads (`ribbon_actions_row`, `ribbon_frame`, `speaker_view_row`, `var_show_ngui_ribbon`), 2 calls (`_is_widget_packed`, `_save_user_prefs`).
  - `_on_toggle_left_panel`: 0 writes, 1 read (`var_show_left_panel`), 1 call (`_set_left_panel_visible`).
  - `_sync_preview_toggle_availability`: 0 writes, 5 reads (`_idx_view_preview`, `cb_compiled`, `var_continuous_view`, `var_preview_compiled`, `view_menu`), 0 calls.
  - `_update_top_header_title`: 0 writes, 3 reads (`lbl_gd_title`, `var_continuous_view`, `var_preview_compiled`), 0 calls.
  - Adjacent `_set_left_panel_visible`: 2 writes (`_dock_collapsed`, `_left_dock_width`), 6 reads (`btn_reopen_left`, `h_paned`, `left_frame`, `right_frame`, `v_paned`, `var_show_left_panel`), 1 call (`_is_widget_packed`).
  - Adjacent `_toggle_dock_collapse`: 0 writes, 0 reads, 1 call (`_set_left_panel_visible`).
- **Guarded compatibility / dead-code widgets:**
  - `self.btn_dash` (`misora.py:L3922–L3940`): created parented directly to `self` (NOT `ribbon_frame`) and intentionally **unmapped** (`winfo_manager() == ""`). Actively asserted by `tests/test_p3_s13_ribbon_shortcuts.py:L291` and `tests/test_p3_s14_toolbar_search_ui.py:L182-189`. **MUST BE PRESERVED verbatim in `PanelsMixin._build_main_panels`**.
  - `tests/test_p3_s23_dead_code_cleanup.py`: verifies `_update_gutter_cont` and `BatchTranslateDialog._toggle_pin_top` remain removed, `TranslatorAssistantDialog._toggle_pin_top` and `_update_gutter_clean` remain intact, and `NguiColorPickerPopup` / `AIPromptSettingsDialog` wording. No candidate method interferes with `test_p3_s23`.

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory (CRITICAL FOR `MOD-07`)

### 4.1 Source-Scanning / AST / Regex Tests Reading `misora.py` (89 total test files scanned)

| Test File & Line(s) | What It Inspects | Impact of Moving Candidate Methods to `ui/mixins/panels.py` |
|---|---|---|
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:L467–477` | Reads `misora.py` text (`misora_src = (_REPO / "misora.py").read_text(encoding="utf-8")`) and asserts `'get_icon("<name>"'` exists in `misora_src` for: `"language-translation-icon"`, `"BoxConversationList"`, `"BoxD"`, `"BoxCopy"`, `"BoxCut"`, `"BoxPaste"`, `"BoxInsert"`, `"BoxReplace"`, and asserts `"BoxConversation"` is absent. | **WILL BREAK!** `BoxInsert` and `BoxReplace` live at `misora.py:L9577–9578` (`_show_box_paste_mode_dialog`), but the first **6 icon calls** (`language-translation-icon` `L3632`, `BoxConversationList` `L3675`, `BoxD` `L4041`, `BoxCut` `L4049`, `BoxCopy` `L4057`, `BoxPaste` `L4065`) exist **ONLY inside `_build_main_panels`**! **Action:** `MOD-07` allowlist MUST include updating `test_v15_s11e_polish_splash_menu_tooltips.py:L467-477` to read both `misora.py` and `ui/mixins/panels.py` (or adjust scope explicitly). |
| `tests/test_mod_06_ui_mixins_chrome_extract.py:L68` | Asserts `self.assertEqual(misora.MisoraApp.__bases__, (ChromeMixin, tk.Tk))`. | **WILL BREAK!** Adding `PanelsMixin` to `MisoraApp` changes `__bases__` to `(ChromeMixin, PanelsMixin, tk.Tk)` (or `(PanelsMixin, ChromeMixin, tk.Tk)`). **Action:** `MOD-07` allowlist MUST include updating `test_mod_06_ui_mixins_chrome_extract.py:L68` (e.g., checking `ChromeMixin in MisoraApp.__bases__` and `MisoraApp.__bases__[-1] is tk.Tk`), unless `PanelsMixin` were placed on `ChromeMixin` (not recommended; horizontal mixin siblings on `MisoraApp` are cleaner). |
| `tests/test_mod_06_ui_mixins_chrome_extract.py:L232–244` | Parses `misora.py` AST for `MisoraApp._teardown_app_resources` and checks `_status_after_id`, `_toast_after_id`, `_toast_queue`, `_toast_widget`, `_toast_active`. | **SAFE** (`_teardown_app_resources` stays in `misora.py`). |
| `tests/test_stab_w2_03_t08b1_narrow_reachability.py:L309–327` | Parses `misora.py` AST, checks all `.winfo_ismapped()` calls in `misora.py` belong to `_redraw_pixel_rulers` (`4` calls across `3` lines). | **SAFE** (zero `winfo_ismapped()` calls exist in `_build_main_panels` or any candidate method). |
| `tests/test_s8b4_ui_polishing.py:L70–94` | Calls `inspect.getsource(misora.NguiColorPickerPopup)` and parses AST for runtime DPI mutation. Also runtime tests `test_03`..`test_08` inspect `h_paned`, `v_paned`, `_toggle_dock_collapse`, ribbon/toolbar buttons & tooltips. | **SAFE** (`NguiColorPickerPopup` stays re-exported from `ui/widgets.py`; runtime tests pass through MRO). |
| `tests/test_t01_empty_state_overlay.py:L1–235` | Runtime behavioral tests only (`empty_state_frame`, `gd_scroll_wrap`, `continuous_wrap`, `clean_scroll_x`, pack order). Zero `misora.py` text/AST reads. | **SAFE** (exercises `_build_main_panels` and `_update_empty_state_visibility` at runtime). |
| `tests/test_t02_next_tooltip.py:L1–90` | Runtime tooltip & constant checks (`lbl_char_overflow._tooltip.text`, `btn_next`, `btn_prev`, `DIALOGUE_MAX_DIGITS`, `DIALOGUE_MAX_LINES`). Zero `misora.py` text/AST reads. | **SAFE** (exercises `_build_main_panels` at runtime). |
| `tests/test_v15_s03_all_script_preview_paste.py:L384–387` | Regex-scans `misora.py` and `assets/preview_frames.py` for zero `AtlasAdv` asset refs. | **SAFE** (candidate methods have zero `AtlasAdv` refs). |
| `tests/test_v15_s08_release_gate_stress.py:L390–400` | Parses AST of `misora.py`, `core/mtl_engine.py`, `assets/splash.py` checking `_get_app_version`, `_load_app_version`, `on_about` have no hardcoded version literals. | **SAFE** (no version functions in `MOD-07`). |
| `tests/test_p3_s11_mtl_threading.py:L100–145` | Uses `inspect.getsource(misora.MisoraApp.on_translate_current_box)` and AST lookup for `MTLSettingsDialog`/`TranslatorAssistantDialog` checking zero `after_idle`. | **SAFE** (`on_translate_current_box` stays in `misora.py`). |
| `tests/test_s8a_dialog_grab_safety.py:L38–50, L233–278` | Calls `_assert_tk_vars_specify_master` on `MTLSettingsDialog`, `AIPromptSettingsDialog`, `TranslatorAssistantDialog`, `BatchTranslateDialog`. | **SAFE**. |
| `tests/test_p3_s20_mtl_drawer_dialogue.py:L232` | Calls `inspect.getsource(misora.TranslatorAssistantDialog)`. | **SAFE**. |
| `tests/test_stab_w2_02_t08a_geometry_win64.py:L173` | Calls `inspect.getsource(MisoraApp._get_monitor_work_area)`. | **SAFE**. |

### 4.2 `mock.patch` / `patch.object` Targeting `misora.<symbol>`

- **Candidate method patches:**
  - `tests/test_v15_s11e_polish_splash_menu_tooltips.py:L339`: `patch.object(misora.MisoraApp, "_build_main_panels", side_effect=RuntimeError("boom"))` -> **SAFE** via Python MRO (`patch.object` temporarily sets `_build_main_panels` on `MisoraApp.__dict__`, shadowing `PanelsMixin._build_main_panels`, and deletes it on exit).
- **Free globals referenced inside candidate methods:**
  - Exhaustive scan across all 89 test files found **ZERO** `patch` / `patch.object` calls targeting `misora.DIALOGUE_MAX_DIGITS`, `misora.DIALOGUE_MAX_LINES`, `misora.best_contrast_fg`, `misora.create_tooltip`, `misora.HEX_COLOR_RE`, `misora.NguiColorPickerPopup`, or `misora.ttk`.
  - Existing `misora.tk` patches: `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py:L326` (`misora.tk.Toplevel.destroy`) and `tests/test_v15_s11b_scanner_save_preview.py:L390` (`misora.tk.Menu`) — neither affects candidate methods.
  - Nevertheless, following `MOD-06` discipline (`ui/legacy_seam.py`), using `resolve_legacy_symbol` / `resolve_legacy_callable` inside method bodies for `DIALOGUE_MAX_DIGITS`, `DIALOGUE_MAX_LINES`, `best_contrast_fg`, `create_tooltip`, `HEX_COLOR_RE`, and `NguiColorPickerPopup` keeps `misora.<sym>` monkeypatchable without importing `misora` at module top level.

### 4.3 Direct Mentions of Candidate & Adjacent Panel Methods Across `tests/*.py`

| Symbol | Exact `file:line` Mentions |
|---|---|
| `_build_main_panels` | `tests/test_v15_s11e_polish_splash_menu_tooltips.py:L339` (`patch.object(misora.MisoraApp, "_build_main_panels", ...)`) |
| `_update_empty_state_visibility` | `tests/test_v15_s03_all_script_preview_paste.py:L113` (`self.app._update_empty_state_visibility()`) |
| `on_open_color_picker` | `tests/test_s8b2_memory_guards.py:L235` (`self.app.on_open_color_picker()`) |
| `_on_toggle_ngui_ribbon` | `tests/test_p3_s14_toolbar_search_ui.py:L265, L290, L310` (`self.app._on_toggle_ngui_ribbon()`) |
| `_on_toggle_left_panel` | `tests/test_v15_s04_layout_drawer_controls.py:L242` (`self.app._on_toggle_left_panel()`) |
| `_toggle_dock_collapse` | `tests/test_p3_s15_selection_drawer_open.py:L185, L207`; `tests/test_s8b4_ui_polishing.py:L124, L134, L142`; `tests/test_stab_w2_03_t08b1_narrow_reachability.py:L128, L250`; `tests/test_v15_s04_layout_drawer_controls.py:L232, L244` |
| `apply_ngui_wrapper` *(kernel)* | `tests/test_p3_s13_ribbon_shortcuts.py:L135, L137, L163, L166, L189, L191`; `tests/test_phase2_required.py:L357, L370, L376, L383` |
| `_set_ribbon_colors`, `_apply_active_ribbon_color`, `_apply_active_ribbon_gradient`, `_sync_preview_toggle_availability`, `_update_top_header_title`, `_set_left_panel_visible`, `_switch_dock_tab`, `_on_dialogue_preview_configure` | *(0 direct name mentions in `tests/*.py`; covered indirectly via `MisoraApp` startup, `ui/widgets.py` color picker, `_update_views`, and `_on_toggle_left_panel` / `_toggle_dock_collapse`)* |

### 4.4 Recommended Targeted `tests.*` Suites (Isolated Sub-Batches for Windows `MOD-07` Gate)

To stay well below the Windows GDI bitmap allocation ceiling (`Fail to allocate bitmap` observed in monolithic discovery), run via `py -3.12 -B -W error::SyntaxWarning -m unittest ...` in **5 isolated sub-batches**:

1. **Sub-batch 1 — Modular Extraction & Headless Seam Guards:**
   - `tests.test_mod_07_ui_mixins_panels_extract` *(new in `MOD-07`)*
   - `tests.test_mod_06_ui_mixins_chrome_extract`
   - `tests.test_mod_05_ui_dialogs_xuat_extract`
   - `tests.test_mod_04_ui_dialogs_mtl_extract`
   - `tests.test_mod_03_ui_dialogs_common_extract`
   - `tests.test_mod_02_ui_widgets_extract`
   - `tests.test_mod_01_ui_foundation_extract`
2. **Sub-batch 2 — Panel Builder, Empty State, Icons, Tooltips & Layout:**
   - `tests.test_v15_s11e_polish_splash_menu_tooltips`
   - `tests.test_t01_empty_state_overlay`
   - `tests.test_t02_next_tooltip`
   - `tests.test_v15_s04_layout_drawer_controls`
   - `tests.test_s8b4_ui_polishing`
3. **Sub-batch 3 — NGUI Ribbon, Color Picker, Shortcuts & Toolbar:**
   - `tests.test_p3_s13_ribbon_shortcuts`
   - `tests.test_p3_s14_toolbar_search_ui`
   - `tests.test_p3_s15_selection_drawer_open`
   - `tests.test_s8b2_memory_guards`
   - `tests.test_phase2_required`
4. **Sub-batch 4 — Views, Preview, Rulers, Quick Edit & Raw Tabs:**
   - `tests.test_v15_s03_all_script_preview_paste`
   - `tests.test_v15_s11c_quick_edit_unified`
   - `tests.test_p3_s17_pixel_rulers`
   - `tests.test_p3_s18_game_preview`
   - `tests.test_p3_s19_raw_commands_edit`
   - `tests.test_s4_view_model_sync`
5. **Sub-batch 5 — Narrow Reachability, Teardown, Lifecycle & Hygiene:**
   - `tests.test_stab_w2_03_t08b1_narrow_reachability`
   - `tests.test_stab_w0_02_teardown_lifecycle`
   - `tests.test_stab_w0_03_timer_dialog_hygiene`
   - `tests.test_t08a_tooltip_clamping`
   - `tests.test_p3_s23_dead_code_cleanup`

---

## 5. Recommended `MOD-07` Allowlist & Pre-PR Execution Summary

- **Recommended `PanelsMixin` method set (`ui/mixins/panels.py`):**
  - Core builder: `_build_main_panels` (`L3268–L4845`)
  - Presentation & ribbon helpers: `_set_ribbon_colors`, `_apply_active_ribbon_color`, `_apply_active_ribbon_gradient`, `on_open_color_picker`, `_sync_preview_toggle_availability`, `_update_top_header_title`, `_on_toggle_ngui_ribbon`, `_on_dialogue_preview_configure`, `_update_empty_state_visibility`, `_set_left_panel_visible`, `_on_toggle_left_panel`, `_toggle_dock_collapse` *(13 methods total; optional `_switch_dock_tab` / `_hide_dialogue_preview_and_restore_editor` can stay or move cleanly)*
  - **Explicitly excluded (stays in `misora.py`):** `apply_ngui_wrapper`, `_shortcut_wrap`, `_shortcut_undo`, `_shortcut_redo`, `_on_size_dropdown_clicked`
- **Mandatory seam updates to authorize in `MOD-07` scope:**
  1. `tests/test_v15_s11e_polish_splash_menu_tooltips.py:L467–477` — extend icon-name source scan to read `misora.py` + `ui/mixins/panels.py`.
  2. `tests/test_mod_06_ui_mixins_chrome_extract.py:L68` — relax `assertEqual(misora.MisoraApp.__bases__, (ChromeMixin, tk.Tk))` to permit `PanelsMixin` alongside `ChromeMixin` and `tk.Tk`.
- **Files expected in `MOD-07` PR:**
  - `__init__.py`, `ui/mixins/__init__.py`, `ui/mixins/panels.py`, `misora.py`, `tests/test_mod_07_ui_mixins_panels_extract.py`, `tests/test_v15_s11e_polish_splash_menu_tooltips.py`, `tests/test_mod_06_ui_mixins_chrome_extract.py`, `PROJECT_STATE.md`, `CHANGELOG.md` (plus N-4 `docs/architecture/MISORA_SYMBOL_INDEX.md` regeneration in follow-up commit).

---

## 6. Final Hygiene Check (Verified)

| Check | Observed Value | Status |
|---|---|---|
| `pre_pyc_count` | `139` | RECORDED |
| `post_pyc_count` | `139` | PASS (`post_pyc_count == pre_pyc_count`) |
| `git status --short --untracked-files=all` | *(empty)* | PASS (zero modified/untracked files in `D:\Misora-Editor`) |
