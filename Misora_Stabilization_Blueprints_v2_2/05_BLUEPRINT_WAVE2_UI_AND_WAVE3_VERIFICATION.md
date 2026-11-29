# WAVE 2 BLUEPRINT (UI & LIFECYCLE) & WAVE 3 VERIFICATION POLICY (`STAB-W2-01`..`STAB-W3-01`)

**Wave 2 Objective:** Close all 7 canonical UI/lifecycle entries (`T-03`, `T-08a` startup geometry + Win32 x64 `HMONITOR`, `T-08b-1` narrow reachability, `winfo_ismapped` watch, and `MAP-046` disposition) while strictly honoring Feature Freeze (ZERO ribbon redesign, ZERO optional compaction).  
**Wave 3 Policy:** Strictly `VERIFICATION-ONLY` behind a separate post-Wave-2 Project Lead charter (`ZERO` code deletion authorized here).  
**Exact Canonical Entries Covered:** Wave 2 (`MAP-040`..`MAP-046`, 7 entries) + Wave 3 (`MAP-050`..`MAP-056`, 7 entries) + `STAB-EXTRA-03`.

---

## `STAB-W2-01` — `T-03`: All Script Stale Purple Highlight

**Exact Canonical IDs:** `MAP-040` (primary pre-mutating callers — symptom `CONFIRMED` across Windows repros; `_selected_boxes` DISPROVEN), `MAP-041` (secondary pool-card reuse watch — probe before patching!).

### Technical Fix Designs
1. **Pre-Flight Probe for `MAP-041` (`misora.py:12041-12060, 12114-12220`):** Probe both `_bind_as_pool_card()` (already calls `_apply_as_card_visual_state()`) AND reused cards in `_layout_as_visible_cards()` (`L12202-12206`, skipping `_bind_as_pool_card()` when `force_rebind=False`).
2. **Primary Callers + Lock-Toggle Caller (`MAP-040`):** Audit `on_next_box`, `on_prev_box`, `_navigate_pinned_speaker`, `_jump_to_speaker`, plus `_on_toggle_card_lock` (`misora.py:13424-13432` -> `L13467`); audit-only on `L13025`/`L13430` unless probe proves a bug.
3. **Single Data-Driven Visual Invariant (Box 0 & Reuse Safe):**
   - Active predicate: `is_active = (not getattr(self, "is_box0_active", False)) and (b_idx == self.current_box_idx)`.
   - Always use `is not None` for index checks (NEVER `if old_idx:`).
   - Track `self._as_highlighted_idx: Optional[int] = None`, resetting to `None` on `_clear_card_registry()`, `_render_continuous_view()`, `open_file()`, `close_file()`, `_clear_editor_to_empty_state()`, and view toggles.
   - Lightweight O(1) sweep over `self._as_visible_cards` (~10–15 cards) in `_sync_as_active_highlight()` so mathematically **at most 1 visible card** holds purple styling (and **0 cards** when `is_box0_active == True`), and sync reused cards in `_layout_as_visible_cards()`.
4. **Scope Lock:** Zero `T-10` hover/multi-selection feature work.

### Required TDD & Windows QA
- New regression test file `tests/test_stab_w2_01_t03_all_script_highlight.py`; regression suites `test_v15_s03`, `test_v15_s10`, `test_v15_s11c`; mandatory Windows manual QA re-running original `T-03` repros.

---

## `STAB-W2-02` — `T-08a` Open Sub-Item (Startup Geometry) & Win32 x64 `HMONITOR`

**Exact Canonical IDs:** `MAP-042` (`T-08a` startup geometry clamping), `MAP-044` (`_get_monitor_work_area()` missing 64-bit Win32 `ctypes` prototypes).

### Technical Fix Designs
1. **`MAP-042` (`misora.py:734-763, 2417-2512, 3067`):**
   - Backward-compatible signature: optional `work_area: Optional[Tuple[int, int, int, int]] = None` (defaults to `(0, 0, screen_w, screen_h)`).
   - Signed Tk offset parsing (`+-N` vs `-N`): preflight MUST inspect existing `sanitize_window_geometry()` tests (including `test_s9c_workspace_safety.py`, e.g., `"800x600-10-10"`) so existing assertions do NOT regress while `"1936x1048+-8+-8"` parses, clamps, round-trips (`L3067`), and is idempotent.
   - Center-point monitor selection (`_get_work_area(x + w // 2, y + h // 2, fallback_widget=self)`) to prevent DWM `-8` left-monitor teleportation.
   - Clamp size first (`w, h`), then `(x, y)` inside `work_area` with `y >= work_top` enforced last; guard `_deferred_restore()` re-clamp with `if self.state() == "normal":`.
2. **`MAP-044` (`misora.py:7132-7167`):** Verify return tuple and `None`-fallback of `_get_work_area()` (`misora.py:202`), then delegate `_get_monitor_work_area(x, y)` directly to `_get_work_area()` (using private `ctypes.WinDLL("user32")`).

### Required TDD & Windows QA
- New regression test file `tests/test_stab_w2_02_t08a_geometry_win64.py` (including behavioral 64-bit `HMONITOR > 2**32` test); regression suites `test_t08a`, `test_t01`, `test_v15_s05`, `test_s9c`; mandatory Windows dual-monitor manual QA.

---

## `STAB-W2-03` — `T-08b-1` Narrow Reachability, `winfo_ismapped` Watch & `MAP-046` Disposition

**Exact Canonical IDs:** `MAP-043` (`T-08b` snap-half ~960px reachability), `MAP-045` (**5 source lines, 6 `winfo_ismapped()` call expressions**), `MAP-046` (`T-06b` / `Q-04.1.2/3` coverage watch).

### Technical Fix Designs
1. **`MAP-043` (`misora.py:2121-2125, 9092-9132`):**
   - Primary fix (strict Feature Freeze — ZERO ribbon redesign, ZERO label/icon compaction): in `_build_status_bar()`, pack `btn_save` FIRST (`side="right"`), then `btn_revert` (`side="right"`), then `cb_sync_xuat` (`side="right"`), and pack `lbl_status` LAST (`side="left", fill="x", expand=True`, `width=1, anchor="w"`). Apply critical-first pack priority to top header bar (`All Script` / `Preview`).
   - Secondary fix (`minsize`): check tests for assertions on `980`; lower `minsize` safely per empirical measurements at 100% & 125% DPI.
2. **`MAP-045` (`misora.py:10778, 13756 [2 calls], 13767, 13770, 23597`):** Exact count is 5 lines / 6 calls (`00_AUDIT_SUMMARY.md` erratum mislabeled `13770` twice). KEEP `winfo_ismapped()` on `L13756, 13767, 13770` (`_redraw_pixel_rulers`); probe `L10778` and `L23597` under withdrawn root before deciding whether to switch or close verified-safe.
3. **`MAP-046`:** Record explicit coverage disposition (`T-06b` remains `DEFERRED` under Feature Freeze; `Q-04.1.2/3` remains `MANUAL-PENDING`).

### Required TDD & Windows QA
- New regression test file `tests/test_stab_w2_03_t08b1_narrow_reachability.py`: realized headless `root.update()` bbox tests at **`946x720`** (100% DPI) AND **`768x720`** (125% DPI) with a 200-char status message; regression suites `test_v15_s04`, `test_p3_s13`, `test_p3_s14`; mandatory Windows Win+Left/Right manual QA at 100% & 125% DPI.

---

## `STAB-W3-01` (OPTIONAL — SEPARATE POST-WAVE-2 CHARTER REQUIRED) — Conservative Dead Code Verification

**Exact Canonical IDs:** `MAP-050`, `MAP-051`, `MAP-052`, `MAP-053`, `MAP-054`, `MAP-055`, `MAP-056`, plus `STAB-EXTRA-03`.  
**BINDING LOCK:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. **ZERO** deletion is authorized here.

### Reconciled Classification Matrix (Verbatim from `MASTER_AUDIT_MAP.md @ 63035967` + Source Errata)
1. **Candidates Eligible ONLY Under a Separate Post-Wave-2 Cleanup Charter** *(after fresh `git grep -w` across production, `tests/`, `.bat`, and dynamic `getattr`/`after`/`bind`/`command=`)*:
   - `MAP-050` (4 misleading production methods ONLY): `core/xunity_sync.py:188 clear_jp_keys` *(confirm zero test/public callers)*; `misora.py:10632 _copy_single_card_dialogue`, `10681 _on_cont_mousewheel`, `10689 _resize_cont_canvas`.
   - `MAP-051`: `_ReplaceRowProxy` (`misora.py:1604-1630, 5224` — ONLY if `git grep -w row_replace` across `tests/` returns zero active callers).
   - `STAB-EXTRA-03`: No-op `finally` (`if ...: pass`) in `XuatCleanupDialog` (`misora.py:22447-22450`).
2. **DEFERRED TO `DEF-10` (DO NOT DELETE IN WAVE 3):**
   - `MAP-050` (remaining 8 passive production methods).
   - `MAP-053`: 5 obsolete `assets/preview_frames.py:200-392` exports.
   - `MAP-054`: ZA +9 passive helpers (`core/logger.py`, `core/undo_journal.py`, `core/xunity_sync.py:173 register_jp_keys`). **ERRATUM:** `core/xuat_index.py:488 build_xuat_index_async` is **LIVE** (imported at `misora.py:72, 134`) and REMOVED from dead-code candidates.
   - `MAP-055`: `apply_ngui_wrapper` dead branch (`misora.py:7634-7639`) + unused imports/dead-stores.
3. **RECONCILED DOC ERRATUM (ZERO CODE/IMMUTABLE EDITS):**
   - `MAP-056`: Exact AST report split is `489 test_* / 12 production` (`501` total; `C-19`).
4. **PERMANENTLY PROTECTED — NEVER DELETE (Add Guard Test):**
   - `MAP-052`: `has_jp_key` (`core/xunity_sync.py:184-186`) & `clear_icon_cache` (`assets/icon.py:235`).
   - Plus test-only APIs `find_and_update` (`MAP-022`, `core/xunity_sync.py:262`), `clone_boxes` (`core/story_ast.py:942`), and LIVE `build_xuat_index_async` (`core/xuat_index.py:488`).
