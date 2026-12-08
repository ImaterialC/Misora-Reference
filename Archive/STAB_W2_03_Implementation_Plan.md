# STAB-W2-03 Implementation Plan — `T-08b-1` Narrow / Snap-Half Reachability (`MAP-043`), `winfo_ismapped()` Audit (`MAP-045`), and `MAP-046` Coverage Disposition

**Target Session:** `STAB-W2-03` (Final Slice of Wave 2)  
**Target Internal Version:** `1.4.15.17` *(project-specific four-part stabilization sequence `1.4.15.1`..`1.4.15.17`, NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED` per `DEC-01A` & `DEC-16`)*  
**Base Authority (Repo A `D:\Misora-Editor`):** Branch `main` @ `d2e8c9375c383fce777a739fb28ae67c1ffdcf5e` (`post-STAB-W2-02`)  
**Blueprint Authority (Repo B):** `Misora_Stabilization_Blueprints_v2_2/05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` (`STAB-W2-03`)  
**Planning Mode Status:** Strict Read-Only on `D:\Misora-Editor` (`git status --short --untracked-files=all` empty; `pre_pyc_count == post_pyc_count == 125`; zero edits/commits/bytecode in Repo A; all `%TEMP%` sandboxes cleaned up).

---

## Scope Lock & Allowlist

### Commit 1 Allowlist (EXACTLY 7 Files — Zero `core/*.py` Edits)
1. `__init__.py` (`__version__ = "1.4.15.17"`, pure `CRLF`)
2. `misora.py` (`MAP-043` & `MAP-045` ONLY, pure `CRLF`, `bare_CR == 0`)
3. `tests/test_stab_w2_03_t08b1_narrow_reachability.py` (`CREATE ONLY`, pure `CRLF`, `<= 1` shared real **MAPPED** `MisoraApp(restore_session=False, show_splash=False)` root at `+40+40` in `setUpClass`/`tearDownClass`, **EXACTLY `7`** focused isolated test methods -> projected `countTestCases() == 638`)
4. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
5. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD d2e8c9375c383fce777a739fb28ae67c1ffdcf5e; post-STAB-W2-03`; Wave 2 code-fixes COMPLETE with `T-03`/`T-08a`/`T-08b` `MANUAL-PENDING`; next planned work -> Wave 2 Windows Manual QA sign-off & optional `Wave 3 / STAB-W3-01` verification-only pending Project Lead charter)
6. `docs/project/OPEN_ISSUES.md` (pure `CRLF`; update `T-08b` / `MAP-043` as `CODE-FIXED / MANUAL-PENDING` keeping `T-08b` `Lifecycle: ACTIVE` until Windows snap-half QA sign-off, update `D.2`, resolve `MAP-045` with verified per-site disposition, and record explicit `MAP-046` disposition)
7. `CHANGELOG.md` (`[1.4.15.17]` — `STAB-W2-03 — Internal Stabilization Patch, NOT a Public Release`, pure `LF_only`)

### Step 2 (Post-Commit N-4, NO Version Bump)
- Run `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py` + `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

### Strictly Out of Scope (Feature Freeze Lock)
- Ribbon redesign (`T-08`), button label/icon compaction or text shortening (e.g., `Nav.TButton` `100px` buttons or `btn_save` text), reordering `gd_header` Row 1 (`test_v15_s04` invariant), removing/moving ribbon controls, `T-06b` close-project prompt changes, `Wave 3` dead-code verification/deletion (`MAP-050..056`, `DEC-20`), `core/**`, `assets/**`, `tools/**`, existing `tests/*.py`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 1. Mandatory Read-Only Preflight & Failing-First Probes

### 1.1 Repo A Baseline Verification (Observed Verbatim)
- **Branch / HEAD:** `main` / `d2e8c9375c383fce777a739fb28ae67c1ffdcf5e`
- **Working Tree:** Clean (`git -C D:\Misora-Editor status --short --untracked-files=all` returned empty)
- **`CREATE ONLY` Target Check:** `Test-Path D:\Misora-Editor\tests\test_stab_w2_03_t08b1_narrow_reachability.py -PathType Leaf` -> `False`
- **Bytecode Hygiene:** `pre_pyc_count == 125`
- **Symbol Index Check:** `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check` -> `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **Baseline Test Count:** `unittest.defaultTestLoader.discover('D:/Misora-Editor/tests').countTestCases()` -> `631`

| File | Bytes | `CRLF` | `LF_only` | `bare_CR` | Baseline SHA-256 |
|---|---:|---:|---:|---:|---|
| `__init__.py` | `56` | `2` | `0` | `0` | `5a43ebb7daf6d017474b232dd3348a4ebde8b56eae9609b0a4351727d6e82f4f` |
| `misora.py` | `1225876` | `26391` | `0` | `0` | `a00dc33fc7cd6b273b7a611e39a524b07f32e855d742ac247126812ea93f34d1` |
| `AGENTS.md` | `5212` | `0` | `46` | `0` | `05a20897d0152a11c185152c0a2d6b5b46a4bfc44496f55ca27b97c90367734d` |
| `PROJECT_STATE.md` | `6628` | `59` | `0` | `0` | `dea50c469e091f05ec589950f5da8de2534ee3265558b4d029fc9df52254a8e2` |
| `docs/project/OPEN_ISSUES.md` | `55752` | `231` | `0` | `0` | `aea3bdc1e15f3e92279e2896c9c7434fba2ba0802dc729e7b82c7f9d504e80b8` |
| `CHANGELOG.md` | `185666` | `0` | `972` | `0` | `6af533976439f6e8a0415ced9ec135c1667db9d0f26c6ccecef44317f10b352d` |

### 1.2 Targeted Live-Code & Existing-Test Greps (Observed Verbatim)
- **Live `winfo_ismapped` sites in `misora.py` (exact count: 5 source lines / 6 call expressions):**
  - `misora.py:11183`: `if not self.cb_dialogue_select.winfo_ismapped():` *(in `MisoraApp._update_dialogue_select_box_ui` @ `L11170`)*
  - `misora.py:14480`: `if self.txt_dialogue.winfo_ismapped() and self.ruler_clean.winfo_ismapped():` *(2 calls, in `MisoraApp._redraw_pixel_rulers` @ `L14475`)*
  - `misora.py:14491`: `(c.txt_body for c in vis_cards.values() if c and c.winfo_exists() and c.txt_body.winfo_ismapped()),` *(in `MisoraApp._redraw_pixel_rulers` @ `L14475`)*
  - `misora.py:14494`: `if first_txt is not None and self.ruler_cont.winfo_ismapped():` *(in `MisoraApp._redraw_pixel_rulers` @ `L14475`)*
  - `misora.py:25794`: `if not self.comp_frame.winfo_ismapped():` *(in `TranslatorAssistantDialog._on_fetch_all` @ `L25782`)*
- **Live `minsize` & layout lines in `misora.py`:**
  - `misora.py:2207`: `self.minsize(980, 620)` (`MisoraApp.__init__` @ `L2199`)
  - `misora.py:2115`: `_ProgressTaskManager._refresh_display()` (`L2131-2135` packs `status_progress_bar` with `side="left", padx=(4, 8), pady=4, after=lbl`)
  - `misora.py:5564`: `self.h_paned.add(self.left_frame, minsize=160, width=self._left_dock_width, stretch="never")`
  - `misora.py:5759`: `self.h_paned.add(right_frame, minsize=420, stretch="always")` -> internal `h_paned` floor = `160 + 420 + 6 (sashwidth) + 16 (outer padx=8) = 602px`
  - `misora.py:5788-5995`: `gd_header` Row 1 (`btn_lock_box`, `lbl_gd_title`, `lbl_box_counter`, `lbl_char_overflow`, `btn_next`, `btn_prev`, `btn_ai_prompt`, `btn_translate`, `view_group` [`cb_sel_box`, `cb_cont`, `cb_compiled`])
  - `misora.py:9282-9322`: `MisoraApp._build_status_bar()` (`action_bar`, `lbl_status`, `status_progress_bar`, `cb_sync_xuat`, `btn_revert`, `btn_save`)
  - `misora.py:18002`: `MisoraApp._toggle_dock_collapse()`
- **Existing Test Contracts (`tests/`):**
  - `tests/test_s8b4_ui_polishing.py::test_03_paned_window_minsizes` & `tests/test_p3_s15_selection_drawer_open.py::test_guard_1`: require `left_minsize >= 160` and `right_minsize >= 400` (`top >= 120`, `bottom >= 80`). Zero existing tests assert `minsize == (980, 620)`.
  - `tests/test_v15_s04_layout_drawer_controls.py::test_probe_1`: locks Row 1 X-order `view_group < btn_translate < btn_ai_prompt < btn_prev < btn_next < lbl_char_overflow < lbl_box_counter`.
  - `tests/test_p3_s14_toolbar_search_ui.py::test_probe_04`: checks `view_group`, `actions_bar`, `ribbon_frame`, `btn_player` `winfo_width() > 0` and `right <= top_view_right + 5` at `1280x720` and `960x720` with NGUI ribbon ON.
  - `tests/test_s8b1_notification_manager.py`, `tests/test_v15_s11_xuat_archiving_progress.py`, `tests/test_v15_s11b_scanner_save_preview.py`: check `lbl_status.cget("text")`, `status_progress_bar.winfo_manager()`, `btn_save.cget("text")` / `_tooltip`, and toast `place_info()` clearance; **zero** tests assert `btn_save < btn_revert < cb_sync_xuat`.

### 1.3 Failing-First Pre-Patch Empirical Probes (Verbatim @ `HEAD d2e8c937`, Mapped Root at `+40+40`)

#### Probe 1 (`MAP-043`): Realized BBoxes Before Patching
- **Baseline State:** `state: normal`, `ismapped: 1`, `minsize: (980, 620)`, `geom: 1280x820+40+40`, `h_paned left minsize: 160`, `right minsize: 420`.
- **At `1280x820` (dock expanded, no progress bar, `root=[48, 1328]`):**
  - `lbl_status`: `rx=66 w=40 right=106 reqw=40 mgr='pack' in_bounds=True`
  - `btn_save`: `rx=622 w=262 right=884 reqw=262 mgr='pack' in_bounds=True`
  - `btn_revert`: `rx=892 w=105 right=997 reqw=105 mgr='pack' in_bounds=True`
  - `cb_sync_xuat`: `rx=1009 w=297 right=1306 reqw=297 mgr='pack' in_bounds=True`
  *(Note: pre-existing `action_bar` had `btn_save < btn_revert < cb_sync_xuat` because `cb_sync_xuat` was packed `side="right"` first.)*
- **At `946x720` (dock expanded, 200-char status + active `status_progress_bar`):**
  - `realized=980x720+40+40` (`minsize(980, 620)` **REJECTED** `946x720`, `root=[48, 1028]`, `w=980`)
  - `lbl_status`: `rx=66 w=944 right=1010 reqw=1206 mgr='pack' in_bounds=True`
  - `status_progress_bar`: `rx=1284 w=26 right=1310 reqw=150 mgr='pack' in_bounds=False` (**OFF-SCREEN RIGHT**)
  - `cb_sync_xuat`: `rx=1009 w=297 right=1306 reqw=297 mgr='pack' in_bounds=False` (**OFF-SCREEN RIGHT**)
  - `btn_revert`: `rx=892 w=105 right=997`, `btn_save`: `rx=622 w=262 right=884`
- **At `768x720` (dock expanded, 200-char status + active `status_progress_bar`):**
  - `realized=980x720+40+40` (`minsize(980, 620)` **REJECTED** `768x720`, `root=[48, 1028]`, `w=980`)
  - Identical `action_bar` overflow: `status_progress_bar` (`in_bounds=False`) and `cb_sync_xuat` (`in_bounds=False`).
- **At `960x720` with NGUI Ribbon ON (pre-patch):**
  - `realized=980x720+40+40`, `top_view right: 1018`; `view_group w=104 right=591`, `actions_bar w=295 right=1012`, `ribbon_frame w=373 right=783`, `btn_player w=20 right=954`.
- **With Left Dock Collapsed (`_toggle_dock_collapse()`):**
  - At `946x720`: still forced to `realized=980x720+40+40`; `action_bar` still overflows (`status_progress_bar in_bounds=False`, `cb_sync_xuat in_bounds=False`); `gd_header` (`btn_lock_box rx=98`, `view_group rx=297 w=294 right=591`, `cb_cont w=98`, `cb_compiled w=87`, `lbl_box_counter rx=959 w=53 right=1012`).
  - At `768x720`: still forced to `realized=980x720+40+40`; `action_bar` still overflows.
  - **Expanded-dock `gd_header` overflow threshold (T-08 Feature Freeze boundary):** With `left_frame` expanded (`width=340`), `right_frame` only gets `~624px` at `946x720` (`view_group` squeezes from `294px` to `76px`/`104px`) and `~446px` at `768x720` (`view_group` squeezes to `76px`, clipping `cb_cont`/`cb_compiled`). Collapsing the left dock (`_toggle_dock_collapse()`) is required at narrow snap-half widths for full `All Script` / `Preview` width, and full multi-row header compaction at `<= 768px` belongs strictly to deferred `T-08` (out of scope).

#### Probe 2 (`MAP-045`): Withdrawn Root `winfo_ismapped() == 0` Behavior
- **`MisoraApp._update_dialogue_select_box_ui()` (`cb_dialogue_select`):**
  - Mapped (`var_select_box_mode=True`): `mgr: 'pack'`, `ismapped: 1` (or `0` before first map)
  - After `app.withdraw(); app.update_idletasks()`: `ismapped: 0`, `mgr: 'pack'` -> `not self.cb_dialogue_select.winfo_ismapped()` evaluates `True` and redundantly re-executes `.pack(after=self.lbl_gd_title)` on every call while withdrawn.
  - After `app.deiconify(); app.update()`: `ismapped: 1`, `mgr: 'pack'`.
- **`TranslatorAssistantDialog._on_fetch_all()` (`comp_frame`):**
  - After `dlg.withdraw(); dlg.update_idletasks()`:
    - Before 1st call: `comp_frame mgr='' ismapped=0`
    - After 1st call: `comp_frame mgr='pack' ismapped=0`
    - On 2nd call while withdrawn: `winfo_ismapped()` remains `0` despite `mgr == 'pack'`, redundantly re-running `.pack(fill="x", padx=14, pady=4, before=self.lbl_status)`.

---

## 2. Technical Design (`MAP-043`, `MAP-045`, `MAP-046`)

### Part A — `MAP-043` (`T-08b-1` Strictly Feature-Freeze-Compliant Pack-Priority & `minsize` Fix)
1. **`MisoraApp.__init__` (`misora.py:2207`):**
   - Lower `self.minsize(980, 620)` -> `self.minsize(720, 620)`.
   - Respects `h_paned`'s internal `602px` floor (`160` left + `420` right + `6` sash + `16` outer `padx=8`), while permitting both `946x720` (100% DPI snap-half) and `768x720` (125% DPI snap-half) cleanly.
   - **Verified true-`960x720` NGUI Ribbon ON check (`minsize(720, 620)`):** `realized=960x720+40+40`, `top_view right=998`; `view_group right=577`, `actions_bar right=992`, `ribbon_frame right=783`, `btn_player right=934` — all `<= 1003` (`test_p3_s14::test_probe_04` remains 100% green).
2. **`MisoraApp._build_status_bar` (`misora.py:9282-9323`):**
   - Pack critical right-side actions FIRST in pack priority:
     1. `self.btn_save.pack(side="right", padx=4)`
     2. `self.btn_revert.pack(side="right", padx=4)`
     3. `self.cb_sync_xuat.pack(side="right", padx=(8, 12))`
   - Pack `self.lbl_status` LAST as an expanding truncating `tk.Label`:
     - `tk.Label(..., width=1, anchor="w")`
     - `self.lbl_status.pack(side="left", fill="x", expand=True, padx=8, pady=6)`
   - Keep `self.status_progress_bar` packed initially (`side="left", padx=(4, 8), pady=4`) and `pack_forget()`ed after `lbl_status` (preserving `self.progress_bar = self.status_progress_bar`); when `_ProgressTaskManager._refresh_display()` dynamically packs `status_progress_bar` with `after=lbl_status`, both `lbl_status` and `status_progress_bar` stay after the right-side actions in the packer list.
   - **Verified `tk.Label` `width=1` semantics:** `lbl_status.cget("text")` retains the full 200-char string (`len == 200`), while `winfo_reqwidth()` stays minimal so long status strings truncate gracefully instead of pushing right-side controls off-screen.
   - **Visual order & 125% DPI pixel budget honesty:** Preflight proved pre-existing `HEAD d2e8c937` had `btn_save < btn_revert < cb_sync_xuat` because `cb_sync_xuat` was packed first on `side="right"`. Packing `btn_save` -> `btn_revert` -> `cb_sync_xuat` per the blueprint establishes `lbl_status < cb_sync_xuat < btn_revert < btn_save` (placing primary Save at bottom-right). At `946x720` (100% DPI) with 200-char status + active `status_progress_bar`, all three (`cb_sync_xuat` `297px`, `btn_revert` `105px`, `btn_save` `262px`) plus `status_progress_bar` (`150px`) and `lbl_status` (`48px`) fit inside `[root_left, root_right]`. At `768x720` (`752px` inner width, or `~880px` combined demand under 125% DPI + progress bar), `btn_save` and `btn_revert` retain top pack priority and remain strictly reachable inside `[root_left, root_right]`, while `cb_sync_xuat` / `lbl_status` / `status_progress_bar` yield first if DPI scaling narrows available width. Zero button labels or icons are compacted.
3. **Top Header Bar (`gd_header` & `view_group`, `misora.py:5788-5995`) — Preserved Unchanged:**
   - **Exact `test_v15_s04` X-order preserved:** `view_group < btn_translate < btn_ai_prompt < btn_prev < btn_next < lbl_char_overflow < lbl_box_counter`.
   - **Preflight proof against `width=1` on `lbl_gd_title`:** `lbl_gd_title` (`"Dialogue"`, `55px`) is followed by `cb_dialogue_select` / `btn_select_all_boxes` (`after=lbl_gd_title`, `side="left"`). Adding `width=1` without `expand=True` truncates `"Dialogue"` even at `1280x820`, while adding `expand=True` shifts `cb_dialogue_select` away from `"Dialogue"` and still cannot recover `781px` total `gd_header` `reqwidth` into `712px` at `768x720` collapsed (`btn_prev` `100px` + `btn_next` `100px` + right buttons `212px` + `view_group` `294px` + `btn_lock_box` `20px` = `726px > 712px`).
   - **Realized dock-collapsed measurements at `minsize(720, 620)`:**
     - `946x720` (both `Dialogue` and `All Script` modes): `view_group w=294`, `cb_sel_box w=99`, `cb_cont (All Script) w=98`, `cb_compiled (Preview) w=87` — 100% full width inside `[root_left, root_right]`.
     - `768x720` (`Dialogue` / `All Script` collapsed): `view_group w=210`/`209`, `cb_sel_box w=99`, `cb_cont w=98` inside `[root_left, root_right]`, while `cb_compiled` (`Preview`) narrows to `w=3`/`2` (still `> 1` inside bounds; full `87px` `Preview` width at `<= 768px` awaits deferred `T-08` multi-row ribbon redesign).

### Part B — `MAP-045` (5 Residual `winfo_ismapped()` Lines / 6 Call Expressions)
1. **Keep UNCHANGED (`_redraw_pixel_rulers`, `misora.py:14480, 14491, 14494` — 3 lines / 4 calls):**
   - `txt_dialogue.winfo_ismapped()`, `ruler_clean.winfo_ismapped()`, `c.txt_body.winfo_ismapped()`, and `ruler_cont.winfo_ismapped()` compute live screen-coordinate deltas (`winfo_rootx()`); mapped state is genuinely required.
2. **Switch to `winfo_manager() != "pack"` (2 lines / 2 calls):**
   - `MisoraApp._update_dialogue_select_box_ui()` (`misora.py:11183`): check `self.cb_dialogue_select.winfo_manager() != "pack"`, and guard `after=self.lbl_gd_title` with `self.lbl_gd_title.winfo_manager() == "pack"`.
   - `TranslatorAssistantDialog._on_fetch_all()` (`misora.py:25794`): check `self.comp_frame.winfo_manager() != "pack"`, and guard `before=self.lbl_status` with `self.lbl_status.winfo_exists() and self.lbl_status.winfo_manager() == "pack"`.

### Part C — `MAP-046` (Explicit Coverage Disposition — Docs Only)
- Update `docs/project/OPEN_ISSUES.md` §K `MAP-046`:
  - `T-06b` (close-project `.misora` prompt) remains `DEFERRED` under Feature Freeze.
  - `Q-04.1.2/3` remains `MANUAL-PENDING` Project Lead repro.
  - Add watch note for sub-`720px`-wide monitor work areas where `sanitize_window_geometry()` (`400x300` floor) can return `< 720px` while `MisoraApp.minsize(720, 620)` enforces `720px` (no `STAB-W2-02` code edits authorized).

---

## 3. Automated Test Suite (`7` Methods) & Windows Manual QA Checklist (`M-1..M-5`)

### 3.1 `tests/test_stab_w2_03_t08b1_narrow_reachability.py` (`CREATE ONLY`, Pure `CRLF`)
- **Architecture:** `1` shared real **MAPPED** `MisoraApp(restore_session=False, show_splash=False)` root at `1280x820+40+40` (`state() == "normal"`, draining `update_idletasks()` + `update()`) in `setUpClass`/`tearDownClass`, with isolated temp `CONFIG_PATH`, mocked `messagebox`, `try/except` cleanup on setup failure, logger close, `after_cancel` over `app.tk.call("after", "info")`, `app.destroy()`, `tk._default_root = None`, temp dir removal, and `gc.collect()`.
- **Anti-Vacuous-Pass Rule:** `_assert_widget_reachable()` asserts `app.winfo_ismapped() == 1`, `widget.winfo_exists()`, `widget.winfo_manager() != ""`, `widget.winfo_width() >= min_width` (always `> 1`), `root_left <= widget.winfo_rootx()`, and `widget.winfo_rootx() + widget.winfo_width() <= root_right`.
- **Exact 7 Test Methods:**
  1. `test_01_minsize_honors_hpaned_floor_and_allows_snap_widths`: `602 <= min_w <= 768` (`(720, 620)`), and `946x720+40+40` / `768x720+40+40` realize widths `946` and `768` (never forced back to `980`).
  2. `test_02_snap_half_946x720_status_bar_and_progress_bar_reachability`: at `946x720+40+40` with 200-char status text AND active `status_progress_bar` (`after=lbl_status`), `btn_save`, `btn_revert`, `cb_sync_xuat`, `status_progress_bar`, and `lbl_status` all stay inside `[root_left, root_right]` with `winfo_width() > 1`, and `lbl_status.cget("text")` retains all 200 chars.
  3. `test_03_narrow_768x720_critical_actions_reachability`: at `768x720+40+40` with 200-char status text AND active `status_progress_bar` (`after=lbl_status`), `btn_save` (`>= 40px`), `btn_revert` (`>= 40px`), `lbl_status` (`>= 2px`), and `status_progress_bar` (`>= 2px`) stay inside `[root_left, root_right]`, and `lbl_status.cget("text")` retains all 200 chars.
  4. `test_04_top_header_all_script_preview_dock_collapsed_and_s04_order`: verifies `test_v15_s04` X-order (`view_group < btn_translate < btn_ai_prompt < btn_prev < btn_next < lbl_char_overflow < lbl_box_counter`) at `1280x820`, then collapses left dock (`_toggle_dock_collapse()`) and verifies `view_group`, `cb_cont`, and `cb_compiled` reachability inside `[root_left, root_right]` at `946x720` (both Dialogue and All Script modes) and `768x720`.
  5. `test_05_wide_1280x820_visual_order_preserved`: at `1280x820+40+40`, verifies `lbl_status < cb_sync_xuat < btn_revert < btn_save` strictly inside `[root_left, root_right]`.
  6. `test_06_map045_withdrawn_select_box_and_ruler_disposition`: transiently `withdraw()`s root, calls `_update_dialogue_select_box_ui()` 3x, verifies `cb_dialogue_select.winfo_manager() == "pack"` (no `TclError`/dual-pack), `deiconify()`s and verifies `winfo_ismapped() == 1`; AST-parses `misora.py` to verify exact `4` `winfo_ismapped()` calls across `3` source lines solely inside `_redraw_pixel_rulers`.
  7. `test_07_w202_sanitize_geometry_snap_half_interop`: verifies `sanitize_window_geometry()` preserves `"946x720+0+0"`, `"946x720+974+0"`, and `"768x720+0+0"` on `(0, 0, 1920, 1040)` alongside `minsize()[0] <= 768`.

### 3.2 Windows Manual QA Checklist (`M-1..M-5` — `MANUAL-PENDING`)
- **M-1:** `Win+Left` / `Win+Right` snap-half on `1920x1080` at **100% DPI** (`~960px`) — `btn_save`, `btn_revert`, `cb_sync_xuat`, `All Script`, and `Preview` fully reachable with zero horizontal overflow.
- **M-2:** `Win+Left` / `Win+Right` snap-half on `1920x1080` at **125% DPI** (`~768px` logical, left dock collapsed for editing) — `btn_save`, `btn_revert`, `All Script`, and `Preview` remain reachable and clickable.
- **M-3:** Trigger a long status message AND active progress bar while snapped half-screen — `lbl_status` truncates cleanly without pushing `Save` / `Revert` off-screen.
- **M-4:** Switch between Dialogue and All Script (with NGUI ribbon ON/OFF) while snapped half-screen — top header & bottom status bar remain intact.
- **M-5:** Unsnap / restore to `1280x820` and maximize — normal layout and right-side button ordering (`cb_sync_xuat | btn_revert | btn_save`) remain visually clean and functional.

---

## 4. Complete Pre-Validated Unified Diffs (All 7 Commit-1 Files)

> **Sandbox Pre-Validation Proof (`%TEMP%\misora_w203_sandbox` & `%TEMP%\misora_w203_apply_test`, cleaned afterward):**
> - `git -C <TEMP_SANDBOX> apply --check`: **exit `0`**
> - `git -C <TEMP_SANDBOX> apply`: **exit `0`**
> - Note on Windows `core.autocrlf=true`: when applying in Repo A, preserve native file EOLs (`AGENTS.md` and `CHANGELOG.md` pure `LF_only`; `__init__.py`, `misora.py`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, and `tests/test_stab_w2_03_t08b1_narrow_reachability.py` pure `CRLF`, `bare_CR == 0`).
> - BOM-safe `compile()` (`encoding="utf-8-sig"`, `-W error::SyntaxWarning`): **PASS** (`__init__.py`, `misora.py`, `tests/test_stab_w2_03_t08b1_narrow_reachability.py`).
> - `countTestCases()`: **`638`** (`+7`).
> - Sandbox test runs: `tests.test_stab_w2_03_t08b1_narrow_reachability` **`7/7 OK` (`10.813s`)**; remaining 11 targeted suites **`81/81 OK` (`101.559s`)** -> **`88/88 OK`** total.
> - Sandbox Step 2 post-Commit-1 `tools/generate_symbol_index.py` + `--check`: **`CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`** (`394	394`).

```diff
diff --git a/__init__.py b/__init__.py
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.16"
+__version__ = "1.4.15.17"
diff --git a/misora.py b/misora.py
--- a/misora.py
+++ b/misora.py
@@ -2204,7 +2204,7 @@
 
         self.title("Misora: Story Editor")
         self.geometry("1280x820")
-        self.minsize(980, 620)
+        self.minsize(720, 620)
         # Use super().withdraw() internally so initial splash hiding never flips _caller_withdrew (Q-05)
         super().withdraw()
 
@@ -9287,16 +9287,18 @@
         )
         action_bar.pack(fill="x", padx=8, pady=(0, 6))
 
-        self.lbl_status = self._tag_role(
-            tk.Label(action_bar, text=getattr(self, "_default_status_text", "Ready. Drag & Drop or open a .unity3d bundle or folder to begin."), font=("Segoe UI", 9), bg=t["bg_panel"], fg=t["fg_muted"]),
-            "label_muted"
-        )
-        self.lbl_status.pack(side="left", padx=8, pady=6)
-
-        self.status_progress_bar = ttk.Progressbar(action_bar, mode="determinate", length=150)
-        self.status_progress_bar.pack(side="left", padx=(4, 8), pady=4)
-        self.status_progress_bar.pack_forget()
-        self.progress_bar = self.status_progress_bar
+        self.ico_save = self.get_icon("save", (15, 15))
+        self.btn_save = ttk.Button(action_bar, text=" Save File / Patch Bundle (Ctrl+Shift+S)", image=self.ico_save, compound="left", style="Pink.TButton", command=self.on_save)
+        self.btn_save.pack(side="right", padx=4)
+        create_tooltip(
+            self.btn_save,
+            "Save active story file / patch bundle & sync XUAT (Ctrl+Shift+S). Use Ctrl+S to save the .misora project.",
+        )
+
+        self.ico_revert = self.get_icon("revert", (15, 15))
+        self.btn_revert = ttk.Button(action_bar, text=" Revert Box", image=self.ico_revert, compound="left", style="TButton", command=self.on_revert_box)
+        self.btn_revert.pack(side="right", padx=4)
+        create_tooltip(self.btn_revert, "Revert Box — Discard unsaved edits on the active dialogue box")
 
         self.var_sync_xuat = tk.BooleanVar(master=self, value=True)
         self.cb_sync_xuat = ttk.Checkbutton(
@@ -9308,18 +9310,16 @@
         self.cb_sync_xuat.pack(side="right", padx=(8, 12))
         create_tooltip(self.cb_sync_xuat, "Sync XUAT on Save — Keep matching XUAT .txt translation entries updated when saving")
 
-        self.ico_revert = self.get_icon("revert", (15, 15))
-        self.btn_revert = ttk.Button(action_bar, text=" Revert Box", image=self.ico_revert, compound="left", style="TButton", command=self.on_revert_box)
-        self.btn_revert.pack(side="right", padx=4)
-        create_tooltip(self.btn_revert, "Revert Box — Discard unsaved edits on the active dialogue box")
-
-        self.ico_save = self.get_icon("save", (15, 15))
-        self.btn_save = ttk.Button(action_bar, text=" Save File / Patch Bundle (Ctrl+Shift+S)", image=self.ico_save, compound="left", style="Pink.TButton", command=self.on_save)
-        self.btn_save.pack(side="right", padx=4)
-        create_tooltip(
-            self.btn_save,
-            "Save active story file / patch bundle & sync XUAT (Ctrl+Shift+S). Use Ctrl+S to save the .misora project.",
-        )
+        self.lbl_status = self._tag_role(
+            tk.Label(action_bar, text=getattr(self, "_default_status_text", "Ready. Drag & Drop or open a .unity3d bundle or folder to begin."), font=("Segoe UI", 9), bg=t["bg_panel"], fg=t["fg_muted"], width=1, anchor="w"),
+            "label_muted"
+        )
+        self.lbl_status.pack(side="left", fill="x", expand=True, padx=8, pady=6)
+
+        self.status_progress_bar = ttk.Progressbar(action_bar, mode="determinate", length=150)
+        self.status_progress_bar.pack(side="left", padx=(4, 8), pady=4)
+        self.status_progress_bar.pack_forget()
+        self.progress_bar = self.status_progress_bar
 
     def _get_active_text_widget(self) -> Optional[tk.Text]:
         """Resolve the currently active or focused Text widget safely without aliasing (Rule 3)."""
@@ -11180,8 +11180,12 @@
         self.var_dialogue_box_sel.set(b_idx in self._selected_boxes)
         sel_count = len(self._selected_boxes)
         self.cb_dialogue_select.config(text=f"Select Box #{b_num} ({sel_count} selected)")
-        if not self.cb_dialogue_select.winfo_ismapped():
-            if hasattr(self, "lbl_gd_title") and self.lbl_gd_title.winfo_exists():
+        if self.cb_dialogue_select.winfo_manager() != "pack":
+            if (
+                hasattr(self, "lbl_gd_title")
+                and self.lbl_gd_title.winfo_exists()
+                and self.lbl_gd_title.winfo_manager() == "pack"
+            ):
                 self.cb_dialogue_select.pack(side="left", padx=(10, 0), after=self.lbl_gd_title)
             else:
                 self.cb_dialogue_select.pack(side="left", padx=(10, 0))
@@ -25791,8 +25795,11 @@
         if not text_to_tr:
             return
 
-        if not self.comp_frame.winfo_ismapped():
-            self.comp_frame.pack(fill="x", padx=14, pady=4, before=self.lbl_status)
+        if self.comp_frame.winfo_manager() != "pack":
+            if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists() and self.lbl_status.winfo_manager() == "pack":
+                self.comp_frame.pack(fill="x", padx=14, pady=4, before=self.lbl_status)
+            else:
+                self.comp_frame.pack(fill="x", padx=14, pady=4)
 
         for w in self.comp_frame.winfo_children():
             w.destroy()
diff --git a/tests/test_stab_w2_03_t08b1_narrow_reachability.py b/tests/test_stab_w2_03_t08b1_narrow_reachability.py
new file mode 100644
index 0000000..1111111
--- /dev/null
+++ b/tests/test_stab_w2_03_t08b1_narrow_reachability.py
@@ -0,0 +1,342 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w2_03_t08b1_narrow_reachability.py
+===================================================
+Regression suite for STAB-W2-03 (T-08b-1 / MAP-043, MAP-045, MAP-046):
+  - Lowered MisoraApp.minsize(720, 620) honoring h_paned 602px floor while
+    allowing 946x720 (100% DPI) and 768x720 (125% DPI) snap-half widths.
+  - Bottom action_bar critical-first pack priority (btn_save -> btn_revert ->
+    cb_sync_xuat -> lbl_status with width=1, anchor="w", expand=True) keeping
+    Save/Revert reachable even with 200-char status + active status_progress_bar.
+  - Top gd_header view_group (All Script / Preview) reachability with dock
+    collapsed and preserved test_v15_s04 horizontal X-order.
+  - MAP-045 withdrawn-root cb_dialogue_select single-pack idempotency and exact
+    live winfo_ismapped() site disposition (3 _redraw_pixel_rulers lines kept).
+  - STAB-W2-02 sanitize_window_geometry() snap-half interoperability.
+  - Uses ONE shared real MAPPED MisoraApp(restore_session=False, show_splash=False)
+    root at +40+40 in setUpClass/tearDownClass.
+"""
+
+from __future__ import annotations
+
+import ast
+import gc
+import shutil
+import sys
+import tempfile
+import tkinter as tk
+import unittest
+from pathlib import Path
+from unittest.mock import patch
+
+REPO_ROOT = Path(__file__).resolve().parent.parent
+if str(REPO_ROOT) not in sys.path:
+    sys.path.insert(0, str(REPO_ROOT))
+
+import misora  # noqa: E402
+from core.story_ast import Record, StoryDocument  # noqa: E402
+
+
+class TestStabW203T08b1NarrowReachability(unittest.TestCase):
+    """Mapped shared-root bbox and MAP-045 regression tests for STAB-W2-03."""
+
+    tmp_dir: Path
+    config_path: Path
+    orig_config_path: Path
+    patches: list
+    app: misora.MisoraApp
+
+    @classmethod
+    def setUpClass(cls) -> None:
+        cls.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_w2_03_"))
+        cls.config_path = cls.tmp_dir / "misora_config.json"
+        cls.config_path.write_text("{}", encoding="utf-8")
+        cls.orig_config_path = misora.CONFIG_PATH
+        cls.patches = [
+            patch.object(misora, "CONFIG_PATH", cls.config_path),
+            patch.object(misora.messagebox, "askyesno", return_value=True),
+            patch.object(misora.messagebox, "askyesnocancel", return_value=False),
+            patch.object(misora.messagebox, "showinfo", return_value=None),
+            patch.object(misora.messagebox, "showwarning", return_value=None),
+            patch.object(misora.messagebox, "showerror", return_value=None),
+        ]
+        for p in cls.patches:
+            p.start()
+        try:
+            cls.app = misora.MisoraApp(restore_session=False, show_splash=False)
+            cls.app._test_bypass_dialogs = True
+            cls.app.backup_folder = str(cls.tmp_dir / "backups")
+            cls.app.geometry("1280x820+40+40")
+            cls.app.update_idletasks()
+            cls.app.update()
+        except Exception:
+            for p in reversed(cls.patches):
+                try:
+                    p.stop()
+                except Exception:
+                    pass
+            misora.CONFIG_PATH = cls.orig_config_path
+            shutil.rmtree(cls.tmp_dir, ignore_errors=True)
+            raise
+
+    @classmethod
+    def tearDownClass(cls) -> None:
+        app = getattr(cls, "app", None)
+        if app is not None:
+            try:
+                if hasattr(app, "logger") and app.logger:
+                    app.logger.close()
+            except Exception:
+                pass
+            try:
+                for job_id in app.tk.call("after", "info"):
+                    try:
+                        app.after_cancel(job_id)
+                    except Exception:
+                        pass
+            except Exception:
+                pass
+            try:
+                app.destroy()
+            except Exception:
+                pass
+        tk._default_root = None
+        for p in reversed(getattr(cls, "patches", [])):
+            try:
+                p.stop()
+            except Exception:
+                pass
+        misora.CONFIG_PATH = cls.orig_config_path
+        shutil.rmtree(cls.tmp_dir, ignore_errors=True)
+        gc.collect()
+
+    @staticmethod
+    def _sample_doc() -> StoryDocument:
+        return StoryDocument([
+            Record(cmd_id=0, cmd_name="title", args=["Story Title"]),
+            Record(cmd_id=1, cmd_name="outline", args=["Story Summary"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "おはよう！"]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "主さま、準備は整っております。"]),
+        ])
+
+    def setUp(self) -> None:
+        app = self.app
+        if app.state() != "normal":
+            app.deiconify()
+        if getattr(app, "_dock_collapsed", False):
+            app._toggle_dock_collapse()
+        if app.var_continuous_view.get():
+            app.var_continuous_view.set(False)
+            app._on_toggle_continuous_view()
+        if app.var_preview_compiled.get():
+            app.var_preview_compiled.set(False)
+            app._on_toggle_preview_compiled()
+        if app.var_select_box_mode.get():
+            app.var_select_box_mode.set(False)
+            app._on_toggle_select_box_mode()
+        if app.status_progress_bar.winfo_manager():
+            app.status_progress_bar.pack_forget()
+        app.lbl_status.config(text=app._default_status_text)
+
+        doc = self._sample_doc()
+        fpath = self.tmp_dir / "w2_03_sample.unity3d"
+        app.open_documents.clear()
+        app.open_documents[fpath] = {"doc": doc, "plain_text": ""}
+        app.current_file_path = fpath
+        app.current_doc = doc
+        app.current_box_idx = 0
+        app.is_box0_active = False
+        app.is_dirty = False
+        app._update_views()
+        app.geometry("1280x820+40+40")
+        app.update_idletasks()
+        app.update()
+
+    def tearDown(self) -> None:
+        app = self.app
+        if app.status_progress_bar.winfo_manager():
+            app.status_progress_bar.pack_forget()
+        app.lbl_status.config(text=app._default_status_text)
+        if app.state() != "normal":
+            app.deiconify()
+            app.update_idletasks()
+            app.update()
+
+    def _assert_widget_reachable(self, widget: tk.Widget, name: str, min_width: int = 2) -> None:
+        app = self.app
+        self.assertEqual(app.winfo_ismapped(), 1, "MisoraApp root must stay mapped for bbox checks")
+        self.assertTrue(widget.winfo_exists(), f"{name} must exist")
+        self.assertNotEqual(widget.winfo_manager(), "", f"{name} must remain managed")
+        w = widget.winfo_width()
+        self.assertGreaterEqual(w, min_width, f"{name} width={w} must be >= {min_width}")
+        root_left = app.winfo_rootx()
+        root_right = root_left + app.winfo_width()
+        rx = widget.winfo_rootx()
+        right = rx + w
+        self.assertGreaterEqual(rx, root_left, f"{name} clipped left: rx={rx} < root_left={root_left}")
+        self.assertLessEqual(right, root_right, f"{name} clipped right: right={right} > root_right={root_right}")
+
+    def test_01_minsize_honors_hpaned_floor_and_allows_snap_widths(self) -> None:
+        """minsize(720, 620) honors h_paned 602px floor while permitting 946x720 and 768x720."""
+        app = self.app
+        min_w, min_h = app.minsize()
+        self.assertEqual((min_w, min_h), (720, 620))
+        left_min = int(app.h_paned.panecget(app.left_frame, "minsize"))
+        right_min = int(app.h_paned.panecget(app.right_frame, "minsize"))
+        sash_w = int(app.h_paned.cget("sashwidth"))
+        h_floor = left_min + right_min + sash_w + 16
+        self.assertGreaterEqual(min_w, h_floor)
+        self.assertLessEqual(min_w, 768)
+
+        for req_w in (946, 768):
+            app.geometry(f"{req_w}x720+40+40")
+            app.update_idletasks()
+            app.update()
+            self.assertEqual(app.winfo_width(), req_w, f"Width {req_w} must not be forced back to 980")
+
+    def test_02_snap_half_946x720_status_bar_and_progress_bar_reachability(self) -> None:
+        """At 946x720 with 200-char status + active progress bar, all bottom actions stay inside bounds."""
+        app = self.app
+        long_msg = "X" * 200
+        app.geometry("946x720+40+40")
+        app.set_status(long_msg)
+        app.status_progress_bar.pack(side="left", padx=(4, 8), pady=4, after=app.lbl_status)
+        app.update_idletasks()
+        app.update()
+
+        self.assertEqual(app.lbl_status.cget("text"), long_msg)
+        for name, widget in (
+            ("btn_save", app.btn_save),
+            ("btn_revert", app.btn_revert),
+            ("cb_sync_xuat", app.cb_sync_xuat),
+            ("status_progress_bar", app.status_progress_bar),
+            ("lbl_status", app.lbl_status),
+        ):
+            self._assert_widget_reachable(widget, name, min_width=2)
+
+    def test_03_narrow_768x720_critical_actions_reachability(self) -> None:
+        """At 768x720 with 200-char status + active progress bar, Save and Revert stay reachable."""
+        app = self.app
+        long_msg = "Y" * 200
+        app.geometry("768x720+40+40")
+        app.set_status(long_msg)
+        app.status_progress_bar.pack(side="left", padx=(4, 8), pady=4, after=app.lbl_status)
+        app.update_idletasks()
+        app.update()
+
+        self.assertEqual(app.lbl_status.cget("text"), long_msg)
+        self._assert_widget_reachable(app.btn_save, "btn_save", min_width=40)
+        self._assert_widget_reachable(app.btn_revert, "btn_revert", min_width=40)
+        self._assert_widget_reachable(app.lbl_status, "lbl_status", min_width=2)
+        self._assert_widget_reachable(app.status_progress_bar, "status_progress_bar", min_width=2)
+
+    def test_04_top_header_all_script_preview_dock_collapsed_and_s04_order(self) -> None:
+        """Preserves s04 X-order at 1280x820 and keeps view_group reachable with dock collapsed."""
+        app = self.app
+        ordered = [
+            app.view_group,
+            app.btn_translate,
+            app.btn_ai_prompt,
+            app.btn_prev,
+            app.btn_next,
+            app.lbl_char_overflow,
+            app.lbl_box_counter,
+        ]
+        xs = [w.winfo_rootx() for w in ordered]
+        self.assertEqual(xs, sorted(xs), f"test_v15_s04 header X-order drifted: {xs}")
+        self.assertTrue(all(xs[i] < xs[i + 1] for i in range(len(xs) - 1)))
+
+        app._toggle_dock_collapse()
+        self.assertTrue(app._dock_collapsed)
+
+        for use_all_script in (False, True):
+            app.var_continuous_view.set(use_all_script)
+            app._on_toggle_continuous_view()
+            app.geometry("946x720+40+40")
+            app.update_idletasks()
+            app.update()
+            self._assert_widget_reachable(app.view_group, "view_group@946", min_width=100)
+            self._assert_widget_reachable(app.cb_cont, "cb_cont@946", min_width=40)
+            self._assert_widget_reachable(app.cb_compiled, "cb_compiled@946", min_width=40)
+
+        app.var_continuous_view.set(False)
+        app._on_toggle_continuous_view()
+        app.geometry("768x720+40+40")
+        app.update_idletasks()
+        app.update()
+        self._assert_widget_reachable(app.view_group, "view_group@768", min_width=100)
+        self._assert_widget_reachable(app.cb_cont, "cb_cont@768", min_width=40)
+        self._assert_widget_reachable(app.cb_compiled, "cb_compiled@768", min_width=2)
+
+    def test_05_wide_1280x820_visual_order_preserved(self) -> None:
+        """At 1280x820, action_bar maintains lbl_status < cb_sync_xuat < btn_revert < btn_save."""
+        app = self.app
+        for name, widget in (
+            ("lbl_status", app.lbl_status),
+            ("cb_sync_xuat", app.cb_sync_xuat),
+            ("btn_revert", app.btn_revert),
+            ("btn_save", app.btn_save),
+        ):
+            self._assert_widget_reachable(widget, name, min_width=20)
+
+        self.assertLess(app.lbl_status.winfo_rootx(), app.cb_sync_xuat.winfo_rootx())
+        self.assertLess(app.cb_sync_xuat.winfo_rootx(), app.btn_revert.winfo_rootx())
+        self.assertLess(app.btn_revert.winfo_rootx(), app.btn_save.winfo_rootx())
+
+    def test_06_map045_withdrawn_select_box_and_ruler_disposition(self) -> None:
+        """MAP-045: withdrawn _update_dialogue_select_box_ui stays single-packed; only 3 ruler lines remain."""
+        app = self.app
+        app.var_select_box_mode.set(True)
+        app._on_toggle_select_box_mode()
+        app.update_idletasks()
+        app.update()
+        self.assertEqual(app.cb_dialogue_select.winfo_manager(), "pack")
+        self.assertEqual(app.cb_dialogue_select.winfo_ismapped(), 1)
+
+        app.withdraw()
+        app.update_idletasks()
+        self.assertEqual(app.cb_dialogue_select.winfo_ismapped(), 0)
+        for _ in range(3):
+            app._update_dialogue_select_box_ui()
+        self.assertEqual(app.cb_dialogue_select.winfo_manager(), "pack")
+
+        app.deiconify()
+        app.update_idletasks()
+        app.update()
+        self.assertEqual(app.cb_dialogue_select.winfo_ismapped(), 1)
+
+        src = (REPO_ROOT / "misora.py").read_text(encoding="utf-8-sig")
+        tree = ast.parse(src)
+        hits: list[tuple[int, str]] = []
+        method_spans: list[tuple[int, int, str]] = []
+        for node in ast.walk(tree):
+            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and hasattr(node, "end_lineno"):
+                method_spans.append((node.lineno, node.end_lineno or node.lineno, node.name))
+
+        def _owner(ln: int) -> str:
+            cands = [(end - start, name) for start, end, name in method_spans if start <= ln <= end]
+            return min(cands)[1] if cands else "<module>"
+
+        for node in ast.walk(tree):
+            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "winfo_ismapped":
+                hits.append((node.lineno, _owner(node.lineno)))
+
+        self.assertEqual(len(hits), 4, f"Expected 4 winfo_ismapped calls in _redraw_pixel_rulers, got {hits}")
+        self.assertEqual(len({ln for ln, _ in hits}), 3, f"Expected 3 source lines, got {hits}")
+        self.assertTrue(all(fn == "_redraw_pixel_rulers" for _, fn in hits), f"Unexpected owner(s): {hits}")
+
+    def test_07_w202_sanitize_geometry_snap_half_interop(self) -> None:
+        """STAB-W2-02 sanitize_window_geometry preserves snap-half geometries alongside minsize(720, 620)."""
+        wa = (0, 0, 1920, 1040)
+        for sample in ("946x720+0+0", "946x720+974+0", "768x720+0+0"):
+            with self.subTest(sample=sample):
+                self.assertEqual(
+                    misora.sanitize_window_geometry(sample, 1920, 1080, work_area=wa),
+                    sample,
+                )
+        self.assertLessEqual(self.app.minsize()[0], 768)
+
+
+if __name__ == "__main__":
+    unittest.main()
diff --git a/AGENTS.md b/AGENTS.md
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.16` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.16`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.17` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.17`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-02 `STAB-W2-02` (`T-08a` Open Sub-Item / `MAP-042`, `MAP-044`) on `v1.4.15.16` (base HEAD `c91c6b567c2a0206990357d3c94ad6a77d6e1b9f; post-STAB-W2-02`)<br>
+**Last reconciled:** 2026-12-02 `STAB-W2-03` (`T-08b-1` / `MAP-043`, `MAP-045`, `MAP-046`) on `v1.4.15.17` (base HEAD `d2e8c9375c383fce777a739fb28ae67c1ffdcf5e; post-STAB-W2-03`)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.16` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.17` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W2-02 on `v1.4.15.16` — Wave 2 Slice 2)
+## 2. Verification baseline (STAB-W2-03 on `v1.4.15.17` — Final Slice of Wave 2)
 
-`631` discovered test methods (`countTestCases() == 631`, `+8` in `test_stab_w2_02_t08a_geometry_win64`, `0` `MisoraApp` instantiations): targeted 8-suite gate `73 PASS + 0 SKIP + 0 FAIL + 0 ERROR` (`8/8` in `0.503s` + `65/65` in `103.108s`); monolithic `unittest discover -s tests -v` cleared `571 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; hit Windows GDI `Fail to allocate bitmap` in trailing `test_v15_s11e_polish_splash_menu_tooltips`; standalone `test_v15_s11e` passed `9/9 OK` in `28.994s`). `T-08a` startup geometry / post-`deiconify()` clamping (`MAP-042`) and Win32 x64 `HMONITOR` delegation (`MAP-044`) are code-fixed (`MANUAL-PENDING` Windows QA `M-1..M-6`).
+`638` discovered test methods (`countTestCases() == 638`, `+7` in `test_stab_w2_03_t08b1_narrow_reachability`, `1` shared mapped `MisoraApp` root): targeted 12-suite gate `88 PASS + 0 SKIP + 0 FAIL + 0 ERROR`; monolithic `unittest discover -s tests -v` cleared `<PENDING_MONOLITHIC_PASS> PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; standalone `test_v15_s11e` `<PENDING_S11E_RESULT>` if Windows GDI ceiling hits). Wave 2 code-fixes are COMPLETE (`T-03`, `T-08a`, `T-08b-1` `CODE-FIXED / MANUAL-PENDING`; `MAP-045` audited/fixed; `MAP-046` disposition recorded).
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | `631` |
-| Targeted 8-suite gate | `73 PASS + 0 SKIP + 0 FAIL + 0 ERROR` |
-| Monolithic `discover -v` | `571 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; trailing `test_v15_s11e` `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | `638` |
+| Targeted 12-suite gate | `88 PASS + 0 SKIP + 0 FAIL + 0 ERROR` |
+| Monolithic `discover -v` | `<PENDING_MONOLITHIC_TALLY>` (`TCL_ASYNC_DELETE=0`) |
 
-**`631` is the total discovered count, not `631` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**`638` is the total discovered count, not `638` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -34,7 +34,7 @@
 ### Active confirmed items (`T-08a`, `T-08b`, `T-03`)
 
 - **T-08a (`BUG-UI-TOOLTIP-CLIP-01`):** `ACTIVE`. ToolTip clamping is `QA-VERIFIED` (`10/10` TDD + Windows QA `M-1..M-6 PASS` @ `215bfe8`/`8488fe1`); main-window startup geometry, post-`deiconify()` clamping & Win64 `HMONITOR` (`MAP-042`, `MAP-044`) are `CODE-FIXED / MANUAL-PENDING` (`STAB-W2-02` `8/8 PASS`, targeted `73/73 OK`; awaits Windows QA `M-1..M-6`).
-- **T-08b:** `ACTIVE` (`CONFIRMED` @ `3edf43e` + `ROOT-CAUSE: SOURCE-OBSERVED` at `minsize(980, 620)` / non-wrapping action bar, `MAP-043`).
+- **T-08b:** `ACTIVE` (`CONFIRMED` @ `3edf43e` + `ROOT-CAUSE: SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING (STAB-W2-03)` via `minsize(720, 620)` & critical-first `action_bar` pack order + truncating `lbl_status(width=1, anchor="w")`, `MAP-043`; automated `7/7 PASS`, targeted `88/88 OK`; awaits Windows snap-half QA `M-1..M-5`).
 - **T-03 (`u-05`):** `ACTIVE` (`CONFIRMED` Windows 8 reproductions / 4 screenshots + `ROOT-CAUSE: SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING (STAB-W2-01)` in `_sync_as_active_highlight()` / `_layout_as_visible_cards()`; automated `7/7 PASS`, targeted `51/51 OK`; `_selected_boxes` hypothesis disproven; awaits Windows manual QA `M-1..M-6`).
 
 Three non-fixture test-hygiene failures resolved in `STAB-W0-01` (`v1.4.15.1`): `test_phase3_performance_config.py::test_05`, `test_s9c_workspace_safety.py::test_04`, and `test_v15_s01_stability_remediation.py::test_probe_8_rebrand_and_derived_version`.
@@ -56,4 +56,4 @@
 
 ## 5. Next planned work
 
-**Wave 1 COMPLETE (`STAB-W1-01`..`STAB-W1-11`). `STAB-W2-01` (`T-03` / `MAP-040`, `MAP-041`) and `STAB-W2-02` (`T-08a` open sub-item / `MAP-042`, `MAP-044`) code-fixed & automated-verified (`MANUAL-PENDING`). Next planned work: `STAB-W2-03` (`MAP-043`, `MAP-045`, `MAP-046`) — NOT AUTHORIZED for code edits until explicit Project Lead charter & `Proceed`.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Wave 1 COMPLETE (`STAB-W1-01`..`STAB-W1-11`). Wave 2 code-fixes COMPLETE (`STAB-W2-01`..`STAB-W2-03`: `T-03`, `T-08a`, `T-08b-1` `CODE-FIXED / MANUAL-PENDING`, `MAP-045` resolved, `MAP-046` dispositioned). Next planned work: Wave 2 Windows Manual QA sign-off (`T-03`, `T-08a`, `T-08b`) & optional `Wave 3 / STAB-W3-01` verification-only (`MAP-050..056`, `DEC-20`) — NOT AUTHORIZED until explicit Project Lead charter & `Proceed`.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -30,7 +30,7 @@
 | **T-07** | `u-07` | `PROPOSAL` | `ACTIVE` | Extend lazy 350 ms tooltips to selected informative labels/panels: voice cue filename, segment count, Opened Files drawer, Box count, Customize/NGUI Glossary, Search Results, Import from XUAT. Avoid noisy blanket coverage. |
 | **T-08** | `u-11` | `PROPOSAL` | `ACTIVE` | Ribbon redesign: stabilize Prev/Next positions; evaluate four rows (Info / View Nav / MTL-AI-Edit / NGUI), including select/lock/count/title/subtitle/char-line/selection controls. View-type label default OFF; Title/Subtitle visibility is coupled (turning Title off also hides Subtitle, Title-only remains allowed). Consider removing ribbon Select Box toggle because card checkboxes remain available and can be hidden in View. Measure impact at 768p / 125% DPI. Requires approved mockup and usability sign-off. |
 | **T-08a** | (split from T-08/`BUG-39`/`FEAT-04` / `BUG-UI-TOOLTIP-CLIP-01`) | `CONFIRMED` + `ROOT-CAUSE: SOURCE-OBSERVED` | `ACTIVE` | **ToolTip screen-edge clamping: `QA-VERIFIED` (`10/10` TDD `PASS` in `504` suite + Windows Manual QA `M-1..M-6` `PASS`, commit `215bfe8`; symbol index regenerated at `8488fe1`).** Root cause: `ToolTip.show_tip()` (`misora.py`) called `wm_geometry(f"+{x}+{y}")` before packing/measuring tooltip dimensions and without clamping to monitor work-area bounds (`lbl_char_overflow` 702×34px clipped off right edge when maximized at 100%/125% DPI). Fixed (`92	3	misora.py`, `24,001` lines): added `_get_work_area()` (Win32 `MonitorFromPoint`/`GetMonitorInfoW` via `WinDLL("user32", use_last_error=True)` with explicit `ctypes` prototypes + Tk primary-screen fallback, zero DPI mutation) and updated `ToolTip.show_tip()` (`withdraw()` → pack → `update_idletasks()` → 4-edge clamp & bottom flip → `wm_geometry` → `deiconify()`). Protected by `tests/test_t08a_tooltip_clamping.py` (`7` Probes + `3` Guards, `10/10 OK`; full suite `504 = 461 PASS + 35 SKIP + 6 FAIL + 2 ERROR`, `0` new regressions). **Windows Manual QA (`M-1..M-6`):** `PASS` at `100%` & `125%` DPI and dual-monitor setup (`M-5` verified on 2 monitors, Project Lead; screenshots archived in `D:\Reference\Misora-Reference`). **Main-window geometry sub-item (`MAP-042`, `MAP-044`):** `CODE-FIXED / MANUAL-PENDING (STAB-W2-02, 2026-12-02)` — signed `+-N` parsing, monitor center work-area clamping, post-`deiconify()` `_clamp_window_to_work_area()`, `_save_user_prefs()` minimized/degenerate guard, and Win64 `HMONITOR` delegation via `_get_work_area()`; verified by `test_stab_w2_02_t08a_geometry_win64` (`8/8 PASS`). Remains `ACTIVE` (`MANUAL-PENDING`) until Windows dual-monitor/DPI manual QA `M-1..M-6` sign-off. |
-| **T-08b** | (split from T-08/snapped layout) | `CONFIRMED` + `ROOT-CAUSE: NEEDS-CODE-VERIFY` | `ACTIVE` | **Snapped half-screen layout (~960px).** Confirmed on `v1.4.15` @ `3edf43e`, Windows 11 `10.0.26100.6725`, `1920x1080`, Project Lead. When window is snapped to half-screen (~960px width), layout has usability issues. **Suspected root cause:** Minimum-width constraints or responsive breakpoints not accounting for snapped window geometry — `NEEDS-CODE-VERIFY`. |
+| **T-08b** | (split from T-08/snapped layout) | `CONFIRMED` + `ROOT-CAUSE: SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING (STAB-W2-03)` | `ACTIVE` | **Snapped half-screen layout (`~960px` / `768px` @ 125% DPI, `MAP-043`).** Confirmed on `v1.4.15` @ `3edf43e`, Windows 11 `10.0.26100.6725`, `1920x1080`, Project Lead. **Root cause (`SOURCE-OBSERVED`):** `MisoraApp.minsize(980, 620)` forced `946x720` / `768x720` back to `980px`, and `_build_status_bar()` packed `lbl_status` (unbounded `reqwidth` on 200-char messages) and `cb_sync_xuat` ahead of `btn_revert`/`btn_save`, pushing right controls off-screen. **Code-fixed in `STAB-W2-03` (`v1.4.15.17`, `2026-12-02`):** lowered `minsize(720, 620)` (honoring `h_paned` `602px` floor), packed `btn_save -> btn_revert -> cb_sync_xuat` (`side="right"`) before `lbl_status` (`side="left", fill="x", expand=True`, `width=1, anchor="w"`), preserved `gd_header` Row 1 (`test_v15_s04` invariant) and `T-08` Feature Freeze; verified by `tests/test_stab_w2_03_t08b1_narrow_reachability.py` (`7/7 PASS`, targeted `88/88 OK`). Remains `ACTIVE` (`MANUAL-PENDING`) until Windows snap-half QA `M-1..M-5` sign-off. |
 | **T-09** | `u-12` | `PROPOSAL` | `ACTIVE` | Explicit Insert Box / Replace Box / tri-state Select All Box controls. Check overlap with shipped S11e controls before suggesting duplicates. |
 | **T-10** | `u-06` | `PROPOSAL` | `ACTIVE` | Selected-box card-level visual highlight in All Script, alongside active-box highlight; measure virtualized card-pool impact. |
 
@@ -61,6 +61,7 @@
 - Import from XUAT smoke test on `BepInEx\Translation\en\Text` or the approved equivalent real local layout.
 - Ribbon Cut after navigation and Paste Box in both Dialogue and All Script views.
 - Q-04.1.2 / Q-04.1.3 Project Lead reproduction confirmation.
+- `STAB-W2-01` (`T-03` `M-1..M-6`), `STAB-W2-02` (`T-08a` `M-1..M-6`), and `STAB-W2-03` (`T-08b` `M-1..M-5` Win+Left/Right snap-half at 100% & 125% DPI).
 
 Manual results must record exact version, OS/DPI, steps, expected vs actual, fixture/path context, and operator confirmation. Unit tests alone do not close manual QA.
 
@@ -199,10 +200,10 @@
 | **MAP-040** | P2 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-01` `2026-12-02`) | `misora.py:_sync_as_active_highlight, _set_as_active_card, _layout_as_visible_cards, on_toggle_lock_current_box` | **`T-03` primary root cause (code-fixed, `MANUAL-PENDING`):** Replaced differential `(old_idx, new_idx)` highlight clearing with `_as_highlighted_idx` tracker + single data-driven sweep `_sync_as_active_highlight()` immune to pre-mutating callers (`on_next_box`, `on_prev_box`, `_navigate_pinned_speaker`, `_jump_to_speaker`), Box 0 header transition guard, and 6 lifecycle resets. Verified by `test_stab_w2_01_t03_all_script_highlight` (`7/7 PASS`). |
 | **MAP-041** | P3 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-01` `2026-12-02`) | `misora.py:_layout_as_visible_cards` | **`T-03` secondary (code-fixed, `MANUAL-PENDING`):** `_layout_as_visible_cards(force_rebind=False)` now re-applies `_apply_as_card_visual_state(card, is_active)` in the pool-card reuse `else:` branch and syncs Box 0 on state change before updating `_as_highlighted_idx`. Verified by `test_stab_w2_01_t03_all_script_highlight::test_05` (`7/7 PASS`). |
 | **MAP-042** | P2 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-02` `2026-12-02`) | `misora.py:_parse_tk_geometry, _resolve_persistable_window_geometry, sanitize_window_geometry, MisoraApp.__init__, _clamp_window_to_work_area` | **`T-08a` main-window geometry sub-item (code-fixed, `MANUAL-PENDING`):** Added signed `+-N` / `-N` parsing (`_parse_tk_geometry`), optional `work_area`/`work_area_fn` center-point full-containment clamping (`sanitize_window_geometry`), post-`deiconify()` `_clamp_window_to_work_area()` in `_deferred_restore()`, and `_save_user_prefs()` minimized/withdrawn/degenerate guard. Verified by `test_stab_w2_02_t08a_geometry_win64` (`8/8 PASS`). |
-| **MAP-043** | P2 | `SOURCE-OBSERVED` (symptom `CONFIRMED`) | `misora.py:2121-2125, 9092-9132` | **`T-08b` snap-half (~960px):** `minsize(980, 620)` exceeds 960 px half-screen width and right action bar does not wrap. |
+| **MAP-043** | P2 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-03` `2026-12-02`) | `misora.py:MisoraApp.__init__, MisoraApp._build_status_bar` | **`T-08b-1` snap-half reachability (code-fixed, `MANUAL-PENDING`):** Lowered `MisoraApp.minsize` from `(980, 620)` to `(720, 620)` (`h_paned` `602px <= 720 <= 768`); reordered `_build_status_bar()` to pack `btn_save -> btn_revert -> cb_sync_xuat` (`side="right"`) before `lbl_status` (`side="left", fill="x", expand=True`, `width=1, anchor="w"`), keeping `btn_save`/`btn_revert` inside `[root_left, root_right]` at `946x720` and `768x720` with 200-char status + active `status_progress_bar` while preserving `T-08` Feature Freeze (`gd_header` Row 1 order & full `cb_compiled` compaction deferred to `T-08`). Verified by `test_stab_w2_03_t08b1_narrow_reachability` (`7/7 PASS`, targeted `88/88 OK`). |
 | **MAP-044** | P2-P3 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-02` `2026-12-02`) | `misora.py:MisoraApp._get_monitor_work_area` | **RESOLVED in code (`MANUAL-PENDING`):** Delegated `_get_monitor_work_area(x, y)` to `_get_work_area(int(x), int(y), fallback_widget=self)` (using private `WinDLL("user32", use_last_error=True)` with explicit `HMONITOR` `argtypes`/`restype`), preserving never-raise screen fallback while leaving `_get_work_area()` `ArgumentError` contract intact. Verified by `test_stab_w2_02_t08a_geometry_win64::test_05` (`64-bit HMONITOR > 2**32`). |
-| **MAP-045** | P4 | `SOURCE-OBSERVED` | `misora.py:10778, 13756, 13767, 13770, 23597` | Exact count: 5 source lines / 6 `winfo_ismapped()` call expressions (`L13756` has 2 calls); majority benign/idempotent, `L10778` low-risk watch. |
-| **MAP-046** | P3 | `REPORTED + NEEDS-REPRO` | `misora.py` (`T-06b` / close / `Q-04.1.2/3`) | UI/lifecycle coverage watch items (`T-06b` close behavior, `Q-04.1.2/3` pending manual repro). |
+| **MAP-045** | P4 | `SOURCE-OBSERVED -> RESOLVED` (`STAB-W2-03` `2026-12-02`) | `misora.py:MisoraApp._update_dialogue_select_box_ui, MisoraApp._redraw_pixel_rulers, TranslatorAssistantDialog._on_fetch_all` | **RESOLVED (5 source lines / 6 calls audited):** Switched `MisoraApp._update_dialogue_select_box_ui()` (`cb_dialogue_select`, guarding `after=self.lbl_gd_title` on `winfo_manager() == "pack"`) and `TranslatorAssistantDialog._on_fetch_all()` (`comp_frame`, guarding `before=self.lbl_status` on `winfo_manager() == "pack"`) to `winfo_manager() != "pack"`, eliminating redundant re-pack under withdrawn roots. Kept all 3 `_redraw_pixel_rulers()` lines (4 calls: `txt_dialogue`, `ruler_clean`, `c.txt_body`, `ruler_cont`) as `winfo_ismapped()` because canvas alignment requires realized screen coordinates. |
+| **MAP-046** | P3 | `DEFERRED / MANUAL-PENDING` (`STAB-W2-03` `2026-12-02`) | `misora.py` (`T-06b` / `Q-04.1.2/3` / sub-720px watch) | **Explicit coverage disposition recorded (docs-only):** `T-06b` (close-project `.misora` prompt) remains `DEFERRED` under Feature Freeze; `Q-04.1.2/3` remains `MANUAL-PENDING` Project Lead repro; added watch note for sub-`720px`-wide monitor work areas where `sanitize_window_geometry()` (`400x300` floor) can return `< 720px` while `MisoraApp.minsize(720, 620)` enforces `720px`. |
 
 ### K.4 Wave 3 — Dead Code & Verification-Only (`MAP-050..056`, 7 entries — ZERO deletion authorized, `DEC-20`)
 
diff --git a/CHANGELOG.md b/CHANGELOG.md
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -6,6 +6,26 @@
 This project uses a **project-specific four-part stabilization versioning** scheme (`1.4.15.1`, `1.4.15.2`, ...; NOT SemVer 2.0.0) on top of latest released `1.4.15` (`DEC-16`).
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
+
+## [1.4.15.17] — 2026-12-02 (STAB-W2-03 — Internal Stabilization Patch, NOT a Public Release)
+
+> **Release authority note:** Project-specific 4-part internal stabilization increment (`Wave 2 Slice 3 — Final`: `T-08b-1` / `MAP-043`, `MAP-045`, `MAP-046`), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
+
+### Fixed
+- **Snapped Half-Screen Narrow Reachability (`T-08b-1`, `MAP-043`):**
+  - Lowered `MisoraApp.minsize` in `misora.py` from `(980, 620)` to `(720, 620)` (honoring `h_paned` `602px` floor while allowing `946x720` @ 100% DPI and `768x720` @ 125% DPI snap-half widths cleanly).
+  - Reordered `MisoraApp._build_status_bar()` to pack critical right-side actions first (`btn_save`, then `btn_revert`, then `cb_sync_xuat`, all `side="right"`), followed by `lbl_status` (`side="left", fill="x", expand=True`, `width=1, anchor="w"`) so long status strings truncate gracefully without pushing `Save`/`Revert` off-screen even with `status_progress_bar` active (`after=lbl_status`), while preserving `gd_header` Row 1 (`test_v15_s04` X-order) and `T-08` Feature Freeze.
+- **Residual `winfo_ismapped()` Audit (`MAP-045`):**
+  - Switched `MisoraApp._update_dialogue_select_box_ui()` (`cb_dialogue_select`, guarding `after=self.lbl_gd_title`) and `TranslatorAssistantDialog._on_fetch_all()` (`comp_frame`, guarding `before=self.lbl_status`) to `winfo_manager() != "pack"`, eliminating redundant re-pack under withdrawn roots while keeping all 3 `_redraw_pixel_rulers()` lines (4 `winfo_ismapped()` calls) unchanged for realized canvas alignment.
+- **Explicit Coverage Disposition (`MAP-046`):**
+  - Recorded `T-06b` as `DEFERRED` under Feature Freeze, `Q-04.1.2/3` as `MANUAL-PENDING`, and the sub-`720px` work-area vs `sanitize_window_geometry` `400x300` watch note in `docs/project/OPEN_ISSUES.md`.
+- **Regression Coverage (`tests/test_stab_w2_03_t08b1_narrow_reachability.py`):**
+  - Added 7 mapped shared-root (`1280x820+40+40`) tests verifying `minsize(720, 620)`, `946x720` & `768x720` status/progress reachability with 200-char text, dock-collapsed `view_group` (`All Script` / `Preview`) + `test_v15_s04` X-order, `1280x820` bottom-bar order, `MAP-045` withdrawn single-pack + AST 3-line ruler check, and `STAB-W2-02` `sanitize_window_geometry` snap-half interoperability.
+
+### Verification
+- BOM-safe `compile()` (`encoding="utf-8-sig"`, `-W error::SyntaxWarning`) clean across `__init__.py`, `misora.py`, and `tests/test_stab_w2_03_t08b1_narrow_reachability.py`; `countTestCases() == 638` (`+7`).
+- Targeted 12-suite gate: `88 PASS + 0 SKIP + 0 FAIL + 0 ERROR`.
+- Monolithic `unittest discover -s tests -v`: `<PENDING_MONOLITHIC_TALLY>` (`TCL_ASYNC_DELETE=0`; `T-08b` remains `ACTIVE / MANUAL-PENDING` until Windows snap-half QA sign-off `M-1..M-5`).
 
 ## [1.4.15.16] — 2026-12-02 (STAB-W2-02 — Internal Stabilization Patch, NOT a Public Release)
```

---

## 5. Post-Patch Metrics, Projected `--numstat`, and Placeholder Resolution

### 5.1 Projected Post-Patch File Sizes & EOL Profiles
| File | Projected Bytes | `CRLF` | `LF_only` | `bare_CR` | Cap / Check |
|---|---:|---:|---:|---:|---|
| `__init__.py` | `56` | `2` | `0` | `0` | Version `"1.4.15.17"` |
| `misora.py` | `1226260` | `26398` | `0` | `0` | Pure `CRLF` |
| `tests/test_stab_w2_03_t08b1_narrow_reachability.py` | `15175` | `342` | `0` | `0` | Pure `CRLF`, SHA-256 `8683a7a3455cee6c56ced291850e9fa5a96af38bb849a110ba3b9d2487da3415` |
| `AGENTS.md` | `5212` | `0` | `46` | `0` | `<= 6,144` bytes, pure `LF_only` |
| `PROJECT_STATE.md` | `~6733` | `59` | `0` | `0` | `<= 15,360` bytes, pure `CRLF` |
| `docs/project/OPEN_ISSUES.md` | `58130` | `232` | `0` | `0` | Pure `CRLF` |
| `CHANGELOG.md` | `~188479` | `0` | `992` | `0` | Pure `LF_only` |

### 5.2 Projected `git diff --numstat` (Commit 1 Tracked Files)
```text
1	1	AGENTS.md
20	0	CHANGELOG.md
10	10	PROJECT_STATE.md
1	1	__init__.py
5	4	docs/project/OPEN_ISSUES.md
31	24	misora.py
```
*(Plus untracked `tests/test_stab_w2_03_t08b1_narrow_reachability.py`, `342` lines.)*

### 5.3 `<PENDING_*>` Placeholder Resolution Checklist (Execute BEFORE Commit 1)
1. Run the monolithic `%TEMP%`-redirected `unittest discover -s tests -v` after patching Repo A and record exact `PASS` / `SKIP` / `FAIL` / `ERROR` counts (plus standalone `test_v15_s11e_polish_splash_menu_tooltips` if the Windows GDI ceiling hits).
2. Replace `<PENDING_MONOLITHIC_PASS>`, `<PENDING_S11E_RESULT>`, and `<PENDING_MONOLITHIC_TALLY>` in `PROJECT_STATE.md` and `CHANGELOG.md` with the exact observed verbatim counts, then verify `PROJECT_STATE.md` remains `<= 15,360` bytes and `CRLF`, and `CHANGELOG.md` remains pure `LF_only`.

---

## 6. Execution Runbook, Verification Gates & Hash-Verified Rollback

### 6.1 Execution Order (After Gatekeeper Audit & Explicit Project Lead `Proceed`)
1. Verify Repo A clean `main` @ `d2e8c9375c383fce777a739fb28ae67c1ffdcf5e`, `Test-Path tests/test_stab_w2_03_t08b1_narrow_reachability.py == False`, `pre_pyc_count`.
2. Apply Commit-1 edits to the 7 allowlisted files preserving exact native EOLs (`CRLF` vs `LF_only`, `bare_CR == 0`).
3. Verify BOM-safe `compile()` (`encoding="utf-8-sig"`, `-W error::SyntaxWarning`) on `__init__.py`, `misora.py`, and `tests/test_stab_w2_03_t08b1_narrow_reachability.py`, and verify `countTestCases() == 638`.
4. Run the **12-Suite Targeted Regression Gate** (`py -3.12 -B -m unittest ...`):
   - `tests.test_stab_w2_03_t08b1_narrow_reachability` (`7` tests)
   - `tests.test_v15_s04_layout_drawer_controls`
   - `tests.test_p3_s13_ribbon_shortcuts`
   - `tests.test_p3_s14_toolbar_search_ui`
   - `tests.test_p3_s15_selection_drawer_open`
   - `tests.test_t01_empty_state_overlay`
   - `tests.test_v15_s02_fonts_ruler_metrics`
   - `tests.test_s8b4_ui_polishing`
   - `tests.test_s8b1_notification_manager`
   - `tests.test_v15_s11b_scanner_save_preview`
   - `tests.test_stab_w2_02_t08a_geometry_win64`
   - `tests.test_p3_s11_mtl_threading`
5. Run `1x` verbose `%TEMP%`-redirected monolithic `py -3.12 -B -m unittest discover -s tests -v` (`$env:TEMP` log, printing verbatim `FAIL`/`ERROR` list confirming ZERO non-fixture failures; run standalone `test_v15_s11e_polish_splash_menu_tooltips` if Windows GDI ceiling hits).
6. Resolve `<PENDING_*>` placeholders in `PROJECT_STATE.md` and `CHANGELOG.md`, re-check byte caps and EOLs, verify `post_pyc_count == pre_pyc_count`, and report Commit-1 readiness.
7. **Step 2 (Post-Commit N-4, NO version bump):** After Project Lead commits Commit 1, run `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py` and `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check` (`CHECK PASS`), leaving ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md` modified for Commit 2.

### 6.2 Hash-Verified File-Scoped Rollback (Pinned to `d2e8c9375c383fce777a739fb28ae67c1ffdcf5e`)
*(NO `HEAD`, NO `git reset --hard`, NO `git clean`.)*

```powershell
$BASE_SHA = "d2e8c9375c383fce777a739fb28ae67c1ffdcf5e"
$CREATED_BY_STAB_W2_03 = "D:\Misora-Editor\tests\test_stab_w2_03_t08b1_narrow_reachability.py"
$EXPECTED_NEW_TEST_SHA256 = "8683a7a3455cee6c56ced291850e9fa5a96af38bb849a110ba3b9d2487da3415"

git -C D:\Misora-Editor restore --source=$BASE_SHA --worktree --staged -- `
    __init__.py `
    misora.py `
    AGENTS.md `
    PROJECT_STATE.md `
    docs/project/OPEN_ISSUES.md `
    CHANGELOG.md

if (Test-Path $CREATED_BY_STAB_W2_03 -PathType Leaf) {
    $actualSha = (Get-FileHash -Path $CREATED_BY_STAB_W2_03 -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualSha -eq $EXPECTED_NEW_TEST_SHA256) {
        Remove-Item -Path $CREATED_BY_STAB_W2_03 -Force
    } else {
        Write-Warning "Skipped deleting $CREATED_BY_STAB_W2_03 (SHA-256 mismatch: $actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
}
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
