# WAVE 2 BLUEPRINT (UI & LIFECYCLE) & WAVE 3 VERIFICATION POLICY (`1.4.15.12` – `1.4.15.15`)

**Wave 2 Objective:** Resolve all 3 remaining ACTIVE functional UI/lifecycle bugs (`T-03`, `T-08a` startup geometry + Win32 x64 ctypes, and `T-08b-1` snap-half reachability) while strictly respecting Feature Freeze (zero ribbon redesign, zero hover/selection feature work).  
**Wave 3 Policy:** Strictly verification-only / opt-in behind a separate post-Wave-2 Project Lead charter.  
**Canonical Entries Covered:** Wave 2 (`MAP-040`..`MAP-046`, 7 entries) + Wave 3 (`MAP-050`..`MAP-056`, 7 entries).

---

## Session 12 — `STAB-W2-01` (Target `v1.4.15.12`) — `T-03`: All Script Stale Purple Highlight

**Canonical ID:** `MAP-040` (`T-03`, ACTIVE — symptom CONFIRMED across 8 Windows repros; root cause `SOURCE-OBSERVED`; `_selected_boxes` hypothesis DISPROVEN).

### Verified Root Cause & Secondary Vectors
- **Primary Root Cause (`misora.py:13410, 13388, 13349/13360, 7017, 14793 -> 12459 -> 12094`):** Four navigation callers mutate `self.current_box_idx = target_idx` BEFORE calling `_focus_continuous_box(target_idx)`. Inside `_focus_continuous_box()`, `old_idx = self.current_box_idx` equals `target_idx`, so the unhighlight branch for the previously highlighted card is skipped, leaving stale purple highlight behind.
- **Secondary Vectors (`misora.py:13025, 13430`, and `_bind_as_pool_card` `L12041-12060`):**
  - Recycled pool cards in `_bind_as_pool_card()` do not unconditionally re-apply/reset active vs inactive styling from data state (`box_idx == self.current_box_idx`).
  - Additional state-transition paths at `L13025` and `L13430` can drift from the visually highlighted card index.

### Technical Fix Design
1. **Single Data-Driven Visual Contract:**
   - Track the *visually highlighted* box index separately (e.g., `self._cont_highlighted_box_idx: Optional[int]`) from `self.current_box_idx`, so unhighlighting NEVER depends on whether a caller mutated `self.current_box_idx` early.
   - Implement a single helper `_sync_continuous_active_highlight(target_idx)` that:
     - Unhighlights `self._cont_highlighted_box_idx` (if different and currently bound in pool),
     - Highlights `target_idx` (if currently bound in pool),
     - Updates `self._cont_highlighted_box_idx = target_idx`.
2. **Pool-Card Recycle Invariant (`_bind_as_pool_card` `L12041-12060`):**
   - Every time a pooled card is bound to `box_idx`, unconditionally apply active purple style iff `box_idx == self.current_box_idx` and inactive neutral style otherwise (zero stale visual state surviving widget recycling).
3. **Caller Audit:** Audit all 4 primary callers (`13410`, `13388`, `13349/13360`, `7017`, `14793`) plus `13025`, `13430`, and box-0 boundary edge cases (`target_idx == 0` falsiness traps!).
4. **Scope Lock:** Do NOT implement `T-10` hover/multi-selection highlight (strictly deferred).

### Likely File Allowlist
- `misora.py` (strictly All Script continuous-card focus/highlight and pool-bind paths)
- New regression test file `tests/test_stab_w2_01_t03_all_script_highlight.py`
- Governance/doc closeout files + N-4 follow-up.

### Required TDD & Windows QA
- Headless TDD: rapid Prev/Next/Jump/Click/Box-0/Scroll-Recycle transitions leave **at most 1** card in active purple style, always matching `self.current_box_idx`.
- Regression suites: `test_v15_s03_all_script_preview_paste.py`, `test_v15_s10_all_script_quick_edit.py`, `test_v15_s11c_quick_edit_unified.py`.
- **Mandatory Windows Manual QA:** Reproduce all 8 original `T-03` Windows steps (including rapid keyboard nav, clicking distant cards, scrolling across pool recycle boundaries, and returning to Box 0).

---

## Session 13 — `STAB-W2-02` (Target `v1.4.15.13`) — `T-08a` Open Sub-Item (Startup Geometry) & Win32 x64 ctypes

**Canonical IDs:** `MAP-041` (P2), `MAP-044` (P2 conditional — Windows x64 multi-monitor), `MAP-045` (P2), `MAP-046` (P2).

### Technical Fix Designs

1. **`MAP-041` — Regex in `sanitize_window_geometry()` Rejects Windows `+-N` Offsets (`misora.py:738-740, 3067`):**
   - **Root Cause:** Tk on Windows emits geometries like `"1936x1048+-8+-8"` (maximized/snapped/left-monitor offsets); the current regex rejects `+-` and returns the raw geometry unclamped.
   - **Fix:** Support signed Tk offsets `([+-]-?\d+)([+-]-?\d+)` (parsing `+-8` cleanly as `-8`, `++8` or `+8` as `+8`, `--8` rejected/handled safely), matching canonical Tk geometry syntax.

2. **`MAP-045` — Clamping Uses Primary Screen Only, Ignoring Taskbar & Secondary Monitors (`misora.py:749-757`):**
   - **Fix:** Replace `winfo_screenwidth()`/`winfo_screenheight()` primary-only clamping with monitor work-area clamping via `_get_work_area(x, y)` (already hardened with Win32 x64 prototypes in `T-08a` tooltip scope!).
   - Preserve valid negative coordinates on secondary monitors left/above primary, while clamping off-screen / disconnected-monitor coordinates cleanly into the nearest valid monitor work area (respecting taskbar bounds).

3. **`MAP-046` — Startup Clamping Not Re-Applied After `deiconify()` (`misora.py:2420-2425, 2456-2514`, `_deferred_restore`):**
   - **Fix:** Re-validate/re-clamp window geometry once after `deiconify()` / window manager placement settles in `_deferred_restore()` (without fighting user-maximized state or causing visible flicker).

4. **`MAP-044` — `_get_monitor_work_area()` Missing 64-Bit Win32 `ctypes` Prototypes (`misora.py:7132-7168`):**
   - **Root Cause:** `MonitorFromPoint` and `GetMonitorInfoW` lack explicit `argtypes`/`restype` (defaulting to 32-bit `c_int`, truncating 64-bit `HMONITOR` handles on Windows x64 speaker autocomplete popups).
   - **Fix:** Consolidate `_get_monitor_work_area()` to delegate directly to the already-prototyped `_get_work_area()` helper (single source of truth for Win32 `HMONITOR` / `MONITORINFO` with `ctypes.wintypes.HANDLE` / `c_void_p` prototypes — eliminating duplicate ctypes definitions).

### Likely File Allowlist
- `misora.py` (strictly `sanitize_window_geometry`, `_deferred_restore`, `_get_monitor_work_area`)
- New regression test file `tests/test_stab_w2_02_t08a_geometry_win64.py`
- Governance/doc closeout files + N-4 follow-up.

### Required TDD & Windows QA
- Unit tests:
  1. `"1936x1048+-8+-8"` parses and clamps cleanly without returning raw unclamped geometry.
  2. Valid secondary monitor negative coordinates (e.g., `x = -1200` within mocked monitor work area `(-1920, 0, 0, 1040)`) are preserved; disconnected monitor coordinates (`x = -5000`) clamp onto primary work area.
  3. Post-`deiconify()` `_deferred_restore` path applies clamping.
  4. `_get_monitor_work_area()` uses explicit 64-bit `HMONITOR` prototypes (`c_void_p` / `wintypes.HMONITOR`, never default `c_int`).
- Regression suites: `test_t08a_tooltip_clamping.py`, `test_t01_empty_state_overlay.py`, `test_v15_s05_speaker_console_about.py`.
- **Mandatory Windows Manual QA:** Multi-monitor launch, disconnected secondary monitor simulation, taskbar clamping, and speaker autocomplete positioning on secondary monitor.

---

## Session 14 — `STAB-W2-03` (Target `v1.4.15.14`) — `T-08b-1` Snap-Half ~960 px Reachability & `winfo_ismapped` Watch

**Canonical IDs:** `MAP-042` (`T-08b`, ACTIVE — symptom CONFIRMED), `MAP-043` (P3/P4 watch — 5 remaining `winfo_ismapped()` calls).

### Technical Fix Designs

1. **`MAP-042` — `minsize(980, 620)` & Non-Wrapping Pack Order Clipping Save/Revert at ~960 px (`misora.py:2123, 9104-9128, 5709`):**
   - **Root Cause:** Minimum width `980 px` exceeds Windows 1080p half-screen snap (`960 px`), and left-to-right non-wrapping pack order clips `Save File / Patch Bundle`, `Revert Box`, and `All Script / Preview` controls on narrow windows (especially at 125% DPI).
   - **Narrow Fix Design (Strictly `T-08b-1` — NO `T-08`/`T-09` Ribbon Redesign):**
     - Lower `minsize` width safely (e.g., `minsize(880, 600)` or `minsize(900, 600)` — verify exact minimum usable floor in headless/Windows tests) so 960 px snap-half fits without horizontal clipping.
     - Reorder pack priority (`side=tk.RIGHT` critical action buttons packed before flexible/expandable center spacers or compact padding/width adjustments) so `Save File / Patch Bundle`, `Revert Box`, and `All Script / Preview` are NEVER pushed off-screen at `960 px` width.
   - **Invariant:** Preserve all existing widget attributes, shortcuts, and layout tests (`test_v15_s04_layout_drawer_controls.py`, `test_p3_s13_ribbon_shortcuts.py`, `test_p3_s14_toolbar_search_ui.py`).

2. **`MAP-043` — Audit of 5 Remaining `winfo_ismapped()` Calls (`misora.py:10778, 13756, 13767, 13770, 23597`):**
   - **Verified Fact:** NOT a dual-pack `T-01` bug (`L10778` & `L23597` are idempotent re-packs; `L13756/13767/13770` are intentional unmapped ruler-offset fallbacks).
   - **Action:** Verify each site explicitly; only switch `L10778` / `L23597` to `winfo_manager()` if proven cleaner and zero-risk, otherwise document verified-safe and close `MAP-043`.

### Likely File Allowlist
- `misora.py` (strictly `minsize` + critical toolbar/action pack order + audited `MAP-043` site if needed)
- New regression test file `tests/test_stab_w2_03_t08b1_narrow_reachability.py`
- Governance/doc closeout files + N-4 follow-up.

### Required TDD & Windows QA
- Headless geometry/bbox test at `960x720` proving `Save File / Patch Bundle`, `Revert Box`, and `All Script / Preview` have positive width and `x + width <= window_width`.
- **Mandatory Windows Manual QA:** Win+Left / Win+Right snap-half on 1920x1080 at **100% DPI** and **125% DPI** confirming all critical action controls are visible and clickable.

---

## Session 15 — `STAB-W3-01` (Target `v1.4.15.15`, OPTIONAL — SEPARATE CHARTER REQUIRED) — Conservative Dead Code Verification & Selective Cleanup

**Canonical IDs:** `MAP-050`, `MAP-051`, `MAP-052`, `MAP-053`, `MAP-054`, `MAP-055`, `MAP-056` (7 entries).

### Binding Safety Lock
- **Status:** `VERIFICATION-ONLY` — **ZERO code deletion is authorized by this blueprint.**
- **Execution Prerequisite:** Only after Waves 0–2 (`1.4.15.1` – `1.4.15.14`) are complete and stable, the Project Lead may issue a separate explicit cleanup charter.

### Classification Matrix (When / If Separate Charter Is Issued)
1. **Candidate for Selective Removal (Misleading / No-Op Hygiene ONLY):**
   - `MAP-050` (4 misleading methods ONLY): `core/xunity_sync.py:188 clear_jp_keys`; `misora.py:10632 _copy_single_card_dialogue`, `10681 _on_cont_mousewheel`, `10689 _resize_cont_canvas`. *(Re-verify 0 repo-wide references + 0 dynamic `getattr` calls at fresh HEAD before touching.)*
   - `MAP-051`: `_ReplaceRowProxy` (`misora.py:1604-1630, 5224`, write-only `self.row_replace` masquerading as Tk widget API).
   - `MAP-054`: Copy-paste duplicate `if` branch in `apply_ngui_wrapper()` (`misora.py:7633-7638`).
   - `MAP-056`: No-op `finally` (`if ...: pass`) in `XuatCleanupDialog` (`misora.py:22447-22450`).
2. **DEFER TO `DEF-10` (DO NOT DELETE IN WAVE 3):**
   - `MAP-050` (remaining 8 passive production methods).
   - `MAP-052` (passive unreferenced core helpers in `core/logger.py`, `core/undo_journal.py`, `core/xunity_sync.py:173 register_jp_keys`; keep `misora.py:10886 _push_undo`).
   - `MAP-053` (5 retired re-exports in `assets/preview_frames.py` + `core/xuat_index.py:488 build_xuat_index_async`).
3. **PERMANENTLY PROTECTED — NEVER DELETE:**
   - `MAP-055`: `assets/icon.py:235 clear_icon_cache` (actively used by 4 tests).
   - Plus verified test-only APIs: `has_jp_key`, `find_and_update`, `clone_boxes`.
