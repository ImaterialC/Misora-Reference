# MOD-09 Pre-PR Blueprint & Seam Inventory (`SpeakerAutocompleteMixin`)

**Repository:** `D:\Misora-Editor`  
**Branch / HEAD:** `main` @ `75e315032efa8d8b5a5f8a028029826c5bfd3419`  
**Version (`__init__.__version__`):** `1.4.15.27`  
**Target Module:** `ui/mixins/speaker_autocomplete.py` (`SpeakerAutocompleteMixin`)  
**Mode:** Strictly Read-Only Audit (zero files created, edited, deleted, committed, or pushed inside `D:\Misora-Editor`)

---

## 1. Preflight Check

| Metric | Observed Value | Status |
|---|---|---|
| `git rev-parse --abbrev-ref HEAD` | `main` | Verified |
| `git rev-parse HEAD` | `75e315032efa8d8b5a5f8a028029826c5bfd3419` | Verified |
| `git status --short --untracked-files=all` | *(empty)* | Clean |
| `__init__.__version__` | `"1.4.15.27"` | Verified |
| `pre_pyc_count` | `145` | Recorded |
| `misora.py` line count | `17,189` | Verified |
| `MisoraApp.__bases__` | `(ChromeMixin, PanelsMixin, SideDrawerMixin, tk.Tk)` | Verified |

---

## 2. Exact Candidate Method Inventory in `MisoraApp` (`misora.py`)

### 2.1 Contiguous Speaker Cluster (`MisoraApp` body indices `50..74`, `L3160–3631`) & Immediate Neighbors

Immediate preceding neighbors:
- `[48] _on_open_debug_log_file(self) -> None` — `L3140–3150` (`11` lines), decorators: `[]` *(stays in `MisoraApp` / `ChromeMixin`)*
- `[49] _on_clear_debug_log_file(self) -> None` — `L3152–3155` (`4` lines), decorators: `[]` *(stays in `MisoraApp`)*

Immediate following neighbors:
- `[75] _is_widget_packed(w: tk.Widget) -> bool` — `L3637–3641` (`5` lines), decorators: `['@staticmethod']` *(stays in `MisoraApp`)*
- `[76] _on_toggle_line_numbers(self) -> None` — `L3643–3694` (`52` lines), decorators: `[]` *(stays in `MisoraApp`)*

Complete contiguous region `[50..74]` (`25` methods, `448` total lines across method defs):

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Disposition |
|---:|---|---|---:|---|---|
| 50 | `_on_speaker_dropdown_clicked(self) -> None` | `L3160–3208` | 49 | `[]` | **EXTRACT** (Speaker Jump Menu) |
| 51 | `_jump_to_speaker(self, speaker_name: str) -> Optional[int]` | `L3210–3244` | 35 | `[]` | **EXTRACT** (Speaker Jump Navigation) |
| 52 | `_is_widget_in_speaker_popup(self, widget: Optional[tk.Misc]) -> bool` | `L3246–3261` | 16 | `[]` | **EXTRACT** (Autocomplete Popup) |
| 53 | `_is_speaker_popup_open(self) -> bool` | `L3263–3270` | 8 | `[]` | **EXTRACT** (Autocomplete Popup) |
| 54 | `_get_speaker_autocomplete_candidates(self, filter_text: str) -> List[Tuple[str, str]]` | `L3272–3298` | 27 | `[]` | **EXTRACT** (Autocomplete Candidates) |
| 55 | `_open_speaker_autocomplete(self) -> None` | `L3300–3348` | 49 | `[]` | **EXTRACT** (Autocomplete Popup Build/Open) |
| 56 | `_get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]` | `L3350–3360` | 11 | `[]` | **EXCLUDE — BOUNDARY** (Shared window-geometry helper) |
| 57 | `_refresh_speaker_autocomplete(self) -> None` | `L3362–3398` | 37 | `[]` | **EXTRACT** (Autocomplete Populate/Reposition) |
| 58 | `_close_speaker_autocomplete(self) -> None` | `L3400–3419` | 20 | `[]` | **EXTRACT** (Autocomplete Popup Destroy) |
| 59 | `_on_speaker_focus_in(self) -> None` | `L3421–3431` | 11 | `[]` | **EXTRACT** (Entry Focus-In) |
| 60 | `_on_speaker_entry_clicked(self) -> None` | `L3433–3437` | 5 | `[]` | **EXTRACT** (Entry Click) |
| 61 | `_on_speaker_key_release(self, event: Optional[tk.Event]) -> None` | `L3439–3454` | 16 | `[]` | **EXTRACT** (Entry Live Filter) |
| 62 | `_on_speaker_nav_down(self, _event: Optional[tk.Event]=None) -> str` | `L3456–3468` | 13 | `[]` | **EXTRACT** (Listbox Key Nav Down) |
| 63 | `_on_speaker_nav_up(self, _event: Optional[tk.Event]=None) -> str` | `L3470–3482` | 13 | `[]` | **EXTRACT** (Listbox Key Nav Up) |
| 64 | `_on_speaker_enter(self, _event: Optional[tk.Event]=None) -> str` | `L3484–3497` | 14 | `[]` | **EXTRACT** (Entry Return/KP_Enter) |
| 65 | `_on_speaker_escape(self, _event: Optional[tk.Event]=None) -> str` | `L3499–3501` | 3 | `[]` | **EXTRACT** (Popup/Entry Escape) |
| 66 | `_on_speaker_listbox_click(self, event: tk.Event) -> None` | `L3503–3509` | 7 | `[]` | **EXTRACT** (Listbox Click) |
| 67 | `_accept_speaker_autocomplete_selection(self) -> Optional[str]` | `L3511–3530` | 20 | `[]` | **EXTRACT** (Autocomplete Accept) |
| 68 | `_restore_speaker_entry_focus(self) -> None` | `L3532–3550` | 19 | `[]` | **EXTRACT** (Deferred Focus Restoration) |
| 69 | `_on_speaker_focus_out(self, _event: Optional[tk.Event]=None) -> None` | `L3552–3561` | 10 | `[]` | **EXTRACT** (Entry/Listbox Focus-Out) |
| 70 | `_on_speaker_focus_out_deferred(self) -> None` | `L3563–3574` | 12 | `[]` | **EXTRACT** (Deferred Focus-Out Check) |
| 71 | `_on_speaker_virtual_edit(self) -> None` | `L3576–3580` | 5 | `[]` | **EXTRACT** (Entry Cut/Paste Virtual Edit) |
| 72 | `_assign_speaker_to_current_box(self, new_speaker: str) -> None` | `L3582–3586` | 5 | `[]` | **EXCLUDE — BOUNDARY** (Direct speaker mutation helper; zero popup UI) |
| 73 | `_append_speaker_attribute(self, attr_suffix: str) -> None` | `L3588–3593` | 6 | `[]` | **EXCLUDE — BOUNDARY** (Direct speaker mutation helper; zero popup UI) |
| 74 | `_prompt_append_speaker_attribute(self) -> None` | `L3595–3631` | 37 | `[]` | **EXCLUDE — BOUNDARY** (Modal `Toplevel` grab dialog; zero popup UI) |

**Recommended extraction set (`21` methods, `389` lines):** indices `50..55` + `57..71`.  
*(Note: No scattered speaker-autocomplete helpers exist outside `L3160–3580`; all other `MisoraApp` speaker methods are kernel/pin/commit methods audited below.)*

---

### 2.2 Explicit Kernel Boundary Audit

| Method & Signature | Location | Lines | Callers | State Mutations / Behavior | Verdict & Rationale |
|---|---|---:|---|---|---|
| `_get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]` | `L3350–3360` | 11 | `MisoraApp.__init__` (`L853`), `_clamp_window_to_work_area` (`L990`), `_refresh_speaker_autocomplete` (`L3391`), `test_stab_w2_02_t08a_geometry_win64.py` (`L173, 220, 230, 233`) | Pure query delegating to `_get_work_area(...)` with `winfo_screenwidth/height` fallback. | **EXCLUDE.** Used for main-window geometry clamping and inspected via `inspect.getsource(MisoraApp._get_monitor_work_area)` + `mock.patch.object(misora, "_get_work_area")` in `test_stab_w2_02`. Keeping it in `MisoraApp` lets `SpeakerAutocompleteMixin._refresh_speaker_autocomplete` call `self._get_monitor_work_area(raw_x, raw_y)` with zero `_get_work_area` seam needed. |
| `_assign_speaker_to_current_box(self, new_speaker: str) -> None` | `L3582–3586` | 5 | `tests/test_misora_ui_integration.py:697` (0 production callers) | Checks `is_box0_active`, mutates `self.speaker_var.set(new_speaker)`, calls `self._commit_speaker_edit(source="menu")`. | **EXCLUDE.** Direct speaker-assignment helper with zero autocomplete popup logic. |
| `_append_speaker_attribute(self, attr_suffix: str) -> None` | `L3588–3593` | 6 | `_prompt_append_speaker_attribute` (`L3624`) | Reads/sets `self.speaker_var`, calls `self._on_speaker_edited()`, calls `self.show_toast(...)`. | **EXCLUDE.** Speaker-edit helper used only by modal attribute prompt dialog. |
| `_prompt_append_speaker_attribute(self) -> None` | `L3595–3631` | 37 | `tests/test_s8a_dialog_grab_safety.py:164` (0 production callers) | Creates modal `tk.Toplevel(self)` with `grab_set()`, `apply_window_icon(dlg)`, `safe_grab_release(dlg)`, `tk.StringVar(master=dlg, ...)`, `ttk.Button`. | **EXCLUDE.** Modal attribute dialog unrelated to autocomplete; excluding `[72..74]` keeps `apply_window_icon`, `safe_grab_release`, `ttk`, and modal `StringVar(master=dlg)` out of `SpeakerAutocompleteMixin`. |
| `_commit_speaker_edit(self, source: str='keyboard') -> bool` | `L8839–9075` | 237 | `_on_speaker_enter` (`L3496`), `_accept_speaker_autocomplete_selection` (`L3523`), `_on_speaker_focus_out_deferred` (`L3574`), `_on_speaker_virtual_edit` (`L3578`), `_assign_speaker_to_current_box` (`L3586`), `_flush_active_widget` (`L5062`), `_on_speaker_edited` (`L9079`), `_commit_widget_edit` (`L9192`) | Flushes quick edit; enforces Lock-Before-Unpin (`is_box_locked`); deep-copies records/removed/locks/JP map; calls `current_doc.inject_box(...)`; handles merge/AST rollback; records `BoxEditDelta` / `DocumentRecordsDelta`; releases `_is_speaker_pinned`; updates `_modified_boxes`, `_modified_box_uids`, dirty state, views, raw view. | **EXCLUDE (KERNEL).** Core transactional AST/undo/lock invariant owner. `SpeakerAutocompleteMixin` calls `self._commit_speaker_edit(source=...)` cleanly via `self`. |
| `_on_speaker_edited(self) -> None` | `L9077–9079` | 3 | `_append_speaker_attribute` (`L3592`), `test_s2_dirty_contract.py:200`, `test_s7_undo_speaker_safety.py:339` | Delegates directly to `self._commit_speaker_edit()`. | **EXCLUDE (KERNEL).** Thin alias for speaker commit kernel. |
| `_commit_widget_edit(self, widget: Optional[tk.Widget]=None) -> None` | `L9116–9227` | 112 | `_flush_active_widget` (`L5052`), paste/edit commit paths (`L4883`, etc.) | Dispatches `entry_speaker` (`L9191–9193`) to `self._commit_speaker_edit()`, plus box0, `txt_dialogue`, continuous cards, plain text. | **EXCLUDE (KERNEL).** Central widget edit commit router. |
| `_flush_active_widget(self) -> bool` | `L5021–5065` | 45 | Navigation, undo/redo, save, close, rebuild callers | Flushes active text widget via `_commit_widget_edit`; at `L5059–5062` checks `focused == getattr(self, "entry_speaker", None) or self._is_widget_in_speaker_popup(focused)`, closes popup, commits speaker edit with `source="flush"`. | **EXCLUDE (KERNEL).** Central pre-action flush guard; calls into `SpeakerAutocompleteMixin` via `self._is_widget_in_speaker_popup` and `self._close_speaker_autocomplete`. |
| `_reset_speaker_pin(self, notify: bool=False) -> None` | `L6484–6494` | 11 | `open_file` (`L5252`), `_on_toggle_pin_speaker` (`L6499`), `_commit_speaker_edit` (`L8989`), `_reset_editor_to_empty_state` (`L13393`) | Clears `_is_speaker_pinned` and `_pinned_speaker_name`, updates `btn_pin_speaker` styling. | **EXCLUDE (KERNEL).** Pin state kernel. |
| `_on_toggle_pin_speaker(self) -> None` | `L6496–6516` | 21 | `PanelsMixin._build_main_panels` (`ui/mixins/panels.py:534`), tests | Toggles `_is_speaker_pinned`, captures `_pinned_speaker_name`, updates `btn_pin_speaker` styling. | **EXCLUDE (KERNEL).** Pin state kernel. |
| `_navigate_pinned_speaker(self, direction: str) -> None` | `L9373–9409` | 37 | `on_prev_box` (`L9415`), `on_next_box` (`L9440`) | Flushes quick edit, navigates Prev/Next within matching `_pinned_speaker_name` without wrap-around. | **EXCLUDE (KERNEL).** Pin navigation kernel. |
| `withdraw(self) -> None` | `L961–965` | 5 | Tests / root hide calls | Sets `_caller_withdrew = True` post-init, calls `super().withdraw()`. | **EXCLUDE (KERNEL).** Root `tk.Tk` override. (`popup.withdraw()` in `L3317`, `L3416` operates on local `tk.Toplevel`, not `self`.) |
| `deiconify(self) -> None` | `L967–969` | 3 | `__init__` (`L886`, `L947`), tests | Clears `_caller_withdrew = False`, calls `super().deiconify()`. | **EXCLUDE (KERNEL).** Root `tk.Tk` override. (`popup.deiconify()` in `L3395` operates on local `tk.Toplevel`, not `self`.) |
| `_teardown_app_resources(self) -> None` | `L1147–1303` | 157 | `_on_root_destroy` (`L1307`), `destroy` (`L1310`) | Sets `_teardown_done`/`_destroyed`, sweeps `after info`, cancels `_speaker_focus_out_after_id` (`L1196`), calls `self._close_speaker_autocomplete()` (`L1230–1234`), destroys child `Toplevel`s, clears `_TK_VAR_ATTRS`. | **EXCLUDE (KERNEL).** Root lifecycle teardown. |

### 2.3 `super()`, Class-Body Aliases, and MRO / Collision Checks

- **`super()` calls in the 21 candidate methods (and all 25 contiguous methods `50..74`):** `0` (`[]`).
- **Class-body aliases in the speaker cluster:** `0`. *(Existing `MisoraApp` class-body aliases are unrelated: `_prompt_insert_ruby = on_insert_ruby` at `L4397`, `on_copy_script_triple_enter = on_copy_script` at `L6365`, `on_apply_translation_clipboard = on_paste_cross_box` at `L16740`.)*
- **Method name collisions:** `0` collisions across `ChromeMixin`, `PanelsMixin`, `SideDrawerMixin`, `tk.Tk`, `tk.Misc`, and `tk.Wm`.

---

## 3. Exhaustive Free-Global, Import & State Dependency Map

### 3.1 Module-Level Free Globals Referenced in Candidate Methods

For the **recommended 21-method set** (`50..55`, `57..71`):

| Symbol | Canonical Origin in `misora.py` | Reference Locations (Method & Line) | Notes for `ui/mixins/speaker_autocomplete.py` |
|---|---|---|---|
| `tk` | `import tkinter as tk` (`L28`) | `_on_speaker_dropdown_clicked:L3176`, `_is_widget_in_speaker_popup:L3246,3256`, `_open_speaker_autocomplete:L3316,3322`, `_refresh_speaker_autocomplete:L3378,3380`, `_on_speaker_key_release:L3439`, `_on_speaker_nav_down:L3456,3463`, `_on_speaker_nav_up:L3470,3477`, `_on_speaker_enter:L3484`, `_on_speaker_escape:L3499`, `_on_speaker_listbox_click:L3503,3507`, `_on_speaker_focus_out:L3552` | Direct `import tkinter as tk` (matches `chrome.py`, `panels.py`, `side_drawer.py`). |
| `best_contrast_fg` | `from ui.theme_utils import best_contrast_fg` (`L63`) | `_on_speaker_dropdown_clicked:L3175,3182`, `_open_speaker_autocomplete:L3313,3314` | Import fallback from `ui.theme_utils` + dynamic `resolve_legacy_callable("best_contrast_fg", best_contrast_fg)` inside `_on_speaker_dropdown_clicked` and `_open_speaker_autocomplete`. |
| `Dict` | `from typing import Dict` (`L35`) | `_on_speaker_dropdown_clicked:L3169` | With `from __future__ import annotations` (or direct typing import). |
| `List` | `from typing import List` (`L35`) | `_get_speaker_autocomplete_candidates:L3272,3274,3289,3290` | Direct typing import. |
| `Optional` | `from typing import Optional` (`L35`) | `_jump_to_speaker:L3210`, `_is_widget_in_speaker_popup:L3246,3256`, `_on_speaker_key_release:L3439`, `_on_speaker_nav_down:L3456`, `_on_speaker_nav_up:L3470`, `_on_speaker_enter:L3484`, `_on_speaker_escape:L3499`, `_accept_speaker_autocomplete_selection:L3511,3514`, `_on_speaker_focus_out:L3552` | Direct typing import. |
| `Set` | `from typing import Set` (`L35`) | `_get_speaker_autocomplete_candidates:L3275` | Direct typing import. |
| `Tuple` | `from typing import Tuple` (`L35`) | `_get_speaker_autocomplete_candidates:L3272,3274,3289,3290` | Direct typing import. |

Additional free globals **only if** excluded boundary methods `[56]` or `[72..74]` were included (avoided by keeping them in `MisoraApp`):
- `[56] _get_monitor_work_area`: `_get_work_area` (`from ui.geometry import _get_work_area`, `L56`, ref `L3353`).
- `[74] _prompt_append_speaker_attribute`: `apply_window_icon` (`from [misora.]assets.icon import apply_window_icon`, `L82`/`L122`, ref `L3605`), `safe_grab_release` (`from ui.dialogs.common import safe_grab_release`, `L167`, ref `L3618`), `ttk` (`from tkinter import ttk`, `L34`, refs `L3630, L3631`).

*(Zero references to `create_tooltip` or `clamp_popup_to_work_area` exist inside any of the 21 candidate methods.)*

### 3.2 Tk Variables (`tk.*Var`) Created or Referenced

- **Created inside the 21 candidate methods:** **None (`0`)**.
  - *(Note on boundary `[74] _prompt_append_speaker_attribute`: creates a dialog-local `var_attr = tk.StringVar(master=dlg, value="（サマー）")` at `L3608` with `master=dlg`.)*
- **Referenced on `self` inside the 21 candidate methods:**
  - `self.speaker_var` — created in `PanelsMixin._build_main_panels` (`ui/mixins/panels.py:482`: `self.speaker_var = tk.StringVar(master=self)`), **listed** in `MisoraApp._TK_VAR_ATTRS` (`misora.py:1144`), read/written in `_open_speaker_autocomplete:L3346`, `_refresh_speaker_autocomplete:L3371`, `_on_speaker_key_release:L3449`, `_accept_speaker_autocomplete_selection:L3522`.
  - `self.var_continuous_view` — created in `MisoraApp` (not inside candidates), **listed** in `MisoraApp._TK_VAR_ATTRS` (`misora.py:1136`), read in `_jump_to_speaker:L3236`.

### 3.3 `after()` / `after_idle()` / `after_cancel()` & Timer Teardown Parity

| Method | Line | Call | Timer Attribute / Callback |
|---|---:|---|---|
| `_close_speaker_autocomplete` | `L3404` | `self.after_cancel(self._speaker_focus_out_after_id)` | Cancels & clears `self._speaker_focus_out_after_id = None` (`L3407`). |
| `_on_speaker_focus_in` | `L3427` | `self.after_cancel(self._speaker_focus_out_after_id)` | Cancels & clears `self._speaker_focus_out_after_id = None` (`L3430`). |
| `_accept_speaker_autocomplete_selection` | `L3529` | `self.after_idle(self._restore_speaker_entry_focus)` | Unstored idle callback; `_restore_speaker_entry_focus` guards `getattr(self, "_destroyed", False)` (`L3540`) and `entry_speaker.winfo_exists()` (`L3542`). |
| `_on_speaker_focus_out` | `L3558` | `self.after_cancel(self._speaker_focus_out_after_id)` | Cancels prior pending timer before rescheduling. |
| `_on_speaker_focus_out` | `L3561` | `self.after(20, self._on_speaker_focus_out_deferred)` | Stores returned job ID in `self._speaker_focus_out_after_id`. |

**Cross-check with `_teardown_app_resources()` (`misora.py:1147–1303`):**
1. `L1180–1187`: Sweeps all pending Tk `after info` job IDs and cancels them (covers `after_idle` callbacks like `_restore_speaker_entry_focus`).
2. `L1189–1207`: Explicitly iterates `_speaker_focus_out_after_id` (`L1196`), cancels it if non-empty, and resets `self._speaker_focus_out_after_id = None`.
3. `L1230–1234`: Explicitly calls `self._close_speaker_autocomplete()` (cancels `_speaker_focus_out_after_id` again if needed, clears popup refs, withdraws and destroys `_speaker_popup`).
4. `L1254–1277`: Sweeps any remaining `tk.Toplevel` children of `self`.

*(Note: `PanelsMixin._build_main_panels` at `ui/mixins/panels.py:501, 509, 510` also schedules `self.after_idle(self._on_speaker_entry_clicked)` and `self.after_idle(self._on_speaker_virtual_edit)`, both covered by `_destroyed` / `_teardown_app_resources` `after info` sweep.)*

### 3.4 `self.<attr>` State Footprint & Bidirectional Call Graph

- **`self.<attr>` writes (`10` distinct attributes across the 21 methods):**
  `_speaker_ac_initial_text`, `_speaker_ac_user_typed`, `_speaker_focus_out_after_id`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_items`, `_speaker_popup_navigated`, `_suppress_speaker_popup`, `current_box_idx`, `is_box0_active`.
  *(Initialized in `MisoraApp.__init__` at `L771–778`.)*
- **`self.<attr>` reads (`21` distinct non-call attributes across the 21 methods):**
  `_destroyed`, `_on_speaker_escape`, `_on_speaker_focus_out`, `_on_speaker_focus_out_deferred`, `_restore_speaker_entry_focus`, `_speaker_ac_initial_text`, `_speaker_ac_user_typed`, `_speaker_focus_out_after_id`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_items`, `_speaker_popup_navigated`, `_suppress_speaker_popup`, `btn_speaker_dropdown`, `current_box_idx`, `current_doc`, `entry_speaker`, `is_box0_active`, `speaker_var`, `theme`, `var_continuous_view`.
- **Outbound `self.<method>()` callbacks into `MisoraApp` (`5` methods):**
  - `self._commit_speaker_edit(source=...)` (`L3496`, `L3523`, `L3574`, `L3578`)
  - `self._focus_continuous_box(next_idx, move_cursor=True)` (`L3237`)
  - `self._get_monitor_work_area(raw_x, raw_y)` (`L3391`)
  - `self._update_views()` (`L3239`)
  - `self.show_toast(...)` (`L3221`, `L3243`)
- **Inbound callers into `SpeakerAutocompleteMixin`:**
  - From `PanelsMixin._build_main_panels` (`ui/mixins/panels.py:500–510, 517`): binds `_on_speaker_focus_in`, `_on_speaker_entry_clicked`, `_on_speaker_key_release`, `_on_speaker_nav_down`, `_on_speaker_nav_up`, `_on_speaker_enter`, `_on_speaker_escape`, `_on_speaker_focus_out`, `_on_speaker_virtual_edit`, and `command=self._on_speaker_dropdown_clicked`.
  - From `MisoraApp`:
    - `_teardown_app_resources` (`L1230–1232`): `self._close_speaker_autocomplete()`
    - `_flush_active_widget` (`L5060–5061`): `self._is_widget_in_speaker_popup(focused)` and `self._close_speaker_autocomplete()`
    - `on_prev_box` (`L9413`): `self._close_speaker_autocomplete()`
    - `on_next_box` (`L9438`): `self._close_speaker_autocomplete()`
    - State flag resets in `MisoraApp`: `self._speaker_ac_user_typed = False` in `_update_views` (`L5547`), `_sync_header_controls_for_card` (`L6285`, `L6303`), and `_sync_clean_view_to_current_box` (`L6784`).

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

### 4.1 AST / `inspect.getsource` / Source Scans in `tests/*.py`

| Test File & Line | What It Scans / Checks | Impact of Moving 21 Methods to `SpeakerAutocompleteMixin` |
|---|---|---|
| `tests/test_stab_w2_02_t08a_geometry_win64.py:173` | `inspect.getsource(MisoraApp._get_monitor_work_area)` — asserts `"ctypes.windll"` not in source. | **SAFE if `[56] _get_monitor_work_area` stays in `MisoraApp`** (works via MRO even if moved, but lines 217–233 also mock `misora._get_work_area`, so keeping `[56]` in `MisoraApp` is strictly cleaner). |
| `tests/test_s8a_dialog_grab_safety.py:38–50` | `inspect.getsource(cls_or_fn)` on dialog classes (`MTLSettingsDialog`, `AIPromptSettingsDialog`, `TranslatorAssistantDialog`, `BatchTranslateDialog`); `L164` calls `self.app._prompt_append_speaker_attribute()`. | **SAFE.** Neither dialog classes nor `[74]` are moved. |
| `tests/test_mod_06_ui_mixins_chrome_extract.py:68–70, 234–245` | Asserts `ChromeMixin in MisoraApp.__bases__`, `MisoraApp.__bases__[-1] is tk.Tk`, MRO order; AST-parses `misora.py` `_teardown_app_resources`. | **SAFE.** Does NOT assert exact `__bases__` tuple equality; `_teardown_app_resources` remains in `MisoraApp`. |
| `tests/test_mod_07_ui_mixins_panels_extract.py:71–76, 210–277` | Asserts `PanelsMixin in MisoraApp.__bases__`, `MisoraApp.__bases__[-1] is tk.Tk`; AST-scans `PanelsMixin._build_main_panels` for `tk.*Var` (`speaker_var`, `var_dialogue_box_sel`) & `_TK_VAR_ATTRS`; AST-scans `misora.py` `_teardown_app_resources`. | **SAFE.** `speaker_var` stays in `PanelsMixin`; `_teardown_app_resources` stays in `MisoraApp`. |
| `tests/test_mod_08_ui_mixins_side_drawer_extract.py:86–92, 301–372` | Asserts `SideDrawerMixin in MisoraApp.__bases__`, `MisoraApp.__bases__[-1] is tk.Tk`; AST-scans `side_drawer.py` and `misora.py` `_teardown_app_resources`. | **SAFE.** No collision. |
| `tests/test_stab_w2_03_t08b1_narrow_reachability.py:309–327` | AST-parses `misora.py` checking `winfo_ismapped` calls only inside `_redraw_pixel_rulers`. | **SAFE.** Candidate methods have `0` `winfo_ismapped` calls. |
| `tests/test_v15_s08_release_gate_stress.py:390–400` | AST-parses `misora.py` checking `_get_app_version`, `_load_app_version`, `on_about` for hardcoded version literals. | **SAFE.** |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:467–481` | Concatenates `misora.py` + `ui/mixins/panels.py` text checking `get_icon(...)` names. | **SAFE.** Candidate methods have `0` `get_icon` calls. |
| `tests/test_p3_s11_mtl_threading.py:100–138` | `inspect.getsource` / AST fallback on `on_translate_current_box` and MTL dialog methods for `after_idle`. | **SAFE.** Unrelated to speaker autocomplete. |

### 4.2 `mock.patch` / `patch.object` Targets in `tests/*.py`

| Test File & Line | Mock Target | Impact / Seam Consideration |
|---|---|---|
| `tests/test_v15_s09_core_fixes_54d.py:363–366` | `patch.object(self.app, "_get_monitor_work_area", return_value=(-1920, 0, 0, 1080))` + `entry_speaker.winfo_*` | **SAFE.** Calls `self.app._refresh_speaker_autocomplete()` which invokes `self._get_monitor_work_area(...)` on `self.app`, honoring the instance patch. |
| `tests/test_stab_w2_02_t08a_geometry_win64.py:232` | `mock.patch.object(misora, "_get_work_area", side_effect=ctypes.ArgumentError("bad"))` | **SAFE** when `_get_monitor_work_area` stays in `MisoraApp`. |
| `tests/test_t08a_tooltip_clamping.py:54` | `mock.patch.object(misora, "_get_work_area", create=True, return_value=work_area)` | **SAFE** (tests tooltip clamping). |
| `tests/test_stab_w1_08_state_undo_lifecycle_safety.py:116` | `app._reset_speaker_pin = MagicMock()` | **SAFE** (kernel method stays in `MisoraApp`). |
| `tests/test_s4_view_model_sync.py:235` | `app.speaker_var = MagicMock()` | **SAFE**. |
| `tests/test_v15_s05_speaker_console_about.py:140, 215` | `patch.object(self.app, "show_toast", wraps=self.app.show_toast)` | **SAFE** (`_jump_to_speaker` calls `self.show_toast(...)`). |

*(Zero `mock.patch` calls target `misora.best_contrast_fg` or any of the 21 candidate methods on `MisoraApp` directly; still, `SpeakerAutocompleteMixin` should resolve `best_contrast_fg` via `resolve_legacy_callable("best_contrast_fg", best_contrast_fg)` inside method bodies to uphold the `MOD-06..08` legacy-seam contract.)*

### 4.3 Direct References to Candidate Methods & Speaker-Autocomplete Attributes in `tests/*.py`

- **`tests/test_v15_s05_speaker_console_about.py`**:
  - `L134`: `btn_speaker_dropdown._tooltip`
  - `L138–156`: `self.app._jump_to_speaker(...)`
  - `L182–186, 235–238`: `self.app._speaker_popup`, `self.app._speaker_listbox`
  - `L202–203`: `self.app._speaker_popup_navigated = False`, `self.app._on_speaker_enter(None)`
  - `L232, 248`: `self.app._on_speaker_key_release(...)`
  - `L256`: `self.app._accept_speaker_autocomplete_selection()`
- **`tests/test_v15_s09_core_fixes_54d.py`**:
  - `L290`: `self.app._jump_to_speaker("Pecorine")`
  - `L309, 363`: `self.app._get_monitor_work_area` (kept in `MisoraApp`)
  - `L315, 741`: `self.app._close_speaker_autocomplete()`
  - `L338, 390, 683, 734`: `self.app._open_speaker_autocomplete()`
  - `L350, 392, 400, 406, 411, 686, 717, 737`: `self.app._speaker_popup`, `self.app._speaker_popup_items`
  - `L367`: `self.app._refresh_speaker_autocomplete()`
  - `L372, 419–420, 691–692, 722–723`: `self.app._speaker_listbox`
  - `L374`: `self.app._on_speaker_focus_out_deferred()`
  - `L375, 685, 699, 715, 728, 736`: `self.app._is_speaker_popup_open()`
  - `L398–410, 710`: `self.app._on_speaker_key_release(...)`
  - `L421, 693, 724`: `self.app._accept_speaker_autocomplete_selection()`
  - `L705`: `hasattr(self.app, "_restore_speaker_entry_focus")`
- **`tests/test_stab_w2_01_t03_all_script_highlight.py`**:
  - `L208, 210`: `app._jump_to_speaker("Kyaru")`, `app._jump_to_speaker("Pecorine")`
- **`tests/test_stab_w1_03_speaker_paste_undo.py`**:
  - `L127–128`: `if hasattr(app, "_close_speaker_autocomplete"): app._close_speaker_autocomplete()`
- **`tests/test_misora_ui_integration.py`**:
  - `L693`: `self.app.btn_speaker_dropdown.cget("state")`
  - `L696`: `self.app._on_speaker_dropdown_clicked()` (guarded on `storydata_1001005.unity3d` existence)
  - `L697`: `self.app._assign_speaker_to_current_box("Kokkoro")` (kept in `MisoraApp`)
- **`tests/test_s8b4_ui_polishing.py`**:
  - `L199`: `btn_speaker_dropdown` contrast check
- **`tests/test_s8a_dialog_grab_safety.py`**:
  - `L164`: `self.app._prompt_append_speaker_attribute()` (kept in `MisoraApp`)

All attribute/method accesses go through `self` / `self.app` and resolve transparently via Python MRO once `SpeakerAutocompleteMixin` is added before `tk.Tk` in `MisoraApp.__bases__`.

### 4.4 Recommended Targeted `tests.*` Suites for Future `MOD-09` Windows Gate

*(Split into isolated sub-batches under `py -3.12 -B -m unittest ...` to stay well below Windows GDI bitmap ceilings and exclude proprietary `storydata_1001005.unity3d`-gated suites such as `test_s8b2_memory_guards`, `test_phase2_required`, `test_phase1_manual_verification`, `test_s1_open_file_safety`, `test_s2_dirty_contract`, `test_s9b_replace_all_bundle_safety`, `test_misora_core`, `test_misora_ui_integration`.)*

- **Batch A — Modular Extraction & Seam Suites (`41` tests + new `test_mod_09`):**
  - `tests.test_mod_01_ui_foundation_extract` (6)
  - `tests.test_mod_02_ui_widgets_extract` (5)
  - `tests.test_mod_03_ui_dialogs_common_extract` (5)
  - `tests.test_mod_04_ui_dialogs_mtl_extract` (5)
  - `tests.test_mod_05_ui_dialogs_xuat_extract` (5)
  - `tests.test_mod_06_ui_mixins_chrome_extract` (5)
  - `tests.test_mod_07_ui_mixins_panels_extract` (5)
  - `tests.test_mod_08_ui_mixins_side_drawer_extract` (5)
  - *(+ future `tests.test_mod_09_ui_mixins_speaker_autocomplete_extract`)*
- **Batch B — Direct Speaker Autocomplete, Jump, Undo & Geometry Suites (`44` tests):**
  - `tests.test_v15_s05_speaker_console_about` (7)
  - `tests.test_v15_s09_core_fixes_54d` (13)
  - `tests.test_s7_undo_speaker_safety` (10)
  - `tests.test_stab_w1_03_speaker_paste_undo` (6)
  - `tests.test_stab_w2_02_t08a_geometry_win64` (8)
- **Batch C — Lifecycle, Timer, Dialog Grab, Focus & View-Sync Suites (`56` tests):**
  - `tests.test_stab_w0_02_teardown_lifecycle` (9)
  - `tests.test_stab_w0_03_timer_dialog_hygiene` (12)
  - `tests.test_stab_w1_08_state_undo_lifecycle_safety` (11)
  - `tests.test_s4_view_model_sync` (14)
  - `tests.test_s8a_dialog_grab_safety` (10)
- **Batch D — Panel/Shortcut/Highlight/Tooltip Polish Suites (`33` tests):**
  - `tests.test_s8b4_ui_polishing` (8)
  - `tests.test_stab_w2_01_t03_all_script_highlight` (7)
  - `tests.test_p3_s13_ribbon_shortcuts` (4)
  - `tests.test_p3_s14_toolbar_search_ui` (5)
  - `tests.test_v15_s11e_polish_splash_menu_tooltips` (9)

*(Total across existing Batches A–D: `174` fixture-free tests across `23` suites; `tests.test_t08a_tooltip_clamping` (10) may also be added if tooltip/work-area regression coverage is desired.)*
