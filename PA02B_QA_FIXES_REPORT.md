# PR #33 (PA-02b) Windows 11 Live-Tk QA Fixes & UX Refinements Report

- **Date:** 2026-12-08
- **Branch / Base HEAD:** `feat/pa-02b-dual-view-options-modal` @ `05a4f3e`
- **Internal Code Version Authority:** `__version__ = "1.4.15.38"` (`__init__.py`, unchanged)
- **Runtime / Environment:** Windows 11 · Python 3.12 (`py -3.12 -B -W error::SyntaxWarning`)
- **Bytecode Hygiene:** `pre_pyc_count == post_pyc_count == 158` (**0 new `.pyc` files**)

---

## 1. Phase 0 — Mandatory P0 Box 1 (`0000011.unity3d`) Diagnostic Proof

Both local copies referenced in `misora_config.json` were inspected read-only:

| File | Size | SHA-256 (prefix) | Box 1 (`vo_adv_0000011_000`) `seg_texts` | `box.clean_text` | Metric |
|---|---:|---|---|---|---|
| `D:\Kyouka-Reference\sample\0000011.unity3d` (mtime `2026-12-07 01:46:25`) | 3,096 B | `28ca31611e366685` | `(' ', ' ')` | `'  '` | `1/54d · 1/3L` (`8px / 9px -> round = 1`) |
| `D:\CDN\a\storydata\assetbundle\0000011.unity3d` | 3,148 B | `4c6e682d9f09b996` | `('くっ……！', '\\nまだこんな力が残ってたのか……！')` | `'くっ……！\nまだこんな力が残ってたのか……！'` | Full JP intact |

### Root-Cause Verdict (100% Proven)
1. **No binary parsing, loading, or data-loss bug exists.** The local sample copy `D:\Kyouka-Reference\sample\0000011.unity3d` genuinely stores `DEC-07` single-ASCII-space empty-argument sentinels (`' '`, `' '`) in `rec[8]` and `rec[11]` (`cmd_id=6`). Target faithfully rendered `'  '`, measuring `1/54d · 1/3L`.
2. **Confirmed Source / Raw Text rendering mismatch (fixed):** Previously, `ui/dual_view.py` and `ui/mixins/bottom_dock.py` formatted original snapshots using `"\n\n".join((speaker, "\n".join(original.seg_texts)))`, which:
   - Prepended `original.speaker + "\n\n"` inside the Source text widget (making Target appear blank next to Source on `sample/0000011.unity3d` Box 1 and vertically shifting Line 1).
   - Inserted phantom **"Shadow-Enter"** line breaks between inline pause segments (e.g., `0000011.unity3d` Box 2 `vo_adv_0000011_001` with 5 segments) and left literal `\n` unescaped instead of matching `Box.clean_text`.

---

## 2. Summary of Implemented Fixes & Refinements

### 2.1 Dual Source Symmetry & Shadow-Enter Fix
- **`core/raw_text_snapshot.py`**: Added `format_snapshot_clean_text()` and `RawTextBoxSnapshot.clean_text` matching `Box.clean_text` / `BoxSnapshot.clean_text` edge-for-edge (`"".join(non-empty segs)` -> `game_to_xuat(...)`, preserving `DEC-07` single-space sentinels and unescaping `\n` / normalizing `{0}` -> `{playername}`).
- **`ui/dual_view.py`**:
  - Removed speaker prepending inside `source_text` and `card.txt_source`; body renders strictly via `format_snapshot_clean_text(original)`.
  - Added `format_dual_actor_label()` displaying `Source — <Actor>` above Source and `Target — <Actor>` above Target in Dual mode (`lbl_dual_target` remains unmapped in Single Dialogue mode, keeping Actor in Row 2 only).
  - Added `source_ruler_spacer` synchronized with `ruler_clean` / `selection_fallback_strip` and matched `source_text` vertical metrics (`pady=8, spacing1=3, spacing3=3, bd=1, relief="solid"`) so Line 1 aligns horizontally (`line1_y_delta_px == 2`).
  - Removed duplicate `ttk.Combobox` and `ttk.Button` widgets from the top Source header (aliased to the unified Bottom Dock controls).

### 2.2 Uniform PA-01 Vector Checkboxes & All Script Left-Rail Cards
- **`ui/pa01_layout.py` & `ui/mixins/panels.py`**:
  - Added `sync_dialogue_select_checkbox_icons(app)` applying crisp PA-01 vector checkbox icons (`box_sel_none` / `box_sel_all`, `size=(14, 14)`, `dpi_aware=True`) to both `cb_sel_box_gutter` and `cb_sel_box_fallback` while keeping them real `tk.Checkbutton` widgets (`indicatoron=False, bd=0, relief="flat", overrelief="flat", offrelief="flat", highlightthickness=0`, `disabledforeground=fg` maintaining WCAG >= 4.5 in Clean Daylight and Dark themes).
- **`ui/mixins/all_script_view.py` & `ui/dual_view.py`**:
  - Moved checkbox and lock into a `24px` vertical `left_rail` on `_AllScriptPoolCard` and `_AllScriptBox0Card` (leaving lower rail space open for future dirty/tag badges) and tightened `body_wrap` padding (`padx=(4, 6), pady=(0, 5)`).
  - Replaced ASCII `[ ]` / `[x]` with the identical PA-01 vector checkbox icons (`box_sel_none` / `box_sel_all`, `text=""`) backed by zero-Tcl-handle `_CardBoolState` (preserving `test_mod_10`'s zero-`tk.*Var` invariant and zero teardown leaks).
  - Removed `BOX` from card badges (`▶ #001`, `◆ #001`, `◆ #000`), attached recycled 350 ms `ToolTip`s updated in-place via `set_tooltip_text()` with full `<Destroy>` teardown (`_cleanup_card()`), replaced `♪` with the PA-01 `voice_cue` speaker volume icon, and added a 2-column `dual_hdr` (`Source — <Actor>` | `Target — <Actor>`) directly above `body_wrap` in `All Script + Dual`.

### 2.3 Bottom Dock Unification, Contextual Controls, Dirty Restore Prompt & Rename to `Log`
- **`ui/mixins/bottom_dock.py`, `ui/dialogs/debug_console.py`, `ui/dialogs/options_modal.py`, `ui/mixins/chrome.py`**:
  - Renamed user-facing `Debug Console` / `Debug & Console` labels to **`Log`** (tab button `"Log"`, pop-out title `"Misora Log"`, Options sidebar/menu `"Log"`, pop-out button `"↗ Pop-out Log"`) while retaining all internal module/method/key names.
  - Added `_sync_bottom_dock_right_controls()` keeping `↗ Pop-out` visible **only** when the `Log` tab is active, and placing `[Original/MeCab ▾]` + icon-only `[↺]` (with 350 ms tooltip) in one fixed position on the Bottom Dock right control bar (visible whenever `Raw Text` tab OR Dual View is active), with `↺` at the far-most right corner separated from `v`/`^` by a subtle divider (`bottom_dock_ctrl_sep`, `padx=(10, 8)`).
  - Added `messagebox.askyesno` confirmation before restoring a dirty/modified Dialogue Box (`box_uid in _modified_box_uids` or actor/segments differ from load snapshot); untouched boxes restore without prompting.
  - Fixed orphaned `Quick Edit` panel on All Script -> Dialogue transition inside `_update_quick_edit_tab_visibility()` (switching to `"raw"` strictly when hiding a previously visible Quick Edit tab, preserving programmatic `_switch_bottom_tab("quick_edit")` required by `test_t04` and `test_v15_s10`).

### 2.4 Toggleable Edit Ribbon (`View > Toggle Edit Ribbon`)
- **`ui/pa01_layout.py`, `ui/mixins/chrome.py`, `ui/mixins/panels.py`, `misora.py`**:
  - Added `sync_edit_ribbon_visibility(app)` in `ui/pa01_layout.py`, `var_show_edit_ribbon` (persisted in `show_edit_ribbon`, default `True`, registered in `_TK_VAR_ATTRS`) + thin `_on_toggle_edit_ribbon(self)` on `MisoraApp` in `misora.py`, and `View > Toggle Edit Ribbon` in `ui/mixins/chrome.py`.
  - Preserved `PanelsMixin`'s exact 13-callable invariant (`test_mod_07` untouched & green) and `ChromeMixin`'s exact 16-`tk.*Var` invariant (`test_mod_06` untouched & green).
  - Updated `_on_toggle_ngui_ribbon()` to anchor Row 4 under `speaker_view_row` when Row 3 is hidden.

### 2.5 Options & Settings Modal Polish
- **`ui/dialogs/options_modal.py`**:
  - Fixed Live Preview font-size jump via `_resolve_preview_font_tuple()` (resolving via `app.font_manager.resolve_font_parts(...)` / `app._get_dialogue_font_tuple(size)`) applied immediately on `preview_label` creation and on updates (`preview_font_jump_px == 0`, `"Nunito 11 bold"` before & after Live Preview toggle).
  - Replaced vertical button staircases in `Paths & Folders`, `MTL & XUAT Settings`, and `Log` with categorized uniform-width `grid` columns (`sticky="ew"`, symmetric `padx=3`) and tagged all new frames/labels with `_role(...)` for Light/Dark live-preview readability.

---

## 3. Changed Files

### Production Source
- `core/raw_text_snapshot.py`
- `misora.py`
- `ui/dialogs/debug_console.py`
- `ui/dialogs/options_modal.py`
- `ui/dual_view.py`
- `ui/mixins/all_script_view.py`
- `ui/mixins/bottom_dock.py`
- `ui/mixins/chrome.py`
- `ui/mixins/panels.py`
- `ui/pa01_layout.py`

### Tests
- `tests/test_pa02b_headless_contract.py`
- `tests/test_pa02b_live_tk.py` *(new)*
- `tests/test_pa02a_headless_contract.py`
- `tests/test_pa02a_live_tk.py`
- `tests/test_pa01_layout_contract.py`
- `tests/test_p3_s15_selection_drawer_open.py`
- `tests/test_v15_s04_layout_drawer_controls.py`
- `tests/test_v15_s08_release_gate_stress.py`
- `tests/test_v15_s10_all_script_quick_edit.py`
- `tests/test_v15_s11e_polish_splash_menu_tooltips.py`
- `tests/test_misora_ui_integration.py`

---

## 4. Verification Results

| Verification Gate | Command | Result |
|---|---|---|
| BOM-safe in-memory compile | `py -3.12 -B -W error::SyntaxWarning -c ...` | **PASS** (0 errors, 0 warnings) |
| All 31 Headless CI Suites (incl. `test_mod_06`, `test_mod_07`, `test_mod_10`, `test_pa01`, `test_pa02a`, `test_pa02b`) | `py -3.12 -B -W error::SyntaxWarning -m unittest <31 suites>` | **234 / 234 PASS** (0 skip, 0 fail, 0 error, 6.86s) |
| Live-Tk Batch 1 (`PA-02a`, `T-04`, `P3-S15`) | `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_pa02a_live_tk tests.test_t04_overflow_line4_numerator tests.test_p3_s15_selection_drawer_open` | **20 / 20 PASS** (0 skip, 0 fail, 0 error) |
| Live-Tk Batch 2 (`PA-02b`, `S10`, `S04`) | `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_v15_s10_all_script_quick_edit tests.test_v15_s04_layout_drawer_controls tests.test_pa02b_live_tk` | **19 / 19 PASS** (0 skip, 0 fail, 0 error, 42.23s) |
| Live-Tk Extended (`S11e`, `T-03`, `UI integration`) | `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_v15_s11e_polish_splash_menu_tooltips tests.test_stab_w2_01_t03_all_script_highlight tests.test_misora_ui_integration` | **39 PASS, 5 SKIP** (missing proprietary `storydata_1001005.unity3d`), 0 fail, 0 error |
| Bytecode hygiene | `*.pyc` count pre vs post | **158 == 158 (0 new `.pyc` files)** |
| N-4 Symbol Index (`tools/generate_symbol_index.py`) | `py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py` | **DEFERRED UNTIL COMMIT** — script intentionally blocks on dirty `.py` working tree so the generated index pins to a committed SHA; run `py -3.12 -B tools/generate_symbol_index.py` and `--check` immediately after committing the Python changes (agents do not commit per Safety Rule #2). |

---

## 5. Captured QA Screenshots & Metrics (`D:\Reference\Misora-Reference\pa02b_qa_screenshots\`)

All 7 screenshots + `metrics.json` were captured via Win32 `PrintWindow` (`PW_RENDERFULLCONTENT`) and visually verified:
- `01_dialogue_dual_1280_light.png` — `Source — 覇瞳皇帝` / `Target — 覇瞳皇帝`, exact 3-line symmetry (`line1_y_delta_px: 2`), uniform PA-01 vector checkbox, `Log` tab, `[v] | [Original ▾] [↺]` on Bottom Dock right bar, no `↗ Pop-out` on Raw Commands.
- `02_all_script_dual_1280_light.png` — `24px` left rail with PA-01 vector checkbox + lock, `#000`/`#001`/`#002` badges (no `BOX`), PA-01 speaker volume icon (no `♪`), Source & Target actor sub-headers above Dual cells.
- `03_options_modal_appearance_light.png` — `Log` sidebar label, `preview_font_initial == preview_font_after_live_toggle == "Nunito 11 bold"` (`preview_font_jump_px: 0`).
- `04_options_modal_paths_mtl_debug.png` — Categorized uniform-width grid layouts across `Paths & Folders`, `MTL & XUAT Settings`, and `Log` (zero vertical staircase).
- `05_dialogue_dual_1280_dark.png` — Dark theme contrast & readability, `Log` tab active showing `[↗ Pop-out] [v] | [Original ▾] [↺]`.
- `06_snap_960_and_768_dual_125dpi.png` — `960px` & `768px` at simulated 125% DPI (`Row1=37 > Row3=30 > Row4=22`, zero clipping).
- `07_min_620_dual_auto_collapsed.png` — `620×560` Dual disabled & auto-collapsed, `Raw Text` tab restored, zero clipping.
- `metrics.json` — Full quantitative telemetry for all 7 views.
