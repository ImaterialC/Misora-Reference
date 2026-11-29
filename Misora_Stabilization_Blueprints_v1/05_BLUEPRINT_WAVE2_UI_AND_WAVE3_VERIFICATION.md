# WAVE 2 BLUEPRINT (UI & LIFECYCLE) & WAVE 3 VERIFICATION POLICY (`STAB-W2-01`..`STAB-W3-01`)

**Wave 2 Objective:** Close all 7 canonical UI/lifecycle entries (`T-03`, `T-08a` startup geometry + Win32 x64 `HMONITOR`, `T-08b-1` narrow reachability, `winfo_ismapped` watch, and `MAP-046` disposition) while strictly honoring Feature Freeze.  
**Wave 3 Policy:** Strictly `VERIFICATION-ONLY` behind a separate post-Wave-2 Project Lead charter (`ZERO` code deletion authorized here).  
**Exact Canonical Entries Covered:** Wave 2 (`MAP-040`..`MAP-046`, 7 entries) + Wave 3 (`MAP-050`..`MAP-056`, 7 entries) + `STAB-EXTRA-03`.

---

## `STAB-W2-01` — `T-03`: All Script Stale Purple Highlight

**Exact Canonical IDs:** `MAP-040` (primary pre-mutating callers — symptom `CONFIRMED` across 8 Windows repros; `_selected_boxes` DISPROVEN), `MAP-041` (secondary pool-card reuse/binding watch — MUST probe before patching!).

### Technical Fix Designs
1. **Pre-Flight Probe for `MAP-041` (`misora.py:12041-12060, 12114-12220`):**
   - Note that `_bind_as_pool_card()` already calls `_patch_as_card_header()` -> `_apply_as_card_visual_state()`, whereas **reused cards** in `_layout_as_visible_cards()` (`L12202-12206`) with matching `(b_idx, b_uid)` skip `_bind_as_pool_card()` when `force_rebind=False`. Probe both paths first to confirm the exact failing trigger before patching.
2. **Primary Callers + Lock-Toggle Caller (`MAP-040`):**
   - Audit all navigation callers (`on_next_box`, `on_prev_box`, `_navigate_pinned_speaker`, `_jump_to_speaker`, plus `_on_toggle_card_lock` at `misora.py:13424-13432` -> `on_toggle_lock_current_box` `L13467`, and audit-only check on `L13025`/`L13430` without changing unless probe proves a bug).
3. **Single Data-Driven Visual Invariant (Box 0 & Reuse Safe):**
   - Define exact active predicate:
     `is_active = (not getattr(self, "is_box0_active", False)) and (b_idx == self.current_box_idx)`
   - Always use `is not None` for index checks (NEVER `if old_idx:` — prevents Box index `0` falsiness bug and cleanly distinguishes Box 0 metadata slot `-1` from dialogue box `0`!).
   - Track `self._as_highlighted_idx: Optional[int] = None` AND reset it to `None` in `_clear_card_registry()`, `_render_continuous_view()`, `open_file()`, `close_file()`, `_clear_editor_to_empty_state()`, and view toggles.
   - In `_sync_as_active_highlight(target_idx)`: perform a lightweight O(1) sweep over `self._as_visible_cards` (~10–15 visible cards) so mathematically **at most 1 visible card** can ever hold active purple styling (and **0 cards** when `is_box0_active == True`), and apply visual state sync on reused cards in `_layout_as_visible_cards()`.
4. **Scope Lock:** Zero `T-10` hover/multi-selection feature work.

### Required TDD & Windows QA
- New regression test file `tests/test_stab_w2_01_t03_all_script_highlight.py`:
  1. Rapid Prev/Next/Jump/Pinned-Speaker/Lock-Toggle transitions leave `<= 1` purple card matching `current_box_idx`.
  2. Switching to Box 0 (`is_box0_active == True`, `current_box_idx == 0`) leaves **0** dialogue cards highlighted purple.
  3. Scrolling an active card out of pool, advancing Next to an unbound card, and scrolling back leaves zero stale highlights.
  4. Tab switch / pool rebuild / empty state resets highlight state cleanly.
- Regression suites: `test_v15_s03_all_script_preview_paste.py`, `test_v15_s10_all_script_quick_edit.py`, `test_v15_s11c_quick_edit_unified.py`.
- **Mandatory Windows Manual QA:** Re-run all 8 original `T-03` Windows repro scenarios.

---

## `STAB-W2-02` — `T-08a` Open Sub-Item (Startup Geometry) & Win32 x64 `HMONITOR`

**Exact Canonical IDs:** `MAP-042` (`T-08a` startup geometry clamping), `MAP-044` (`_get_monitor_work_area()` missing 64-bit Win32 `ctypes` prototypes).

### Technical Fix Designs
1. **`MAP-042` — `sanitize_window_geometry()` & `_deferred_restore()` (`misora.py:734-763, 2417-2512, 3067`):**
   - **Backward-Compatible Signature:** Add optional `work_area: Optional[Tuple[int, int, int, int]] = None` parameter to `sanitize_window_geometry(geom_str, screen_w, screen_h, work_area=None)` (defaults to `(0, 0, screen_w, screen_h)` when `None`, so synthetic unit tests never depend on host monitor taskbar geometry).
   - **Signed Tk Offset Parsing (`+-N` vs `-N`):** Distinguish `+(-?\d+)` (left/top offset, allowing `+-8` -> `-8`) from `-(\d+)` (Tk right/bottom-edge offset) while rejecting malformed `--8`; always emit canonical `f"{w}x{h}+{x}+{y}"` and verify idempotency (`sanitize(sanitize(g)) == sanitize(g)`).
   - **Center-Point Monitor Selection (Anti-DWM `-8` Teleport Bug):** In `MisoraApp`, resolve `work_area` using the window's **center point** `_get_work_area(x + w // 2, y + h // 2, fallback_widget=self)` — NOT top-left `(x, y)` — so a Windows Aero-bordered window at `x = -8` on primary monitor `(0..1920)` is NOT teleported onto a left secondary monitor `(-1920..0)`!
   - **Clamp Order:** Clamp size first (`w = min(w, work_w)`, `h = min(h, work_h)`), then clamp `(x, y)` inside `(work_left, work_top, work_right, work_bottom)` with `y >= work_top` enforced last so title bar is never clipped off-screen.
   - **Maximized (`"zoomed"`) Guard in `_deferred_restore()`:** Re-clamp after `deiconify()` ONLY when `self.state() == "normal"` (NEVER shrink or un-maximize a `"zoomed"` window).
2. **`MAP-044` — Win32 x64 Prototype Consolidation (`misora.py:7132-7167`):**
   - Audit return tuple and `None`-fallback semantics of `_get_work_area()` (`misora.py:202`, already hardened in `T-08a` tooltip scope) vs `_get_monitor_work_area()`.
   - Delegate `_get_monitor_work_area(x, y)` directly to `_get_work_area(x, y, fallback_widget=self)` (using private `ctypes.WinDLL("user32")` rather than mutating global `ctypes.windll.user32` cache if `_get_work_area()` doesn't already use a private handle).

### Required TDD & Windows QA
- New regression test file `tests/test_stab_w2_02_t08a_geometry_win64.py`:
  1. `"1936x1048+-8+-8"` parses, clamps, round-trips through save/load (`L3067`), and is idempotent; `-8` (right-edge) vs `+-8` (negative left) handled distinctly; `--8` safely handled.
  2. Dual-monitor center-point test: `1000x800+-8+0` selects primary monitor `(0..1920)`, NOT left monitor `(-1920..0)`; valid left monitor `(-1200, 100)` preserved; disconnected monitor `(-5000, 100)` clamps to primary work area with `y >= work_top`.
  3. Post-`deiconify()` `_deferred_restore()` clamps `"normal"` windows and leaves `"zoomed"` windows untouched.
  4. **Behavioral 64-bit `HMONITOR` test:** Mock handle `> 2**32` (e.g., `0x1_0000_0042`) passes intact without 32-bit truncation.
- Regression suites: `test_t08a_tooltip_clamping.py`, `test_t01_empty_state_overlay.py`, `test_v15_s05_speaker_console_about.py`.
- **Mandatory Windows Manual QA:** Dual-monitor launch, disconnected secondary monitor simulation, taskbar clamping, maximized launch, and speaker autocomplete on secondary monitor.

---

## `STAB-W2-03` — `T-08b-1` Narrow Reachability, `winfo_ismapped` Watch & `MAP-046` Disposition

**Exact Canonical IDs:** `MAP-043` (`T-08b` snap-half ~960px reachability), `MAP-045` (5 remaining `winfo_ismapped()` calls), `MAP-046` (`T-06b` / `Q-04.1.2/3` coverage watch).

### Technical Fix Designs
1. **`MAP-043` — Primary Fix: Right-First Pack Priority in `_build_status_bar()` (`misora.py:2121-2125, 9092-9132`):**
   - **Verified Root Cause:** In `_build_status_bar()`, `self.lbl_status` is packed FIRST (`side="left"`, `L9102`) while `cb_sync_xuat`, `btn_revert`, and `btn_save` are packed LAST (`side="right"`, `L9116-9127`), causing long status text to push critical Save/Revert buttons off-screen on narrow windows.
   - **Primary Fix (No `T-08`/`T-09` Ribbon Redesign):**
     - Pack `btn_save` FIRST (`side="right"`), then `btn_revert` (`side="right"`), then `cb_sync_xuat` (`side="right"`), and pack `lbl_status` LAST (`side="left", fill="x", expand=True`, with `width=1, anchor="w"`) so `lbl_status` truncates gracefully instead of pushing critical action buttons off-screen.
     - Audit top header bar (`All Script` / `Preview` controls) with the same pack-priority principle (critical controls packed before flexible spacers/truncated labels; optionally compact button padding/labels at narrow widths while preserving all existing widget attributes and shortcuts).
     - **Secondary Fix (`minsize`):** Check tests for any assertion on `980`; lower `minsize` safely (e.g., `minsize(800, 580)` or `minsize(880, 600)` per empirical widget width measurement at 100% and 125% DPI) so Windows snap-half never clips horizontally.
2. **`MAP-045` — Verified Disposition of 5 `winfo_ismapped()` Sites (`misora.py:10778, 13756, 13767, 13770, 23597`):**
   - **KEEP `winfo_ismapped()`** on `L13756, 13767, 13770` (`_redraw_pixel_rulers`, where `winfo_rootx()` requires mapped widgets).
   - Probe `L10778` (`_update_dialogue_select_box_ui`) and `L23597` (`TranslatorAssistantDialog._on_fetch_all`) explicitly; switch to `winfo_manager() != "pack"` only if probe confirms zero side effects, otherwise document verified-safe and close `MAP-045`.
3. **`MAP-046` — Explicit Coverage Disposition:**
   - Record explicitly in `OPEN_ISSUES.md` closeout that `T-06b` remains `DEFERRED` under Feature Freeze and `Q-04.1.2/3` remains `MANUAL-PENDING` (zero unauthorized scope expansion).

### Required TDD & Windows QA
- New regression test file `tests/test_stab_w2_03_t08b1_narrow_reachability.py`:
  1. Realized headless `root.update()` bbox tests at BOTH **`946x720`** (1080p 100% DPI snap-half client width) and **`768x720`** (125% DPI effective width) asserting `winfo_rootx() + winfo_width() <= root.winfo_rootx() + root.winfo_width()` and positive width for `btn_save`, `btn_revert`, and `All Script` / `Preview` controls even with a 200-character status bar message!
- Regression suites: `test_v15_s04_layout_drawer_controls.py`, `test_p3_s13_ribbon_shortcuts.py`, `test_p3_s14_toolbar_search_ui.py`.
- **Mandatory Windows Manual QA:** Win+Left / Win+Right snap-half on 1920×1080 at **100% DPI** and **125% DPI** confirming all critical action controls are visible and clickable.

---

## `STAB-W3-01` (OPTIONAL — SEPARATE POST-WAVE-2 CHARTER REQUIRED) — Conservative Dead Code Verification

**Exact Canonical IDs:** `MAP-050`, `MAP-051`, `MAP-052`, `MAP-053`, `MAP-054`, `MAP-055`, `MAP-056`, plus `STAB-EXTRA-03`.  
**BINDING LOCK:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. **ZERO** deletion is authorized by this blueprint.

### Reconciled Classification Matrix (Verbatim from `MASTER_AUDIT_MAP.md @ 63035967`)
1. **Candidates Eligible ONLY Under a Separate Post-Wave-2 Cleanup Charter** *(after fresh `git grep -w` across production, `tests/`, `.bat`, and dynamic `getattr`/`after`/`bind`/`command=`)*:
   - `MAP-050` (4 misleading production methods ONLY): `core/xunity_sync.py:188 clear_jp_keys` *(confirm zero test/public callers)*; `misora.py:10632 _copy_single_card_dialogue`, `10681 _on_cont_mousewheel`, `10689 _resize_cont_canvas`.
   - `MAP-051`: `_ReplaceRowProxy` (`misora.py:1604-1630, 5224` — ONLY if `git grep -w row_replace` across `tests/` returns zero active callers).
   - `STAB-EXTRA-03`: No-op `finally` (`if ...: pass`) in `XuatCleanupDialog` (`misora.py:22447-22450`).
2. **DEFERRED TO `DEF-10` (DO NOT DELETE IN WAVE 3):**
   - `MAP-050` (remaining 8 passive production methods).
   - `MAP-053`: 5 obsolete `assets/preview_frames.py:200-392` exports.
   - `MAP-054`: ZA +9 passive helpers (`core/logger.py`, `core/undo_journal.py`, `core/xunity_sync.py:173 register_jp_keys`). **CORRECTION: `core/xuat_index.py:488 build_xuat_index_async` is LIVE / imported at `misora.py:72, 134` — REMOVED from dead-code candidates!**
   - `MAP-055`: `apply_ngui_wrapper` dead branch (`misora.py:7634-7639`) + unused imports/dead-stores.
3. **RECONCILED DOC ERRATUM (ZERO CODE/IMMUTABLE EDITS):**
   - `MAP-056`: Exact AST report split is `489 test_* / 12 production` (`501` total; `C-19`).
4. **PERMANENTLY PROTECTED — NEVER DELETE (Add Guard Test):**
   - `MAP-052`: `has_jp_key` (`core/xunity_sync.py:184-186`) & `clear_icon_cache` (`assets/icon.py:235`).
   - Plus `find_and_update` (`MAP-022`), `clone_boxes`, and `build_xuat_index_async` (LIVE).
