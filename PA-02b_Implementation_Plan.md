# PA-02b Implementation Plan — `All Script + Dual` Ruler Alignment & Bottom Dock Right-Bar Verification

**Target Branch:** `feat/pa-02b-dual-view-options-modal` @ `29dc96479c1c180af14f1626a4a9c8d7888eebf4` (switched cleanly from `main` @ `6cb8cd38f1afafae237a0e64bdd58af804d01349`)  
**Internal Version Authority:** `__version__ = "1.4.15.38"` in `__init__.py` (unchanged)  
**Baseline `.pyc` Count:** `158` (verified read-only)  
**Scope Policy:** `D:\Misora-Editor` remains read-only during `/plan`; no `git commit` or `git push`. `docs/architecture/MISORA_SYMBOL_INDEX.md` stays untouched for manual N-4 regeneration after Commit 1.

---

## Root-Cause Findings (Verified From Live Source)

1. **`ruler_cont` `0` Origin Misalignment in `All Script + Dual`:**
   - In `ui/mixins/panels.py` (`_build_main_panels`, line 1629), `self.ruler_cont.bind("<Configure>", lambda e: self._redraw_pixel_rulers())` fires synchronously on container resize *before* `cont_canvas`'s debounced `self._cont_resize_job = self.after(15, ...)` runs `_on_as_viewport_resized()`.
   - In `ui/mixins/all_script_view.py` (`_on_as_viewport_resized`, lines 832–833; `_render_continuous_view`, lines 1616–1617), `self._redraw_pixel_rulers()` runs synchronously immediately after `_layout_as_visible_cards()`, before Tk's idle geometry pass updates `card.win_id` width, `body_wrap` (`dual_w`), `txt_source`, and `txt_body.winfo_rootx()`.
   - In `ui/dual_view.py` (`DualViewController._sync_all_script_after_dual_toggle`, lines 244–262; `_sync_pool_cards`, lines 967–995), toggling Dual ON/OFF while in `All Script` updates card layout without scheduling a post-layout ruler redraw.
   - In `misora.py` (`MisoraApp._redraw_pixel_rulers`, lines 8265–8281), `vis_cards.values()` picks an unvalidated card without checking `bound_box_idx`, `winfo_width() > 1`, or `winfo_rootx() >= self.ruler_cont.winfo_rootx()`, and computes offset using `cget("bd") or 1` instead of `bd + highlightthickness + padx`.
   - **Critical test constraints discovered:**
     - `tests/test_mod_10_ui_mixins_all_script_view_extract.py` (lines 85–87) enforces exact **55 callables** on `AllScriptViewMixin`, and lines 144–148 forbid `.after`, `.after_idle`, or `.after_cancel` calls inside `ui/mixins/all_script_view.py`. Therefore, coalesced `after_idle` scheduling MUST live on `MisoraApp` in `misora.py` (just like `_redraw_pixel_rulers`).
     - `tests/test_stab_w2_03_t08b1_narrow_reachability.py` (lines 445–451) asserts that `misora.py` contains **exactly 4 `winfo_ismapped()` calls across 3 source lines**, all inside `_redraw_pixel_rulers`. We must preserve that exact count.

2. **Bottom Dock Right-Bar Ordering:**
   - In `ui/mixins/bottom_dock.py` (lines 390–431), `_sync_bottom_dock_right_controls()` already unpacks `(btn_restore, btn_mecab, sep, btn_collapse, btn_popout)` and repacks right-to-left (`btn_collapse` → `sep` → `btn_popout` → `btn_restore` → `btn_mecab`), and is invoked by `_build_bottom_dock`, `_switch_bottom_tab`, and `DualViewController._set_active` / `on_mode_changed`.
   - We will verify `_toggle_bottom_dock` and all Dual/tab transitions in live Tk, ensuring `_sync_bottom_dock_right_controls()` runs after any dock state transition if needed and passes live-Tk X-coordinate assertions across resize, Dual ON/OFF, and tab switches.

---

## Proposed Changes

### 1. `misora.py`
- **`MisoraApp.__init__`** (near `_cont_resize_job` at line 599): initialize `self._pixel_ruler_redraw_job: Optional[str] = None`.
- **`MisoraApp._teardown_app_resources`** (line 1117): add `"_pixel_ruler_redraw_job"` to the `after_cancel` cleanup tuple so `weakref.ref(app)()` cleanly resolves to `None`.
- **Add `MisoraApp._schedule_pixel_ruler_redraw(self) -> None`** (above `_redraw_pixel_rulers` at line 8254):
  - Guard against `getattr(self, "_is_closing", False)` and `not self.winfo_exists()`.
  - Cancel any pending `self._pixel_ruler_redraw_job` via `after_cancel` and reschedule a single `self.after_idle(...)` callback that clears `_pixel_ruler_redraw_job` and invokes `self._redraw_pixel_rulers()`.
- **Update `MisoraApp._redraw_pixel_rulers(self)`** (lines 8265–8281):
  - Keep the exact 4 `winfo_ismapped()` calls across 3 source lines inside `_redraw_pixel_rulers`.
  - Select `first_txt` deterministically from `sorted(vis_cards.items())` where `c`, `c.winfo_exists()`, `getattr(c, "bound_box_idx", None) is not None`, `c.txt_body.winfo_exists()`, `c.txt_body.winfo_width() > 1`, `c.txt_body.winfo_ismapped()`, and `c.txt_body.winfo_rootx() >= self.ruler_cont.winfo_rootx()`.
  - Compute `x0_cont` as `(first_txt.winfo_rootx() - self.ruler_cont.winfo_rootx()) + int(first_txt.cget("bd") or 0) + int(first_txt.cget("highlightthickness") or 0) + int(first_txt.cget("padx") or 8)` (matching `txt_body`'s `bd=0, highlightthickness=1, padx=8`).
- **`MisoraApp._on_toggle_column_ruler`** (line 2910): when `visible` is `True`, also call `self._schedule_pixel_ruler_redraw()`.

### 2. `ui/mixins/panels.py`
- Line 1629: change `self.ruler_cont.bind("<Configure>", lambda e: self._redraw_pixel_rulers())` to `self.ruler_cont.bind("<Configure>", lambda e: self._schedule_pixel_ruler_redraw())`.

### 3. `ui/mixins/all_script_view.py`
- Do **not** add any new callable to `AllScriptViewMixin` (preserve 55 callables) and do **not** call `.after`/`.after_idle`/`.after_cancel` directly.
- At the end of `_layout_as_visible_cards()` (after line 1375): invoke `sched = getattr(self, "_schedule_pixel_ruler_redraw", None); if callable(sched): sched()`.
- In `_on_as_viewport_resized()` (line 833) and `_render_continuous_view()` (line 1617): invoke `self._schedule_pixel_ruler_redraw()` when present (falling back to `self._redraw_pixel_rulers()` for minimal test doubles).

### 4. `ui/dual_view.py`
- In `DualViewController._sync_all_script_after_dual_toggle()` (lines 244–262), `_set_active()` (lines 406–469), and `_sync_pool_cards()` (lines 967–995): call `sched = getattr(app, "_schedule_pixel_ruler_redraw", None); if callable(sched): sched()` after updating Dual layout / pool cards.

### 5. `ui/mixins/bottom_dock.py`
- Verify in live Tk that `_sync_bottom_dock_right_controls()` maintains `btn_bottom_collapse` at the far-most right (`[MeCab] [↺] | [v/^]`) across Dual ON/OFF, tab switches (`raw`, `quick_edit`, `debug_console`, `raw_text`), dock collapse/expand (`_toggle_bottom_dock`), and window resize. Call `_sync_bottom_dock_right_controls()` in `_toggle_bottom_dock()` if needed, or confirm deterministic repack order holds across all paths.

### 6. `tests/test_pa02b_live_tk.py`
- Add `test_07_all_script_dual_ruler_alignment_and_bottom_dock_order_on_resize`:
  - Open a multi-box v2 script, enable `All Script` (`var_continuous_view=True`) and `Dual` (`btn_dual_view.invoke()`), pump `update_idletasks()` / `update()` until pending resize/redraw jobs complete.
  - Assert `ruler_cont`'s `0` tick canvas item aligns within `<= 2px` of the topmost visible card's `txt_body` left text origin (`txt_body.winfo_rootx() + bd + highlightthickness + padx`), and assert `btn_bottom_collapse.winfo_rootx() > bottom_dock_ctrl_sep.winfo_rootx() > btn_restore_dialogue_box.winfo_rootx() > btn_raw_text_mecab.winfo_rootx()`.
  - Resize from `1280x800+40+40` to `1600x900+40+40` (simulating maximize), pump `update_idletasks()` / `update()` (draining `_cont_resize_job` and `_pixel_ruler_redraw_job`), and re-assert both the `<= 2px` `ruler_cont` `0` alignment and the Bottom Dock right-bar ordering.
  - Toggle Dual OFF → ON and cycle tabs (`quick_edit` → `raw` → `debug_console` → `quick_edit`), verifying `ruler_cont` `0` alignment in both Dual OFF and Dual ON and deterministic `[v]` far-right placement.
  - Assert `weakref.ref(app)()` is `None` after `destroy()` + `gc.collect()`.

---

## Verification Plan (Executed After `Proceed`)

Run with `py -3.12 -B -W error::SyntaxWarning`:
1. All **31 headless CI suites** listed in `.github/workflows/ci-headless.yml` (lines 122–153).
2. Live-Tk & ruler suites:
   - `tests.test_pa02b_live_tk`
   - `tests.test_v15_s02_fonts_ruler_metrics`
   - `tests.test_p3_s17_pixel_rulers`
   - `tests.test_stab_w2_03_t08b1_narrow_reachability` (guards `_redraw_pixel_rulers` `winfo_ismapped()` invariant)
3. Verify zero new `.pyc` files (`pre_pyc_count == post_pyc_count == 158`), `__version__ == "1.4.15.38"`, `docs/architecture/MISORA_SYMBOL_INDEX.md` untouched, and clean `git status` diff limited strictly to the authorized files.
