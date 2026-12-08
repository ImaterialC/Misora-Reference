# PA-02b Walkthrough — `All Script + Dual` Ruler Alignment & Bottom Dock Right-Bar Verification

**Branch:** `feat/pa-02b-dual-view-options-modal` @ `29dc96479c1c180af14f1626a4a9c8d7888eebf4` (no `git commit` or `git push`)  
**Internal Version Authority:** `__version__ = "1.4.15.38"` (`__init__.py` unchanged)  
**Environment:** Windows 11 / `py -3.12 -B -W error::SyntaxWarning`  
**Symbol Index:** `docs/architecture/MISORA_SYMBOL_INDEX.md` intentionally untouched for manual N-4 regeneration after Commit 1.

---

## Changed Files

1. `misora.py` (+41/-2)
   - Initialized `self._pixel_ruler_redraw_job: Optional[str] = None` in `MisoraApp.__init__` and added `"_pixel_ruler_redraw_job"` to `_teardown_app_resources()` `after_cancel` cleanup.
   - Added `MisoraApp._schedule_pixel_ruler_redraw(self) -> None` to coalesce post-layout redraws via `after_idle` with `_is_closing` and `winfo_exists()` guards.
   - Updated `MisoraApp._redraw_pixel_rulers()` to deterministically locate the topmost mapped, sized, non-hidden `_AllScriptPoolCard` (`bound_box_idx is not None`, `txt_body.winfo_width() > 1`, `txt_body.winfo_ismapped()`, `txt_body.winfo_rootx() >= ruler_cont.winfo_rootx()`) and compute `x0_cont` using `bd + highlightthickness + padx`, preserving the exact **4 `winfo_ismapped()` calls across 3 source lines** invariant in `misora.py`.
   - Scheduled post-layout redraws in `apply_theme`, `_on_toggle_line_numbers`, and `_on_toggle_column_ruler`.
2. `ui/mixins/panels.py` (+1/-1)
   - Switched `self.ruler_cont.bind("<Configure>", ...)` to `self._schedule_pixel_ruler_redraw()`.
3. `ui/mixins/all_script_view.py` (+18/-2)
   - Preserved exact **55 callables** on `AllScriptViewMixin` and zero direct `.after`/`.after_idle`/`.after_cancel` calls (`test_mod_10`).
   - Bound `<Configure>` on `_AllScriptPoolCard.txt_body` to call `self.app._schedule_pixel_ruler_redraw()` so multi-level Tk canvas-window → `body_wrap` → `txt_body` repacks always trigger a coalesced ruler redraw after `txt_body` finishes moving.
   - Scheduled `_schedule_pixel_ruler_redraw()` after `_layout_as_visible_cards()`, `_on_as_viewport_resized()`, and `_render_continuous_view()`.
4. `ui/dual_view.py` (+9/-0)
   - Scheduled `app._schedule_pixel_ruler_redraw()` after `_sync_all_script_after_dual_toggle()`, `_set_active()`, and `_sync_pool_cards()`.
5. `ui/mixins/bottom_dock.py` (+3/-0)
   - Verified `_sync_bottom_dock_right_controls()` deterministically unpacks and repacks all right-bar controls right-to-left (`btn_collapse` → `sep` → `btn_popout` → `btn_restore` → `btn_mecab`), and added a post-toggle `_sync_bottom_dock_right_controls()` call in `_toggle_bottom_dock()`.
6. `tests/test_pa02b_live_tk.py` (+147/-0)
   - Added `test_07_all_script_dual_ruler_alignment_and_bottom_dock_order_on_resize` covering `All Script + Dual` at `1280x800` → `1600x900` resize, `_toggle_bottom_dock()` collapse/expand, repeated tab switches (`raw`, `debug_console`, `quick_edit`), Dual OFF/ON toggling, `ruler_cont` `0` origin alignment (`<= 2px`), Bottom Dock right-bar X ordering, and `weakref.ref(app)()` → `None` teardown.

---

## Verification Results

### 1. Live-Tk, Ruler & Reachability Suites (4 Suites)
Command:
```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_pa02b_live_tk tests.test_v15_s02_fonts_ruler_metrics tests.test_p3_s17_pixel_rulers tests.test_stab_w2_03_t08b1_narrow_reachability
```
Result: **`24/24 PASS`** (`0 SKIP / 0 FAIL / 0 ERROR`, `39.627s`):
- `tests.test_pa02b_live_tk`: **7/7 PASS** (including new `test_07_all_script_dual_ruler_alignment_and_bottom_dock_order_on_resize`)
- `tests.test_v15_s02_fonts_ruler_metrics`: **8/8 PASS**
- `tests.test_p3_s17_pixel_rulers`: **2/2 PASS**
- `tests.test_stab_w2_03_t08b1_narrow_reachability`: **7/7 PASS** (confirms exact 4 `winfo_ismapped()` calls across 3 lines in `misora.py`)

### 2. All 31 Headless CI Suites
Command:
```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_bugfix_w1a_core_data_safety tests.test_bugfix_w1b_replace_undo_save_kernel tests.test_bugfix_w2a_search_engine_mixin tests.test_bugfix_w2b_mtl_concurrency_drawer tests.test_bugfix_w3a_ui_shell_codec tests.test_mod_01_ui_foundation_extract tests.test_mod_02_ui_widgets_extract tests.test_mod_03_ui_dialogs_common_extract tests.test_mod_04_ui_dialogs_mtl_extract tests.test_mod_05_ui_dialogs_xuat_extract tests.test_mod_06_ui_mixins_chrome_extract tests.test_mod_07_ui_mixins_panels_extract tests.test_mod_08_ui_mixins_side_drawer_extract tests.test_mod_09_ui_mixins_speaker_autocomplete_extract tests.test_mod_10_ui_mixins_all_script_view_extract tests.test_mod_11_ui_mixins_shell_integration_extract tests.test_mod_12_ui_mixins_mtl_drawer_extract tests.test_mod_13_ui_mixins_search_replace_extract tests.test_script_codec tests.test_s9a_search_unicode tests.test_stab_w1_04_v2_empty_and_inject_contract tests.test_stab_w1_05_ast_voice_span tests.test_stab_w1_06_xuat_mixed_eol_safety tests.test_stab_w1_07_xuat_norm_escape_index tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy tests.test_stab_w1_11_bundle_external_fingerprint tests.test_bugfix_w3b_audit_hardening tests.test_pa01_layout_helpers tests.test_pa01_layout_contract tests.test_pa02a_headless_contract tests.test_pa02b_headless_contract
```
Result: **`236/236 PASS`** (`0 SKIP / 0 FAIL / 0 ERROR`, `8.191s`) — including `test_mod_10_ui_mixins_all_script_view_extract` (55 callables & zero `.after*` calls verified).

### 3. Hygiene, Bytecode & Compile Parity
- BOM-safe `utf-8-sig` in-memory `compile()` across all modified files + `__init__.py`: **`COMPILE PASS`**
- `__version__`: **`1.4.15.38`** (unchanged)
- Bytecode parity: **`pre_pyc_count == post_pyc_count == 158`** (`0` new `.pyc` files)
- `git status --short`: 6 modified files (`misora.py`, `ui/mixins/panels.py`, `ui/mixins/all_script_view.py`, `ui/dual_view.py`, `ui/mixins/bottom_dock.py`, `tests/test_pa02b_live_tk.py`); `docs/architecture/MISORA_SYMBOL_INDEX.md` untouched.

---

## Limitations & Rollback
- **Limitation:** Full repository `unittest discover` was not run; verification covered all 31 headless CI suites + the 4 targeted live-Tk/ruler/reachability suites (**260/260 PASS**). `docs/architecture/MISORA_SYMBOL_INDEX.md` requires manual N-4 regeneration after Commit 1 because `MisoraApp._schedule_pixel_ruler_redraw` was added to `misora.py`.
- **Rollback:** Revert the 6 modified files on `feat/pa-02b-dual-view-options-modal` manually if needed.
