# `MOD-06` Pre-PR Blueprint, Seam Inventory & Implementation Plan

**Target Repository:** `D:\Misora-Editor`  
**Baseline:** `main` @ `39d7b128c8680fbae54bff5c9969e93deb7f0a64` (`v1.4.15.24`)  
**Target Scope:** `ui/legacy_seam.py` + `ui/mixins/__init__.py` + `ui/mixins/chrome.py` + `misora.py` (Strangler Fig mixin & re-export) + `tests/test_mod_06_ui_mixins_chrome_extract.py`  
**Date:** 2026-12-04  

---

## 1. Preflight Check (Verified)

| Check | Observed Value | Status |
|---|---|---|
| `git branch --show-current` | `main` | PASS |
| `git rev-parse HEAD` | `39d7b128c8680fbae54bff5c9969e93deb7f0a64` | PASS |
| `git status --short --untracked-files=all` | *(empty)* | PASS |
| `__init__.__version__` | `1.4.15.24` | PASS |
| `pre_pyc_count` | `131` | RECORDED |
| `misora.py` line count | `20,634` (`MisoraApp` spans `L708–L20590`) | PASS |

---

## 2. Exact Candidate Method Inventory in `MisoraApp` (`misora.py`)

### 2.1 Menu & Menu Sync Cluster
| Symbol | Lines | Count | Decorators | Exact Signature | Adjacent / Structural Notes |
|---|---|---|---|---|---|
| `_build_menu` | `L3441–L3856` | 416L | *(none)* | `def _build_menu(self) -> None:` | Prev: `_apply_styles` (`L3079–L3436`); Next: `_build_search_bar` (`L3861–L4033`) |
| `_sync_debug_menu_states` | `L5655–L5661` | 7L | *(none)* | `def _sync_debug_menu_states(self) -> None:` | Prev: `_on_debug_settings_changed` (`L5642–L5653`); Next: `_on_open_debug_log_file` (`L5663–L5673`) |
| `_sync_recent_files_menu` | `L14764–L14783` | 20L | *(none)* | `def _sync_recent_files_menu(self) -> None:` | Prev: `on_clear_search` (`L14751–L14759`); Next: `_clear_recent_files` (`L14785–L14788`) |
| `_clear_recent_files` *(menu-only helper)* | `L14785–L14788` | 4L | *(none)* | `def _clear_recent_files(self) -> None:` | Sole caller is `self.recent_menu` `"Clear Recent Files"` command (`L14782`). Next: `on_open_file` (`L14790–L14826`) |
| `_sync_edit_menu_states` | `L16573–L16586` | 14L | *(none)* | `def _sync_edit_menu_states(self) -> None:` | Prev: `_apply_delta` (`L16220–L16571`, undo kernel); Next: `_switch_dock_tab` (`L16591–L16608`) |
| `_sync_external_editor_menu` | `L17342–L17350` | 9L | *(none)* | `def _sync_external_editor_menu(self) -> None:` | Prev: `_copy_to_clipboard` (`L17337–L17340`); Next: `on_set_external_editor` (`L17352–L17361`) |
| `_show_file_context_menu` *(left-dock file context menu — keep out of `MOD-06` or move only with dock)* | `L17251–L17303` | 53L | *(none)* | `def _show_file_context_menu(self, event: tk.Event, target_path: Path) -> None:` | Prev: `_on_opened_files_right_click` (`L17242–L17249`); Next: `_open_containing_folder` (`L17305–L17313`). Note: `tests/test_v15_s11b_scanner_save_preview.py:L390` patches `misora.tk.Menu` around this method; recommend leaving `_show_file_context_menu` with the dock/file-ops cluster rather than `MOD-06` chrome. |

> **Other `_sync_*` methods in `MisoraApp`:** AST scan of all `MisoraApp` methods confirmed **no other `_sync_*menu*` methods exist**. Remaining `_sync_*` methods belong to view/editor/dock/XUAT/bundle kernels (`_sync_continuous_gutter_scroll`, `_sync_preview_toggle_availability`, `_sync_gd_scroll_bounds`, `_sync_raw_edit_buttons`, `_sync_header_controls_for_card`, `_sync_clean_view_to_current_box`, `_sync_modified_uids_from_indices`, `_sync_as_active_highlight`, `_sync_continuous_box_from_widget`, `_resync_box_indices_from_uids`, `_sync_modified_boxes_to_xuat`, `_sync_scope_widgets`, `_sync_open_bundle_after_disk_restore`, `_sync_open_text_after_disk_restore`).

### 2.2 Search Bar UI Cluster
| Symbol | Lines | Count | Decorators | Exact Signature | Adjacent / Structural Notes |
|---|---|---|---|---|---|
| `_build_search_bar` | `L3861–L4033` | 173L | *(none)* | `def _build_search_bar(self) -> None:` | Prev: `_build_menu` (`L3441–L3856`); Next: `_show_replace_row` (`L4035–L4044`) |
| `_show_replace_row` | `L4035–L4044` | 10L | *(none)* | `def _show_replace_row(self) -> None:` | Prev: `_build_search_bar`; Next: `_hide_replace_row` |
| `_hide_replace_row` | `L4046–L4055` | 10L | *(none)* | `def _hide_replace_row(self) -> None:` | Prev: `_show_replace_row`; Next: `_build_main_panels` (`L4060–L5637`) |
| `_hide_search_bar` *(immediate search-bar UI helper)* | `L14952–L14957` | 6L | *(none)* | `def _hide_search_bar(self) -> None:` | Prev: `on_show_replace` (`L14942–L14950`); Next: `_apply_compiled_replacement` (`L14959–L15004`). Callers: `L3908`, `L3919`, `L3945` inside `_build_search_bar` |
| `_ReplaceRowProxy` *(module-level class)* | `L521–L547` | 27L | *(none)* | `class _ReplaceRowProxy:` (`__init__(self, app: Any) -> None`) | Callers in active repo: **only** `misora.py:L3956` (`self.row_replace = _ReplaceRowProxy(self)`) and `misora.py:L1550` (`type(val).__name__ in ("_ProgressTaskManager", "_ReplaceRowProxy")`). Zero callers in `tests/*.py`. **Plan:** Move `_ReplaceRowProxy` into `ui/mixins/chrome.py` and re-export `_ReplaceRowProxy` in `misora.py` (same pattern as `_ProgressTaskManager` in `MOD-02`). |

### 2.3 Status Bar & Toast Notification Cluster
| Symbol | Lines | Count | Decorators | Exact Signature | Adjacent / Structural Notes |
|---|---|---|---|---|---|
| `set_status` | `L2283–L2312` | 30L | *(none)* | `def set_status(self, message: str, is_error: bool = False, timeout_ms: Optional[int] = None) -> None:` | Prev: `_apply_theme_and_fonts_live` (`L1918–L2281`); Next: `_reset_status` |
| `_reset_status` | `L2314–L2325` | 12L | *(none)* | `def _reset_status(self) -> None:` | Prev: `set_status`; Next: `show_toast` |
| `show_toast` | `L2327–L2364` | 38L | *(none)* | `def show_toast(self, message: str, duration_ms: int = 2200, is_accent: bool = True, is_error: bool = False, status_bar: bool = True) -> None:` | Prev: `_reset_status`; Next: `_display_toast` |
| `_display_toast` | `L2366–L2421` | 56L | *(none)* | `def _display_toast(self, message: str, duration_ms: int, is_accent: bool, is_error: bool) -> None:` | Prev: `show_toast`; Next: `_dismiss_toast` |
| `_dismiss_toast` | `L2423–L2444` | 22L | *(none)* | `def _dismiss_toast(self) -> None:` | Prev: `_display_toast`; Next: `_sweep_cstyle_tags` (`L2446–L2452`) |
| `_build_status_bar` | `L7809–L7849` | 41L | *(none)* | `def _build_status_bar(self) -> None:` | Prev: `_on_toggle_continuous_view` (`L7749–L7804`); Next: `_get_active_text_widget` (`L7851–L7880`) |

### 2.4 Nesting & Kernel Adjacency Check
None of the candidate methods are nested inside another method. Four boundary pairs sit directly adjacent to kernel methods that **must remain** in `misora.py`:
1. `_dismiss_toast` (`L2423–L2444`) precedes `_sweep_cstyle_tags` (`L2446–L2452`, editor rich-tag kernel).
2. `_hide_replace_row` (`L4046–L4055`) precedes `_build_main_panels` (`L4060–L5637`).
3. `_hide_search_bar` (`L14952–L14957`) precedes `_apply_compiled_replacement` (`L14959–L15004`, search/replace kernel).
4. `_sync_edit_menu_states` (`L16573–L16586`) follows `_apply_delta` (`L16220–L16571`, undo kernel).

---

## 3. Exhaustive Free-Global, Import & State Dependency Map

### 3.1 Module-Level Globals / Imports Referenced Inside Candidate Methods
| Symbol | Used In | Current Definition / Import in `misora.py` | Canonical Origin Module | Resolution Strategy in `ui/mixins/chrome.py` |
|---|---|---|---|---|
| `tk` | `_build_menu`, `_sync_recent_files_menu`, `_build_search_bar`, `_build_status_bar`, `_display_toast` | `L28`: `import tkinter as tk` | stdlib `tkinter` | Direct import (`import tkinter as tk`) |
| `ttk` | `_build_search_bar`, `_build_status_bar` | `L34`: `from tkinter import ..., ttk` | stdlib `tkinter.ttk` | Direct import (`from tkinter import ttk`) |
| `Optional` | `set_status` | `L35`: `from typing import ..., Optional, ...` | stdlib `typing` | Direct import (`from typing import Optional`) |
| `Path` | `_sync_recent_files_menu` | `L33`: `from pathlib import Path` | stdlib `pathlib` | Direct import (`from pathlib import Path`) |
| `THEME_PRESETS` | `_build_menu` | `L63`: `from ui.theme_utils import THEME_PRESETS` | `ui/theme_utils.py:L9` | `resolve_legacy_symbol("THEME_PRESETS", THEME_PRESETS)` |
| `best_contrast_fg` | `_build_menu`, `_display_toast` | `L68`: `from ui.theme_utils import best_contrast_fg` | `ui/theme_utils.py:L98` | `resolve_legacy_callable("best_contrast_fg", best_contrast_fg)` |
| `create_tooltip` | `_build_search_bar`, `_build_status_bar` | `L74`: `from ui.widgets import create_tooltip` | `ui/widgets.py` | `resolve_legacy_callable("create_tooltip", create_tooltip)` |
| `ALWAYS_ON_CATEGORY` | `_build_menu` | `L91` / `L131`: `from core import ALWAYS_ON_CATEGORY` | `core/logger.py:L36` | `resolve_legacy_symbol("ALWAYS_ON_CATEGORY", ALWAYS_ON_CATEGORY)` |
| `LOG_CATEGORIES` | `_build_menu` | `L91` / `L131`: `from core import LOG_CATEGORIES` | `core/logger.py:L27` | `resolve_legacy_symbol("LOG_CATEGORIES", LOG_CATEGORIES)` |
| `LOG_LEVELS` | `_build_menu` | `L91` / `L131`: `from core import LOG_LEVELS` | `core/logger.py:L20` | `resolve_legacy_symbol("LOG_LEVELS", LOG_LEVELS)` |
| `DEBUG_LOG_PATH` | `_sync_debug_menu_states` | `L200`: `DEBUG_LOG_PATH = SCRIPT_DIR / "misora_debug.log"` | `misora.py:L200` (not in `core/`) | **REQUIRED:** `resolve_legacy_symbol("DEBUG_LOG_PATH", _DEFAULT_DEBUG_LOG_PATH)` where `_DEFAULT_DEBUG_LOG_PATH = Path(__file__).resolve().parents[2] / "misora_debug.log"` |
| `_ReplaceRowProxy` | `_build_search_bar` | `L521`: `class _ReplaceRowProxy:` | `ui/mixins/chrome.py` (re-exported by `misora.py`) | `resolve_legacy_symbol("_ReplaceRowProxy", _ReplaceRowProxy)` |

*(Note: `THEME`, `messagebox`, `get_icon`, `_load_app_version`, and `SUPPORT_URL` are not referenced as module globals inside these candidate methods; `self.theme` and `self.get_icon(...)` are used instead.)*

### 3.2 `self.<attr>` State, Tk Variables, Timers & `self.<method>()` Callbacks

#### Tk Variables Created (16 total — All Pass `master=self` and Appear in `_TK_VAR_ATTRS`)
- `_build_menu`: `var_continuous_view` (`L3446`), `var_preview_compiled` (`L3447`), `var_show_ngui_ribbon` (`L3448`), `var_show_left_panel` (`L3449`), `var_show_line_numbers` (`L3551`), `var_show_column_ruler` (`L3558`).
- `_build_search_bar`: `search_var` (`L3890`), `replace_var` (`L3929`), `var_case` (`L3963`), `var_regex` (`L3964`), `var_ignore_ws` (`L3965`), `var_inc_bundles` (`L3966`), `var_inc_text` (`L3967`), `scope_var` (`L3984`), `folder_path_var` (`L4014`).
- `_build_status_bar`: `var_sync_xuat` (`L7830`).

All 16 attribute names are listed in `MisoraApp._TK_VAR_ATTRS` (`misora.py:L1304–L1315`).

#### Timer Attributes vs `_teardown_app_resources()` (`misora.py:L1317–L1473`)
- Zero `after_idle()` calls exist in any candidate method.
- `_status_after_id`: written/cancelled in `set_status` (`L2293`, `L2310`) and `_reset_status` (`L2317`); swept in `_teardown_app_resources` (`L1365`).
- `_toast_after_id`: written/cancelled in `show_toast` (`L2349`, `L2352`), `_display_toast` (`L2414`, `L2419`), `_dismiss_toast` (`L2428`); swept in `_teardown_app_resources` (`L1364`).
- Toast widget/queue state (`_toast_queue`, `_toast_widget`, `_toast_active`): initialized in `MisoraApp.__init__` (`L885–L890`), mutated in `show_toast` / `_display_toast` / `_dismiss_toast`, and cleared/destroyed in `_teardown_app_resources` (`L1406–L1414`).

#### All `self.<attr>` Written & Read
- **Written (`self.<attr> = ...`):**
  - `_build_menu`: `_all_menus`, `_ext_editor_menu`, `_idx_clear_log`, `_idx_open_log`, `_idx_view_preview`, `debug_menu`, `debug_safety_menu`, `edit_menu`, `file_menu`, `mtl_engines_menu`, `recent_menu`, `tools_menu`, `translator_menu`, `var_continuous_view`, `var_preview_compiled`, `var_show_column_ruler`, `var_show_left_panel`, `var_show_line_numbers`, `var_show_ngui_ribbon`, `view_menu`.
  - `_build_search_bar`: `_replace_row_visible`, `_search_bar_visible`, `btn_browse_search_folder`, `btn_cancel`, `btn_close_search`, `btn_find`, `btn_replace`, `btn_replace_all`, `cb_bdl`, `cb_case`, `cb_rx`, `cb_txt`, `cb_ws`, `folder_path_entry`, `folder_path_var`, `ico_cancel`, `ico_close`, `ico_find`, `ico_replace`, `ico_replace_all`, `lbl_find`, `lbl_replace`, `rb_cur`, `rb_folder`, `rb_proj`, `replace_entry`, `replace_spacer`, `replace_var`, `row_replace`, `scope_var`, `search_entry`, `search_frame`, `search_grid`, `search_var`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`.
  - `_show_replace_row` / `_hide_replace_row`: `_replace_row_visible`.
  - `_hide_search_bar`: `_search_bar_visible`.
  - `_clear_recent_files`: `recent_files`.
  - `_build_status_bar`: `btn_revert`, `btn_save`, `cb_sync_xuat`, `ico_revert`, `ico_save`, `lbl_status`, `progress_bar`, `status_progress_bar`, `var_sync_xuat`.
  - `set_status` / `_reset_status`: `_status_after_id`.
  - `show_toast` / `_display_toast` / `_dismiss_toast`: `_toast_active`, `_toast_after_id`, `_toast_widget`.
- **Non-call `self.<attr>` Reads:**
  - Menu cluster: `_MTL_DRAWER_ENGINE_ORDER`, `_all_menus`, `_ext_editor_menu`, `_idx_clear_log`, `_idx_open_log`, `_mtl_drawer_engine_vars`, `current_file_path`, `debug_menu`, `debug_safety_menu`, `edit_menu`, `external_editor_path`, `mtl_engines_menu`, `recent_files`, `recent_menu`, `show_column_ruler`, `show_line_numbers`, `theme`, `undo_journal`, `var_continuous_view`, `var_log_categories`, `var_log_level`, `var_log_to_file`, `var_preview_compiled`, `var_show_column_ruler`, `var_show_left_panel`, `var_show_line_numbers`, `var_show_ngui_ribbon`, `var_xuat_safety_backup`, plus Tk `command=` references to `MisoraApp` action/toggle methods.
  - Search bar cluster: `btn_browse_search_folder`, `btn_cancel`, `btn_close_search`, `btn_find`, `btn_replace`, `btn_replace_all`, `cb_bdl`, `cb_case`, `cb_rx`, `cb_txt`, `cb_ws`, `folder_path_entry`, `folder_path_var`, `ico_cancel`, `ico_close`, `ico_find`, `ico_replace`, `ico_replace_all`, `lbl_find`, `lbl_replace`, `on_browse_scope_path`, `on_cancel_search`, `on_replace_all`, `rb_cur`, `rb_folder`, `rb_proj`, `replace_entry`, `replace_spacer`, `replace_var`, `scope_var`, `search_entry`, `search_frame`, `search_grid`, `search_var`, `theme`, `txt_continuous`, `txt_dialogue`, `var_case`, `var_continuous_view`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`.
  - Status / Toast cluster: `_default_status_text`, `_reset_status`, `_status_after_id`, `_toast_active`, `_toast_after_id`, `_toast_queue`, `_toast_widget`, `btn_revert`, `btn_save`, `cb_sync_xuat`, `ico_revert`, `ico_save`, `lbl_status`, `on_revert_box`, `on_save`, `status_progress_bar`, `theme`, `var_sync_xuat`.

#### `self.<method>()` Calls Back into `MisoraApp`
- `_build_menu`: `self.config(menu=menubar)`, `self._sync_external_editor_menu()`, and lambda callbacks to `self.on_save_project(save_as=True)`, `self.apply_ngui_wrapper(...)`, `self._toggle_side_drawer(...)`, `self._adjust_dialogue_font_size(...)`, `self._apply_theme_preset(...)`, `self._on_mtl_drawer_engine_toggled(...)`.
- `_sync_recent_files_menu`: lambda `self.open_file(p)`.
- `_clear_recent_files`: `self._save_user_prefs(silent=True)`, `self.show_toast(...)`.
- `_build_search_bar`: `self._tag_role(...)`, `self.get_icon(...)`, `self._hide_replace_row()`, `self._sync_scope_widgets()`, and bind/trace lambdas to `self.on_start_search()`, `self._hide_search_bar()`, `self.on_replace_next()`, `self._on_folder_path_var_trace()`, `self._save_user_prefs(silent=True)`.
- `_build_status_bar`: `self._tag_role(...)`, `self.get_icon(...)`.
- `set_status` / `show_toast` / `_display_toast` / `_dismiss_toast`: `self.after(...)`, `self.after_cancel(...)`, `self.set_status(...)`, `self._display_toast(...)`, `self._dismiss_toast()`.

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

### 4.1 Candidate Method Mentions Across All 88 `tests/*.py` Files
- `set_status`, `show_toast`, `_dismiss_toast`:
  - `tests/test_s8b1_notification_manager.py:L77–L214` (24 hits: tests `set_status`, `show_toast`, `_dismiss_toast`, `_toast_widget`, `_toast_queue`, `_toast_after_id`, `_status_after_id`, `lbl_status` directly)
  - `tests/test_stab_w1_02_singlefile_replace_undo.py:L148–L428` (`_dismiss_toast`, `patch.object(app, "set_status", wraps=...)`)
  - `tests/test_stab_w1_03_speaker_paste_undo.py:L135–L306` (`_dismiss_toast`, `patch.object(app, "show_toast", wraps=...)`)
  - `tests/test_stab_w2_03_t08b1_narrow_reachability.py:L203–L285` (`app.set_status`, `action_bar` packing/reachability assertions)
  - `tests/test_v15_s05_speaker_console_about.py:L140, L215` (`patch.object(self.app, "show_toast", wraps=...)`)
  - `tests/test_v15_s09_core_fixes_54d.py:L114–L258` (`patch.object(self.app, "show_toast", wraps=...)`)
  - Stub/mock assignments in `test_p3_s09`, `test_phase5`, `test_s4`, `test_s5`, `test_s9c`, `test_stab_w1_04`, `test_stab_w1_08`, `test_stab_w1_09`, `test_stab_w1_10`, `test_stab_w1_11`, `test_stab_w2_04`, `test_v15_s11b`.
- `_sync_edit_menu_states`:
  - `tests/test_s7_undo_speaker_safety.py:L266` (`self.app._sync_edit_menu_states()`)
  - `tests/test_stab_w1_08_state_undo_lifecycle_safety.py:L108` (`app._sync_edit_menu_states = MagicMock()`)
- `_show_file_context_menu`:
  - `tests/test_v15_s11b_scanner_save_preview.py:L390–L391` (`with patch.object(misora.tk, "Menu", SpyMenu): self.app._show_file_context_menu(...)`)

### 4.2 `mock.patch` / `patch.object` Targeting `misora.<symbol>` Used Inside Candidate Methods
- Zero existing tests patch `misora.THEME_PRESETS`, `misora.best_contrast_fg`, `misora.create_tooltip`, `misora.ALWAYS_ON_CATEGORY`, `misora.LOG_CATEGORIES`, `misora.LOG_LEVELS`, `misora.DEBUG_LOG_PATH`, `misora._ReplaceRowProxy`, `misora.Path`, or `misora.ttk`.
- One test (`tests/test_v15_s11b_scanner_save_preview.py:L390`) patches `misora.tk.Menu` for `_show_file_context_menu`.
- `DEBUG_LOG_PATH` is defined on `misora.py:L200` and MUST use `resolve_legacy_symbol("DEBUG_LOG_PATH", ...)` in `ui/mixins/chrome.py`.

### 4.3 `ast.parse` / `inspect.getsource` / `misora.py` Source Scans
Zero existing tests read `misora.py` or use `inspect.getsource` looking for any of the `MOD-06` candidate methods or their inner widgets/strings. The source-scanning tests in `tests/` (`test_p3_s11:L100–L135`, `test_p3_s20:L232–L233`, `test_s8a:L38–L50`, `test_s8b4:L70–L80`, `test_stab_w2_02:L173`, `test_stab_w2_03:L309–L327`, `test_v15_s03:L384–L387`, `test_v15_s08:L390–L400`, `test_v15_s11e:L467–L477`) inspect other classes/methods or box-action icons only.

---

## 5. Existing Dynamic Seam Helper Audit (`ui/**`)

| File | Existing Seam Helper / Pattern | Scope Decision for `MOD-06` |
|---|---|---|
| `ui/geometry.py` | None (uses injected `work_area_fn`) | **Do NOT touch** |
| `ui/theme_utils.py` | None (pure palette/WCAG math) | **Do NOT touch** |
| `ui/widgets.py` | `_resolve_work_area` (`L62–L69`), inline `sys.modules.get("misora")` in `NguiColorPickerPopup._on_close` (`L794–L796`) | **Do NOT touch** |
| `ui/dialogs/common.py` | `_resolve_show_paypal_button()` (`L37–L40`) | **Do NOT touch** |
| `ui/dialogs/mtl.py` | `_resolve_legacy_callable(name, fallback)` (`L31–L35`), `_resolve_norm_meta_path_key` (`L107–L121`) | **Do NOT touch** |
| `ui/dialogs/xuat.py` | `_resolve_legacy_symbol(name, fallback)` (`L53–L57`), `_resolve_legacy_callable(name, fallback)` (`L60–L63`) | **Do NOT touch** (`ui/legacy_seam.py` mirrors this exact contract) |

---

## 6. `MOD-06` Implementation Plan

### 6.1 Authorized File Scope
1. **New:** `ui/legacy_seam.py`
2. **New:** `ui/mixins/__init__.py`
3. **New:** `ui/mixins/chrome.py`
4. **Modified:** `misora.py` (inherit `ChromeMixin` in `MisoraApp`, import & re-export `_ReplaceRowProxy`, remove extracted chrome methods)
5. **New:** `tests/test_mod_06_ui_mixins_chrome_extract.py`
6. **Modified (version/docs/index):** `__init__.py` (`1.4.15.24` -> `1.4.15.25`), `PROJECT_STATE.md`, `CHANGELOG.md`, and follow-up N-4 `docs/architecture/MISORA_SYMBOL_INDEX.md` (via `tools/generate_symbol_index.py`).

*(Strictly do NOT touch `ui/geometry.py`, `ui/theme_utils.py`, `ui/widgets.py`, or `ui/dialogs/*.py` in `MOD-06`.)*

### 6.2 Step-by-Step Implementation Changes

#### Step 1: Create `ui/legacy_seam.py`
Provide the shared non-importing `sys.modules.get("misora")` seam helpers for `MOD-06+`:
- `resolve_legacy_symbol(name: str, fallback: Any) -> Any`: reads `sys.modules.get("misora")`, returns `getattr(misora_mod, name, None)` if `misora_mod is not None` and candidate is not `None`, else `fallback`.
- `resolve_legacy_callable(name: str, fallback: Callable[..., Any]) -> Callable[..., Any]`: delegates to `resolve_legacy_symbol(name, fallback)` and returns `candidate if callable(candidate) else fallback`.
- Must NEVER `import misora`, so importing `ui.legacy_seam` standalone leaves `"misora" not in sys.modules`.

#### Step 2: Create `ui/mixins/__init__.py` and `ui/mixins/chrome.py`
- `ui/mixins/__init__.py`: export `ChromeMixin` and `_ReplaceRowProxy` via `__all__`.
- `ui/mixins/chrome.py`:
  - Import only from stdlib (`pathlib.Path`, `tkinter as tk`, `tkinter.ttk`, `typing`), `core.logger` (`ALWAYS_ON_CATEGORY`, `LOG_CATEGORIES`, `LOG_LEVELS`), `ui.legacy_seam` (`resolve_legacy_callable`, `resolve_legacy_symbol`), `ui.theme_utils` (`THEME_PRESETS`, `best_contrast_fg`), and `ui.widgets` (`create_tooltip`).
  - Define `_DEFAULT_DEBUG_LOG_PATH = Path(__file__).resolve().parents[2] / "misora_debug.log"`.
  - Move `class _ReplaceRowProxy` verbatim (`L521–L547`).
  - Define `class ChromeMixin:` containing the exact 16 methods moved verbatim from `MisoraApp`:
    1. `set_status` (`L2283–L2312`)
    2. `_reset_status` (`L2314–L2325`)
    3. `show_toast` (`L2327–L2364`)
    4. `_display_toast` (`L2366–L2421`)
    5. `_dismiss_toast` (`L2423–L2444`)
    6. `_build_menu` (`L3441–L3856`) — resolves `THEME_PRESETS`, `best_contrast_fg`, `ALWAYS_ON_CATEGORY`, `LOG_CATEGORIES`, `LOG_LEVELS` via `ui.legacy_seam`.
    7. `_build_search_bar` (`L3861–L4033`) — resolves `create_tooltip` and `_ReplaceRowProxy` via `ui.legacy_seam`.
    8. `_show_replace_row` (`L4035–L4044`)
    9. `_hide_replace_row` (`L4046–L4055`)
    10. `_sync_debug_menu_states` (`L5655–L5661`) — resolves `DEBUG_LOG_PATH` via `resolve_legacy_symbol("DEBUG_LOG_PATH", _DEFAULT_DEBUG_LOG_PATH)`.
    11. `_build_status_bar` (`L7809–L7849`) — resolves `create_tooltip` via `ui.legacy_seam`.
    12. `_sync_recent_files_menu` (`L14764–L14783`)
    13. `_clear_recent_files` (`L14785–L14788`)
    14. `_hide_search_bar` (`L14952–L14957`)
    15. `_sync_edit_menu_states` (`L16573–L16586`)
    16. `_sync_external_editor_menu` (`L17342–L17350`)
  - Keep `_show_file_context_menu` (`L17251–L17303`) in `misora.py` for the future dock/file-context extraction PR so `misora.tk.Menu` patching and dock neighbors stay cleanly grouped.

#### Step 3: Wire Strangler Fig Facade in `misora.py`
- Import `ChromeMixin` and `_ReplaceRowProxy` from `ui.mixins.chrome` (keeping `_ReplaceRowProxy` re-exported at module scope in `misora.py` so `getattr(misora, "_ReplaceRowProxy")` preserves object identity and `type(val).__name__ == "_ReplaceRowProxy"` in `L1550` continues matching).
- Change `class MisoraApp(tk.Tk):` -> `class MisoraApp(ChromeMixin, tk.Tk):` (preserving MRO so `MisoraApp` inherits all 16 chrome methods while `tk.Tk` remains in base chain).
- Remove the extracted `_ReplaceRowProxy` definition and the 16 moved method definitions from `misora.py`, leaving `MisoraApp.__init__`, `_TK_VAR_ATTRS`, `_teardown_app_resources`, and all kernel methods (`_apply_delta`, `_apply_compiled_replacement`, `_build_main_panels`, `_sweep_cstyle_tags`, `_show_file_context_menu`) untouched.

#### Step 4: Add `tests/test_mod_06_ui_mixins_chrome_extract.py`
Following `tests/test_mod_01..05` conventions:
1. `test_01_standalone_imports_do_not_import_misora`: isolated `py -3.12 -B` subprocess importing `ui.legacy_seam`, `ui.mixins`, `ui.mixins.chrome` and asserting `"misora" not in sys.modules`.
2. `test_02_misora_reexports_and_mro_preserve_identity`: assert `issubclass(misora.MisoraApp, ChromeMixin)`, `misora._ReplaceRowProxy is chrome._ReplaceRowProxy`, and every extracted method resolves cleanly on `misora.MisoraApp`.
3. `test_03_legacy_seam_resolves_mocked_misora_symbols`: test `resolve_legacy_symbol` / `resolve_legacy_callable` with `sys.modules["misora"]` present, absent (`None`), and patched (`DEBUG_LOG_PATH`, `best_contrast_fg`, `create_tooltip`, `THEME_PRESETS`).
4. `test_04_tk_vars_master_and_teardown_parity`: AST-verify all `tk.*Var` calls in `ui/mixins/chrome.py` pass `master=self` and all variable names exist in `MisoraApp._TK_VAR_ATTRS`.
5. `test_05_symbol_indexer_recursively_includes_ui_legacy_seam_and_mixins`: verify `tools.generate_symbol_index.indexed_paths` includes `ui/legacy_seam.py`, `ui/mixins/__init__.py`, and `ui/mixins/chrome.py`.

#### Step 5: Verification & Gate Plan (Windows Python 3.12)
Run all checks with `py -3.12 -B -W error::SyntaxWarning` (recording `pre_pyc_count == post_pyc_count`):
1. BOM-safe `compile()` check across `__init__.py`, `misora.py`, `ui/legacy_seam.py`, `ui/mixins/__init__.py`, `ui/mixins/chrome.py`, and `tests/test_mod_06_ui_mixins_chrome_extract.py`.
2. Targeted `MOD-06` + chrome gate:
   - Batch A (new & seam parity): `tests.test_mod_06_ui_mixins_chrome_extract` + `tests.test_mod_01_ui_foundation_extract` .. `tests.test_mod_05_ui_dialogs_xuat_extract`
   - Batch B (menus, tooltips & search bar): `tests.test_v15_s11e_polish_splash_menu_tooltips`, `tests.test_v15_s04_layout_drawer_controls`, `tests.test_v15_s06_tools_word_wrap`, `tests.test_v15_s09_core_fixes_54d`, `tests.test_v15_s11b_scanner_save_preview`, `tests.test_s7_undo_speaker_safety`, `tests.test_p3_s22_import_xuat`, `tests.test_phase4_import_export_preview`, `tests.test_p3_s14_toolbar_search_ui`, `tests.test_phase5_mtl_security_preview`, `tests.test_s8b4_ui_polishing`, `tests.test_t02_next_tooltip`, `tests.test_t08a_tooltip_clamping`
   - Batch C (status bar, toasts, teardown, timers & hygiene): `tests.test_s8b1_notification_manager`, `tests.test_stab_w2_03_t08b1_narrow_reachability`, `tests.test_v15_s11_xuat_archiving_progress`, `tests.test_v15_s05_speaker_console_about`, `tests.test_stab_w0_02_teardown_lifecycle`, `tests.test_stab_w0_03_timer_dialog_hygiene`, `tests.test_s8b2_memory_guards`, `tests.test_p3_s02_hygiene`, `tests.test_p3_s23_dead_code_cleanup`
3. Full `unittest discover -s tests` discovery count check.
4. Bump `__init__.py` `__version__` to `1.4.15.25`, update `PROJECT_STATE.md` and `CHANGELOG.md`, and regenerate/verify `docs/architecture/MISORA_SYMBOL_INDEX.md` (`python tools/generate_symbol_index.py --check`).
