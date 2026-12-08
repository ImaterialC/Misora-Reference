# MOD-10 Pre-PR Blueprint & Seam Inventory (`AllScriptViewMixin` + `_AllScriptPoolCard`)

**Repository:** `D:\Misora-Editor`  
**Branch / HEAD:** `main` @ `97d76e0b99103bb966998889c9b773c16eb78643`  
**Version (`__init__.__version__`):** `1.4.15.28`  
**Target Module:** `ui/mixins/all_script_view.py` (`AllScriptViewMixin`, `_AllScriptPoolCard`, `_AllScriptBox0Card`)  
**Mode:** Strictly Read-Only Audit (zero files created, edited, deleted, committed, or pushed inside `D:\Misora-Editor`)

---

## 1. Preflight Check

| Metric | Observed Value | Status |
|---|---|---|
| `git rev-parse --abbrev-ref HEAD` | `main` | Verified |
| `git rev-parse HEAD` | `97d76e0b99103bb966998889c9b773c16eb78643` | Verified |
| `git status --short --untracked-files=all` | *(empty)* | Clean |
| `__init__.__version__` | `"1.4.15.28"` | Verified |
| `pre_pyc_count` | `145` | Recorded |
| `misora.py` line count | `16,780` | Verified |
| `MisoraApp.__bases__` | `(ChromeMixin, PanelsMixin, SideDrawerMixin, SpeakerAutocompleteMixin, tk.Tk)` | Verified |

---

## 2. Exact Candidate Inventory in `misora.py`

### 2.1 Module-Level Card Widget Classes (`L381–533`, `151` lines)

| Class | Base | Lines (`start–end`) | Line Count | Methods | Legitimate `super()` | Callers / References (`misora.py` & `tests/*.py`) | Disposition |
|---|---|---|---:|---|---|---|---|
| `_AllScriptPoolCard` | `tk.Frame` | `L381–470` | 90 | `__init__(self, master: tk.Misc, app: 'MisoraApp')` (`L384–470`, 87L) | `L385`: `super().__init__(master, bd=0, highlightthickness=1, takefocus=0)` | `MisoraApp.__init__` (`L681–682` type annotations), `_ensure_as_pool_capacity` (`L7248`), `_apply_as_card_visual_state` (`L7404`), `_patch_as_card_header` (`L7433`), `_populate_as_card_body` (`L7462`), `_bind_as_pool_card` (`L7505`), `_layout_as_visible_cards` (`L7661–7673`), `_on_as_card_*` (`L7738–7837`). Zero direct mentions in `tests/*.py`. | **EXTRACT** + re-export in `misora.py` |
| `_AllScriptBox0Card` | `tk.Frame` | `L473–533` | 61 | `__init__(self, master: tk.Misc, app: 'MisoraApp')` (`L476–533`, 58L) | `L477`: `super().__init__(master, bd=0, highlightthickness=1, takefocus=0)` | `MisoraApp.__init__` (`L683` type annotation), `_ensure_as_box0_card` (`L7348`, `L7350`). Zero direct mentions in `tests/*.py`. | **EXTRACT** alongside `_AllScriptPoolCard` + re-export in `misora.py` (sole instantiation site `_ensure_as_box0_card` moves to `AllScriptViewMixin`) |

- **Globals referenced by `_AllScriptPoolCard` & `_AllScriptBox0Card`:** `tk` (`tkinter`), `Optional` (`typing`), plus `self.app._on_as_*` and `self.app._install_shortcuts_bindtag(...)`. Neither class creates `tk.*Var` or calls `after()` / `after_idle()` / `after_cancel()`.

---

### 2.2 All Script / Continuous View Candidate Methods in `MisoraApp` (`55` EXTRACT + `21` KEEP Boundary Audit)

#### A. Primary S10 Virtualized Card Pool & Continuous View Cluster (`[143]–[186]`, `L7202–8060`)

- **Immediate preceding neighbors:**
  - `[141] _on_size_dropdown_clicked(self) -> None` — `L7152–7165` (`14` lines, `PanelsMixin`/stays in `MisoraApp`)
  - `[142] on_insert_font_size(self, size_val: Optional[str]) -> None` — `L7167–7197` (`31` lines, stays in `MisoraApp`)
- **Immediate following neighbors:**
  - `[187] _update_bottom_tab_styles(self) -> None` — `L8065–8092` (`28` lines, stays in `MisoraApp`)
  - `[188] _switch_bottom_tab(self, tab_name: str, flush: bool=True) -> None` — `L8094–8114` (`21` lines, stays in `MisoraApp`)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Disposition |
|---:|---|---|---:|---|---|
| 143 | `_get_as_viewport_size(self) -> Tuple[int, int]` | `L7202–7221` | 20 | `[]` | **EXTRACT** |
| 144 | `_compute_as_card_metrics(self) -> None` | `L7223–7237` | 15 | `[]` | **EXTRACT** |
| 145 | `_ensure_as_pool_capacity(self, viewport_h: int) -> None` | `L7239–7268` | 30 | `[]` | **EXTRACT** |
| 146 | `_recompute_as_pool_for_height(self, viewport_h: int) -> None` | `L7270–7274` | 5 | `[]` | **EXTRACT** |
| 147 | `_on_as_viewport_resized(self, width: int, height: int) -> None` | `L7276–7298` | 23 | `[]` | **EXTRACT** |
| 148 | `_recompute_as_box0_height(self, card_w: int) -> int` | `L7300–7322` | 23 | `[]` | **EXTRACT** |
| 149 | `_rebuild_as_slots(self, card_w: int) -> None` | `L7324–7346` | 23 | `[]` | **EXTRACT** |
| 150 | `_ensure_as_box0_card(self) -> _AllScriptBox0Card` | `L7348–7353` | 6 | `[]` | **EXTRACT** |
| 151 | `_bind_as_box0_card(self) -> None` | `L7355–7402` | 48 | `[]` | **EXTRACT** |
| 152 | `_apply_as_card_visual_state(self, card: _AllScriptPoolCard, is_active: bool) -> None` | `L7404–7431` | 28 | `[]` | **EXTRACT** |
| 153 | `_patch_as_card_header(self, card: _AllScriptPoolCard, box_idx: int) -> None` | `L7433–7460` | 28 | `[]` | **EXTRACT** |
| 154 | `_populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None` | `L7462–7503` | 42 | `[]` | **EXTRACT** |
| 155 | `_bind_as_pool_card(self, card: _AllScriptPoolCard, box_idx: int) -> None` | `L7505–7524` | 20 | `[]` | **EXTRACT** |
| 156 | `_patch_as_visible_card_body(self, box_idx: int) -> None` | `L7526–7532` | 7 | `[]` | **EXTRACT** |
| 157 | `_patch_as_visible_card_header(self, box_idx: int) -> None` | `L7534–7539` | 6 | `[]` | **EXTRACT** |
| 158 | `_refresh_as_visible_selection_slots(self) -> None` | `L7541–7549` | 9 | `[]` | **EXTRACT** |
| 159 | `_sync_as_active_highlight(self, force_box0: bool=False) -> None` | `L7551–7568` | 18 | `[]` | **EXTRACT** |
| 160 | `_set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None` | `L7570–7572` | 3 | `[]` | **EXTRACT** |
| 161 | `_update_as_scrollbar_thumb(self, viewport_h: int) -> None` | `L7574–7583` | 10 | `[]` | **EXTRACT** |
| 162 | `_layout_as_visible_cards(self, viewport_w_override: Optional[int]=None, viewport_h_override: Optional[int]=None, force_rebind: bool=False) -> None` | `L7585–7700` | 116 | `[]` | **EXTRACT** |
| 163 | `_on_as_scrollbar(self, *args: Any) -> None` | `L7702–7720` | 19 | `[]` | **EXTRACT** |
| 164 | `_on_as_mousewheel(self, event: tk.Event) -> str` | `L7722–7736` | 15 | `[]` | **EXTRACT** |
| 165 | `_on_as_card_shift_mousewheel(self, event: tk.Event, card: _AllScriptPoolCard) -> str` | `L7738–7744` | 7 | `[]` | **EXTRACT** |
| 166 | `_on_as_card_key_scroll(self, card: _AllScriptPoolCard, direction: str) -> str` | `L7746–7768` | 23 | `[]` | **EXTRACT** |
| 167 | `_on_as_card_sel_click(self, card: _AllScriptPoolCard) -> str` | `L7770–7780` | 11 | `[]` | **EXTRACT** |
| 168 | `_on_as_card_lock_click(self, card: _AllScriptPoolCard) -> str` | `L7782–7788` | 7 | `[]` | **EXTRACT** |
| 169 | `_on_as_box0_sel_click(self) -> str` | `L7790–7799` | 10 | `[]` | **EXTRACT** |
| 170 | `_on_as_box0_click(self) -> None` | `L7801–7812` | 12 | `[]` | **EXTRACT** |
| 171 | `_on_as_box0_double_click(self) -> None` | `L7814–7820` | 7 | `[]` | **EXTRACT** |
| 172 | `_on_as_card_click(self, card: _AllScriptPoolCard) -> None` | `L7822–7835` | 14 | `[]` | **EXTRACT** |
| 173 | `_on_as_card_double_click(self, card: _AllScriptPoolCard) -> None` | `L7837–7845` | 9 | `[]` | **EXTRACT** |
| 174 | `_render_continuous_view(self) -> None` | `L7847–7926` | 80 | `[]` | **EXTRACT** |
| 175 | `_focus_continuous_box(self, box_idx: int, move_cursor: bool=True, char_offset: int=0, explicit_span: Optional[Tuple[int, int]]=None) -> None` | `L7928–7987` | 60 | `[]` | **EXTRACT** |
| 176 | `_find_continuous_box_at_index(self, tk_index: str) -> Optional[int]` | `L7989–7993` | 5 | `[]` | **EXTRACT** *(compat shim)* |
| 177 | `_nearest_continuous_box_to_index(self, tk_index: str) -> int` | `L7995–7997` | 3 | `[]` | **EXTRACT** *(compat shim)* |
| 178 | `_on_continuous_cursor_moved(self, event: Optional[tk.Event]=None) -> None` | `L7999–8000` | 2 | `[]` | **EXTRACT** *(compat shim)* |
| 179 | `_on_continuous_key_guard(self, event: tk.Event) -> Optional[str]` | `L8002–8003` | 2 | `[]` | **EXTRACT** *(compat shim)* |
| 180 | `_on_continuous_copy(self, _event: Optional[tk.Event]=None) -> Optional[str]` | `L8005–8006` | 2 | `[]` | **EXTRACT** *(compat shim)* |
| 181 | `_on_continuous_paste_guard(self, _event: tk.Event) -> Optional[str]` | `L8008–8009` | 2 | `[]` | **EXTRACT** *(compat shim)* |
| 182 | `_on_continuous_cut_guard(self, _event: tk.Event) -> Optional[str]` | `L8011–8012` | 2 | `[]` | **EXTRACT** *(compat shim)* |
| 183 | `_on_continuous_key_release(self, _event: tk.Event) -> None` | `L8014–8015` | 2 | `[]` | **EXTRACT** *(bound in `PanelsMixin`; delegates to `_flush_continuous_card_edits`)* |
| 184 | `_sync_continuous_box_from_widget(self) -> None` | `L8017–8018` | 2 | `[]` | **EXTRACT** *(delegates to `_flush_continuous_card_edits`)* |
| 185 | `_highlight_dialogue_matches(self, explicit_span: Optional[Tuple[int, int]]=None) -> None` | `L8020–8052` | 33 | `[]` | **KEEP — BOUNDARY** *(single-box `txt_dialogue` search highlighting)* |
| 186 | `_highlight_continuous_matches(self) -> None` | `L8054–8060` | 7 | `[]` | **EXTRACT** *(All Script visible-card search hit refresh)* |

#### B. View-Toggle, Plain-Text Continuous Scroll & Multi-Box Selection Presentation (`12` EXTRACT methods, `183` lines)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Immediate Neighbors (`prev` / `next`) | Disposition |
|---:|---|---|---:|---|---|
| 56 | `_sync_continuous_gutter_scroll(self, *args) -> None` | `L3334–3340` | 7 | `_update_gutter_clean` / `_on_continuous_vscroll` | **EXTRACT** |
| 57 | `_on_continuous_vscroll(self, *args) -> None` | `L3342–3349` | 8 | `_sync_continuous_gutter_scroll` / `_highlight_secret_whitespace` | **EXTRACT** |
| 75 | `_on_toggle_continuous_view(self) -> None` | `L4074–4129` | 56 | `_auto_resize_dialogue_box` / `_get_active_text_widget` | **EXTRACT** *(orchestrates `gd_scroll_wrap` ↔ `continuous_wrap` presentation & focus; calls `_flush_quick_edit_session` / `_flush_continuous_card_edits` via `self`)* |
| 83 | `_toggle_continuous_shortcut(self) -> None` | `L4537–4539` | 3 | `_bind_shortcuts` / `_on_ctrl_h` | **EXTRACT** |
| 112 | `_on_cont_mousewheel(self, event) -> str` | `L5958–5964` | 7 | `on_copy_script` / `_resize_cont_canvas` | **EXTRACT** |
| 113 | `_resize_cont_canvas(self, width: int) -> None` | `L5966–5973` | 8 | `_on_cont_mousewheel` / `_on_toggle_select_box_mode` | **EXTRACT** |
| 114 | `_on_toggle_select_box_mode(self) -> None` | `L5975–5990` | 16 | `_resize_cont_canvas` / `_update_select_all_boxes_ui` | **EXTRACT** |
| 115 | `_update_select_all_boxes_ui(self) -> None` | `L5992–6016` | 25 | `_on_toggle_select_box_mode` / `_on_select_all_boxes` | **EXTRACT** |
| 116 | `_on_select_all_boxes(self) -> None` | `L6018–6029` | 12 | `_update_select_all_boxes_ui` / `_on_deselect_all_boxes` | **EXTRACT** |
| 117 | `_on_deselect_all_boxes(self) -> None` | `L6031–6040` | 10 | `_on_select_all_boxes` / `_update_dialogue_select_box_ui` | **EXTRACT** |
| 118 | `_update_dialogue_select_box_ui(self) -> None` | `L6042–6063` | 22 | `_on_deselect_all_boxes` / `_on_dialogue_box_sel_toggle` | **EXTRACT** |
| 119 | `_on_dialogue_box_sel_toggle(self) -> None` | `L6065–6073` | 9 | `_update_dialogue_select_box_ui` / `_reset_speaker_pin` | **EXTRACT** |

*(Total proposed extraction: **55 methods** (`966` lines) + **2 card widget classes** (`151` lines) = **1,117 lines** removed from `misora.py`.)*

---

### 2.3 Explicit Kernel Boundary Audit (KEEP in `misora.py`)

| Idx | Method | Lines | Coupling / Reason to KEEP in `misora.py` |
|---:|---|---|---|
| 55 | `_update_gutter_clean` | `L3319–3332` (14L) | Single-box Dialogue view `gutter_clean`; guarded by `test_p3_s23_dead_code_cleanup.py:L139–148`. |
| 64 | `_render_dialogue_preview_frame` | `L3407–3543` (137L) | Single-box Dialogue Preview frame renderer (`assets.preview_frames`). |
| 68 | `_insert_text_wrapper` | `L3782–3844` (63L) | Mutates `current_doc.inject_box`, records `BoxEditDelta` in `undo_journal`, updates dirty state. |
| 76 | `_get_active_text_widget` | `L4135–4164` (30L) | Resolves active widget across Dialogue, Box 0, Quick Edit, and legacy `_card_widgets`. |
| 77 | `_get_card_text_widget` | `L4166–4180` (15L) | Resolves `_card_widgets[box_idx]` or `txt_dialogue` for edit/clipboard commands. |
| 87 | `_clear_hidden_box0_widgets` | `L4559–4610` (52L) | Box 0 Dialogue panel widget & focus cleanup (`T-15`). |
| 88 | `_flush_active_widget` | `L4612–4656` (45L) | Transactional edit flush + speaker commit kernel (`_commit_widget_edit`, `_commit_speaker_edit`, `messagebox.showerror`). |
| 93 | `_update_views` | `L4994–5190` (197L) | Master view-model sync orchestrator across Dialogue, Box 0, Continuous, Raw, QE, MTL, and selection UI. |
| 102 | `_flush_continuous_card_edits` | `L5643–5709` (67L) | **CRITICAL COUPLING:** Mutates `current_doc.inject_box`, records `PlainTextDelta` & `BoxEditDelta` in `undo_journal`, calls `_mark_document_dirty`. |
| 103 | `_on_card_text_edited` | `L5711–5786` (76L) | **CRITICAL COUPLING:** Mutates `current_doc.inject_box`, records `BoxEditDelta` in `undo_journal`, calls `_mark_document_dirty`, `_update_raw_view`, `_refresh_quick_edit_pane`. |
| 104 | `_on_card_focus_in` | `L5788–5799` (12L) | Legacy card focus handler tied to `_highlight_active_card_header` / `_sync_header_controls_for_card`. |
| 105 | `_clear_card_registry` | `L5801–5845` (45L) | **CRITICAL COUPLING:** Called directly by `MisoraApp.destroy` (`L1328`), `_update_views` (`L5009`), `_reset_editor_to_empty_state` (`L12987`), `_close_all_documents_without_prompt` (`L13151`); resets `_card_widgets`, `_as_*` pool, and `_qe_session`. |
| 106 | `_highlight_active_card_header` | `L5847–5867` (21L) | Legacy `_card_widgets` header styling helper. |
| 107 | `_sync_header_controls_for_card` | `L5869–5904` (36L) | Mutates ribbon controls (`speaker_var`, `entry_speaker`, `btn_speaker_dropdown`, `lbl_box_counter`, `lbl_voice_cue`, `lbl_segs_badge`, `btn_prev`, `btn_next`, `_speaker_ac_user_typed`). |
| 108 | `_copy_single_card_dialogue` | `L5906–5912` (7L) | Legacy single-card clipboard copy. |
| 109 | `_card_shortcut_wrap` | `L5914–5924` (11L) | Calls `_commit_widget_edit(w)`. |
| 110 | `_highlight_ngui_tags_for_widget` | `L5926–5938` (13L) | Shared widget NGUI tag + overflow highlighter (`_apply_overflow_highlights`). |
| 132 | `_sync_clean_view_to_current_box` | `L6362–6403` (42L) | Dialogue mode view-sync helper. |
| 140 | `_on_card_paste_caret` | `L7007–7150` (144L) | **CRITICAL COUPLING:** Mutates `current_doc`, records `BoxEditDelta` / `BoxStructuralDelta` in `undo_journal`, calls `_mark_document_dirty` & `_sync_modified_uids_from_indices`. |
| 185 | `_highlight_dialogue_matches` | `L8020–8052` (33L) | Single-box `txt_dialogue` search highlighting. |
| 196 | `_refresh_continuous_box_header` | `L8672–8685` (14L) | Legacy `_card_widgets` speaker header refresh called from `_commit_speaker_edit`. |
| 199 | `_commit_widget_edit` | `L8707–8818` (112L) | Central transactional edit/undo commit kernel. |
| 207 | `_on_toggle_card_lock` | `L9057–9065` (9L) | Delegates to `on_toggle_lock_current_box()` alongside lock kernel (`is_box_locked`). |
| 218 | `_redraw_pixel_rulers` | `L9386–9413` (28L) | **AST-LOCKED:** `test_stab_w2_03_t08b1_narrow_reachability.py:L309–327` asserts all 4 `winfo_ismapped()` calls in `misora.py` belong to `_redraw_pixel_rulers`. |
| 268 | `_apply_delta` | `L12449–12800` (352L) | Central undo/redo delta kernel. |

---

### 2.4 Hygiene, `super()`, Alias & Collision Checks

- **`super()` calls:**
  - `_AllScriptPoolCard.__init__` (`L385`) and `_AllScriptBox0Card.__init__` (`L477`) legitimately call `super().__init__(...)` as `tk.Frame` subclasses.
  - All `55` candidate `AllScriptViewMixin` methods have **ZERO** `super()` calls, and **ZERO** `__init__` or `destroy` methods.
- **Class-body aliases in `MisoraApp`:** None of the `55` candidate methods are referenced in `MisoraApp` class-body aliases (`_prompt_insert_ruby`, `on_copy_script_triple_enter`, `on_apply_translation_clipboard`).
- **Name collisions:** Zero collisions across `ChromeMixin`, `PanelsMixin`, `SideDrawerMixin`, `SpeakerAutocompleteMixin`, and `tk.Tk`/`tk.Misc`/`tk.Wm` (`[]`).

---

## 3. Exhaustive Free-Global, Import & State Dependency Map

### 3.1 Module-Level Globals / Imports / Symbols Referenced

| Symbol | Used In | Canonical Origin in `misora.py` | Required Seam Handling in `ui/mixins/all_script_view.py` |
|---|---|---|---|
| `tk` | `_AllScriptPoolCard`, `_AllScriptBox0Card`, `_bind_as_box0_card`, `_populate_as_card_body`, `_on_as_mousewheel`, `_on_as_card_shift_mousewheel`, `_render_continuous_view`, `_focus_continuous_box`, `_on_continuous_*` | `import tkinter as tk` (`L28`) | Direct `import tkinter as tk` |
| `math` | `_ensure_as_pool_capacity`, `_recompute_as_box0_height` | `import math` (`L19`) | Direct `import math` |
| `bisect` | `_layout_as_visible_cards` (`L7642` inline `import bisect`) | Local `import bisect` (`L7642`) | Top-level or local `import bisect` |
| `Any`, `Dict`, `List`, `Optional`, `Tuple` | Signatures / local annotations across classes & methods | `from typing import ...` (`L35`) | Direct `from typing import ...` (with `from __future__ import annotations`) |
| `best_contrast_fg` | `_bind_as_box0_card` (`L7362`, `L7381`), `_apply_as_card_visual_state` (`L7411`), `_populate_as_card_body` (`L7471`), `_render_continuous_view` (`L7853`) | `from ui.theme_utils import best_contrast_fg` (`L68`) | Call-time `resolve_legacy_callable("best_contrast_fg", best_contrast_fg)` inside method bodies (consistent with `MOD-06`/`MOD-08`/`MOD-09`) |
| `_get_box_uid` | `_bind_as_pool_card` (`L7510`), `_layout_as_visible_cards` (`L7684`) | `def _get_box_uid(box: Any) -> Optional[int]` (`misora.py L314–323`) | **CRITICAL:** Move or import canonical helper + resolve call-time via `resolve_legacy_callable("_get_box_uid", _get_box_uid)` because `test_stab_w0_03_timer_dialog_hygiene.py:L92,L152` patches `"misora._get_box_uid"`! |
| `NGUI_TAG_RE` | `_populate_as_card_body` (`L7491`) | `from [misora.]core import NGUI_TAG_RE` (`L100` / `L140`) | Import `NGUI_TAG_RE` from `core` (or `resolve_legacy_symbol("NGUI_TAG_RE", NGUI_TAG_RE)` inside `_populate_as_card_body`) |
| `_AllScriptPoolCard` | `_ensure_as_pool_capacity`, `_apply_as_card_visual_state`, `_patch_as_card_header`, `_populate_as_card_body`, `_bind_as_pool_card`, `_layout_as_visible_cards`, `_on_as_card_*` | `class _AllScriptPoolCard` (`misora.py L381–470`) | Defined in `ui/mixins/all_script_view.py` & re-exported in `misora.py` |
| `_AllScriptBox0Card` | `_ensure_as_box0_card` (`L7348`, `L7350`) | `class _AllScriptBox0Card` (`misora.py L473–533`) | Defined in `ui/mixins/all_script_view.py` & re-exported in `misora.py` |

*(Confirmed **NOT** referenced in `_AllScriptPoolCard`, `_AllScriptBox0Card`, or the 55 candidate methods: `ttk`, `create_tooltip`, `DIALOGUE_MAX_DIGITS`, `DIALOGUE_MAX_LINES`, `parse_ngui_spans`, `strip_ngui_tags`.)*

### 3.2 Tk Variables (`tk.*Var`) Audit

- **Created inside `_AllScriptPoolCard`, `_AllScriptBox0Card`, or the 55 candidate methods:** **NONE** (`0` `tk.*Var` instantiations).
- **Referenced on `self` by candidate methods:**
  - `self.var_continuous_view` — created in `ui/mixins/chrome.py:L219` (`master=self`); in `MisoraApp._TK_VAR_ATTRS` (`L1137`).
  - `self.var_preview_compiled` — created in `ui/mixins/chrome.py:L220` (`master=self`); in `MisoraApp._TK_VAR_ATTRS` (`L1137`).
  - `self.var_select_box_mode` — created in `MisoraApp.__init__` (`L701`, `master=self`); in `MisoraApp._TK_VAR_ATTRS` (`L1144`).
  - `self.var_dialogue_box_sel` — created in `ui/mixins/panels.py:L298` (`master=self`); in `MisoraApp._TK_VAR_ATTRS` (`L1141`).

### 3.3 Timer (`after` / `after_idle` / `after_cancel`) Audit

- **Calls inside `_AllScriptPoolCard`, `_AllScriptBox0Card`, or the 55 candidate methods:** **NONE** (`0` `after()`, `after_idle()`, or `after_cancel()` calls).
- **Timer attribute touched:** `_resize_cont_canvas` (`L5968`) and `_on_as_viewport_resized` (`L7278`) reset `self._cont_resize_job = None`.
  - Scheduled in `ui/mixins/panels.py:L1268` (`self._cont_resize_job = self.after(15, ...)`).
  - Cancelled & cleared in `MisoraApp._teardown_app_resources()` (`L1198` `job_attr` tuple).

### 3.4 `self.<attr>` State, Outbound Calls & Inbound Callers

- **`self.<attr>` writes in candidate methods:** `_as_body_w`, `_as_body_h`, `_as_card_slot_h`, `_as_box0_card`, `_as_slots`, `_as_slot_offsets`, `_as_slot_heights`, `_as_total_height`, `_as_scroll_y`, `_as_visible_cards`, `_as_highlighted_idx`, `_cont_resize_job`, `_suppress_continuous_events`, `_all_script_body_ends`, `_selected_boxes`, `is_box0_active`, `current_box_idx`.
- **`self.<attr>` reads in candidate methods:** `_as_card_pool`, `_as_pool_overscan`, `_as_body_w`, `_as_body_h`, `_as_card_slot_h`, `_as_box0_card`, `_as_slots`, `_as_slot_offsets`, `_as_slot_heights`, `_as_total_height`, `_as_scroll_y`, `_as_visible_cards`, `_as_highlighted_idx`, `_selected_boxes`, `_card_widgets`, `_all_script_block_ranges`, `_all_script_line_to_box`, `_all_script_sel_ranges`, `_all_script_lock_ranges`, `_all_script_body_starts`, `_all_script_body_ends`, `_all_script_render_images`, `_plain_text_content`, `active_search_options`, `search_engine`, `current_doc`, `is_bundle_file`, `current_box_idx`, `is_box0_active`, `theme`, `prefs`, `show_line_numbers`, `cont_canvas`, `cont_canvas_window`, `cont_scroll_y`, `cont_stream_frame`, `continuous_wrap`, `gd_scroll_wrap`, `txt_continuous`, `gutter_cont`, `txt_all_script`, `txt_dialogue`, `txt_box0_summary`, `cb_dialogue_select`, `btn_select_all_boxes`, `btn_deselect_all_boxes`, `lbl_gd_title`, `var_continuous_view`, `var_preview_compiled`, `var_select_box_mode`, `var_dialogue_box_sel`.
- **Outbound `self.<method>()` calls into `MisoraApp` / existing mixins:**
  - `MisoraApp` / `ChromeMixin` / `PanelsMixin` methods: `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`, `_get_dialogue_font_tuple`, `_is_light_theme`, `_configure_editor_rich_tags`, `is_box_locked`, `_on_toggle_card_lock`, `_flush_quick_edit_session`, `_flush_continuous_card_edits`, `_sync_header_controls_for_card`, `_update_raw_view`, `_update_char_overflow_indicator`, `_refresh_quick_edit_pane`, `_refresh_mtl_drawer_box`, `_sync_preview_toggle_availability`, `_update_top_header_title`, `_update_views`, `_switch_bottom_tab`, `_set_mtl_drawer_mode`, `_highlight_ngui_tags_for_widget`, `_is_widget_packed`, `_redraw_pixel_rulers`, `on_prev_box`, `on_next_box`, `show_toast`.
- **Inbound callers from `misora.py` & existing mixins into `AllScriptViewMixin`:**
  - `ui/mixins/chrome.py:L298` → `_on_toggle_continuous_view`
  - `ui/mixins/panels.py`: `_on_toggle_select_box_mode` (`L409`), `_on_select_all_boxes` (`L324`), `_on_deselect_all_boxes` (`L334`), `_on_dialogue_box_sel_toggle` (`L304`), `_on_toggle_continuous_view` (`L433`), `_on_as_scrollbar` (`L1255`), `_on_as_viewport_resized` (`L1268`), `_on_as_mousewheel` (`L1270–1271`), `_sync_continuous_gutter_scroll` (`L1308`), `_on_continuous_cursor_moved` (`L1388`), `_on_continuous_key_guard` (`L1389`), `_on_continuous_key_release` (`L1390`), `_on_continuous_copy` (`L1391–1392`), `_on_continuous_paste_guard` (`L1393`), `_on_continuous_cut_guard` (`L1394`)
  - `ui/mixins/speaker_autocomplete.py:L91` → `_focus_continuous_box`
  - `misora.py`: `__init__` (`L865`), `_apply_theme_and_fonts_live` (`L1993`), `apply_ngui_wrapper` (`L3384`, `L3387`), `_insert_text_wrapper` (`L3814`, `L3816`, `L3820–3821`, `L3830`), `on_insert_ruby` (`L3857`, `L3872–3873`), `_update_views` (`L4998–4999`, `L5033`, `L5088–5089`, `L5165–5166`), `on_select_whole_story` (`L6116–6118`), `_sync_clean_view_to_current_box` (`L6382`), `on_box_new` (`L6460`), `_on_card_paste_caret` (`L7145`), `on_insert_font_size` (`L7175`), `_on_quick_edit_changed` (`L8335`), `_commit_speaker_edit` (`L8623–8624`), `_navigate_pinned_speaker` (`L8997`), `on_prev_box` (`L9015`, `L9023`), `on_next_box` (`L9037`, `L9045`), `on_toggle_lock_current_box` (`L9102–9105`), `on_save` (`L10111`), `_process_search_queue` (`L10805`), `_select_result_index` (`L10957`, `L10982`, `L10986`), `on_clear_search` (`L11016–11017`).

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

### 4.1 AST / `inspect.getsource` / Source Scans Reading `misora.py`

1. **`tests/test_stab_w2_03_t08b1_narrow_reachability.py:L309–327` (`test_06_map045_withdrawn_select_box_and_ruler_disposition`):**
   - Parses `misora.py` AST and asserts ALL `4` `winfo_ismapped()` calls (`3` unique lines) in `misora.py` belong exclusively to `_redraw_pixel_rulers`.
   - **Impact:** `_redraw_pixel_rulers` MUST stay in `misora.py`, and moving the `55` methods + `2` card classes out of `misora.py` introduces zero `winfo_ismapped()` calls in `misora.py` — **ZERO breakage**.
2. **`tests/test_p3_s23_dead_code_cleanup.py:L79–94,L139–148`:**
   - Checks `not hasattr(misora.MisoraApp, "_update_gutter_cont")` and `hasattr(misora.MisoraApp, "_update_gutter_clean")`.
   - **Impact:** `_update_gutter_clean` stays in `misora.py` — **ZERO breakage**.
3. **`tests/test_v15_s03_all_script_preview_paste.py:L384–387` (`test_guard_2_no_atlasadv_dependency_or_copyrighted_sprite`):**
   - Regex-scans `misora.py` and `assets/preview_frames.py` for `AtlasAdv` asset refs. **ZERO impact**.
4. **`tests/test_mod_06..09_*.py`:**
   - Assert `<Mixin> in misora.MisoraApp.__bases__`, `misora.MisoraApp.__bases__[-1] is tk.Tk`, `MisoraApp.__mro__.index(<Mixin>) < MisoraApp.__mro__.index(tk.Tk)`, and per-mixin method ownership (`not in MisoraApp.__dict__`).
   - **Impact:** Adding `AllScriptViewMixin` before `tk.Tk` in `MisoraApp.__bases__` preserves all existing `MOD-06..09` MRO assertions without modifying any existing test file!
5. **`tests/test_v15_s08_release_gate_stress.py:L390–396` / `test_p3_s11_mtl_threading.py:L100–135` / `test_s8b4_ui_polishing.py:L70`:**
   - Inspect `_get_app_version`, `on_about`, `on_translate_current_box`, `NguiColorPickerPopup` — completely outside `MOD-10` scope (**ZERO impact**).

### 4.2 `mock.patch` / `patch.object` Targets Relevant to `MOD-10`

- **`tests/test_stab_w0_03_timer_dialog_hygiene.py:L92,L152`:**
  - `with patch("misora._get_box_uid", return_value=b_uid):`
  - **CRITICAL SEAM:** `_bind_as_pool_card` (`L7510`) and `_layout_as_visible_cards` (`L7684`) call `_get_box_uid(...)`. They MUST resolve `_get_box_uid` at call time via `resolve_legacy_callable("_get_box_uid", _get_box_uid)` inside the method bodies so `patch("misora._get_box_uid", ...)` continues intercepting calls in `ui/mixins/all_script_view.py`.
- **`tests/test_v15_s10_all_script_quick_edit.py:L430,L502`, `tests/test_v15_s11c_quick_edit_unified.py:L336,L400`, `tests/test_stab_w2_01_t03_all_script_highlight.py:L343`:**
  - `patch.object(self.app, "_render_continuous_view", ...)` — instance-level `patch.object` works identically when `_render_continuous_view` is inherited from `AllScriptViewMixin`.

### 4.3 Direct Candidate Symbol Mentions Across `tests/*.py` (`27` files, `23` fixture-free)

- **Fixture-dependent (`storydata_1001005.unity3d`, EXCLUDED from targeted gate):** `test_misora_ui_integration.py`, `test_phase1_manual_verification.py`, `test_phase2_required.py`, `test_s1_open_file_safety.py`.
- **Fixture-free (`23` files):** `test_p3_s07_undo_locks_raw.py`, `test_p3_s08_search_roots_focus.py`, `test_p3_s13_ribbon_shortcuts.py`, `test_p3_s14_toolbar_search_ui.py`, `test_p3_s15_selection_drawer_open.py`, `test_p3_s18_game_preview.py`, `test_p3_s21_mtl_drawer_all_script.py`, `test_p3_s22_import_xuat.py`, `test_s4_view_model_sync.py`, `test_stab_w1_08_state_undo_lifecycle_safety.py`, `test_stab_w1_09_jpkey_provenance_xuat_clear.py`, `test_stab_w2_01_t03_all_script_highlight.py`, `test_stab_w2_03_t08b1_narrow_reachability.py`, `test_stab_w2_04_t15_cross_file_clipboard_meta.py`, `test_t01_empty_state_overlay.py`, `test_t04_overflow_line4_numerator.py`, `test_v15_s03_all_script_preview_paste.py`, `test_v15_s04_layout_drawer_controls.py`, `test_v15_s08_release_gate_stress.py`, `test_v15_s10_all_script_quick_edit.py`, `test_v15_s11c_quick_edit_unified.py`, `test_v15_s11d_import_ux_productivity.py`, `test_v15_s11e_polish_splash_menu_tooltips.py`.

### 4.4 Recommended Sequential `MOD-10` Targeted Test Gate (`24` suites, `164` tests, `0` fixture skips)

1. **Sub-batch 1 (MOD headless `01..09` + new `10`, `-v` — `9` existing suites = `46` tests + new `test_mod_10_ui_mixins_all_script_view_extract`):**
   `tests.test_mod_09_ui_mixins_speaker_autocomplete_extract` `tests.test_mod_08_ui_mixins_side_drawer_extract` `tests.test_mod_07_ui_mixins_panels_extract` `tests.test_mod_06_ui_mixins_chrome_extract` `tests.test_mod_05_ui_dialogs_xuat_extract` `tests.test_mod_04_ui_dialogs_mtl_extract` `tests.test_mod_03_ui_dialogs_common_extract` `tests.test_mod_02_ui_widgets_extract` `tests.test_mod_01_ui_foundation_extract`
2. **Sub-batch 2 (All Script Virtualized Pool, Quick Edit, Selection & Preview — `5` suites = `37` tests):**
   `tests.test_v15_s10_all_script_quick_edit` `tests.test_v15_s03_all_script_preview_paste` `tests.test_v15_s11c_quick_edit_unified` `tests.test_stab_w2_01_t03_all_script_highlight` `tests.test_p3_s15_selection_drawer_open`
3. **Sub-batch 3 (View Sync, Shortcuts, Narrow Reachability, Dead Code & Search — `5` suites = `35` tests):**
   `tests.test_s4_view_model_sync` `tests.test_p3_s13_ribbon_shortcuts` `tests.test_stab_w2_03_t08b1_narrow_reachability` `tests.test_p3_s23_dead_code_cleanup` `tests.test_p3_s08_search_roots_focus`
4. **Sub-batch 4 (Lifecycle, Timer/UID Patch Hygiene, State/Undo & Polish — `5` suites = `46` tests):**
   `tests.test_stab_w0_02_teardown_lifecycle` `tests.test_stab_w0_03_timer_dialog_hygiene` `tests.test_stab_w1_08_state_undo_lifecycle_safety` `tests.test_v15_s04_layout_drawer_controls` `tests.test_v15_s11d_import_ux_productivity`

---

## 5. Final Hygiene Verification

- `pre_pyc_count = 145`, `post_pyc_count = 145` (`0` new `.pyc` files created).
- `git status --short --untracked-files=all` on `D:\Misora-Editor`: completely empty (`0` modified or untracked files).
