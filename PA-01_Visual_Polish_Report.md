# Misora: Story Editor — PA-01 Visual Polish & Dialogue Box Terminology QA Report

- **Branch:** `feat/pa-01-menu-ribbon-layout`
- **Base Commit (`HEAD`):** `e538c67597df64ee50ed879d6e6b2c0565f8fca9` (uncommitted Windows 11 working tree; no `git commit`, no `git push`)
- **Version (`__init__.py`):** `1.4.15.38`
- **Date:** 2026-12-07
- **Screenshot Directory:** `D:\Reference\Misora-Reference\pa01_qa_screenshots\`

---

## 1. Visual Polish Items Implemented (6/6)

1. **4 New Additive Vector Icons + Legacy Red Pin Restored (`tools/generate_pa01_icons.py`):**
   - Added vector generators (`CANVAS=256`, `OUT_SIZE=64` RGBA) for `grad`, `ruby`, `fmt_sub`, and `fmt_sup`, generating both light and dark variants under `assets/icons/pa01/{light,dark}/` without overwriting legacy PNGs (total 60 generated PA-01 icons).
   - Restored legacy red `assets/icons/pin.png` on `btn_pin_speaker` across `ui/mixins/panels.py` and `misora.py`, preserving ON/OFF highlight and `DEF-06` (`_is_speaker_pinned`).

2. **Row 1 — No Icon-Only Collapse (`ui/pa01_layout.py`, `ui/mixins/panels.py`):**
   - Removed `btn_prev` and `btn_next` from adaptive icon-only collapsing and kept text labels (`Dialogue` / `All Script`, `Preview`, `< Prev | Box X / N | Next >` / `Meta`) visible at narrow snapped widths (`768px` and `620px`) using `18x18` icons and crisp vertical centering (`sticky="nsw"` / `"ns"` / `"nse"`, `pady=5`, `row1_h = 32px`).

3. **Row 3 — Drop Redundant "Box" Suffix & Decouple Compact Threshold (`ui/pa01_layout.py`, `ui/mixins/panels.py`):**
   - Shortened Row-3 Box cluster wide labels to `Select | Cut | Copy | Insert | Replace`, keeping all full `"Dialogue Box"` / `"dialogue box"` / `"Dialogue Box(es)"` wording in tooltips and toast notifications.
   - Kept side-panel auto-collapse at `PA01_NARROW_WIDTH = 1000` and decoupled toolbar/footer icon-only compact threshold to `PA01_COMPACT_TOOLBAR_WIDTH = 760`.
   - Adjusted `left_rail` (`width=28`) and `right_rail` (`width=36`) plus Row-3 `padx=3, pady=4` (`row3_h = 26px`) so `"MTL"` on the right rail and `"Redo"` in Row 3 remain unclipped at `768x720`.

4. **Row 4 (NGUI) — Representational Fonts, Icons & Square Compact Minimum (`ui/pa01_layout.py`, `ui/mixins/panels.py`):**
   - Wired `grad` -> `btn_grad`, `ruby` -> `btn_ruby`, `fmt_sub` -> `btn_format_buttons["Sub"]`, and `fmt_sup` -> `btn_format_buttons["Sup"]`.
   - Applied representational fonts on `btn_format_buttons`: `B` (`bold`), `I` (`italic`), `U` (`underline`), `S` (`overstrike`).
   - Enforced square minimum compact footprints (`>= 24px` wide for Row-4 buttons in compact mode) while keeping equal child heights (`20px`, `row4_h = 22px`) and strict hierarchy `Row 1 (32px) > Row 3 (26px) > Row 4 (22px)`.

5. **Lower Minimum Window Size + Adaptive Compact Footer (`misora.py`, `ui/mixins/chrome.py`, `ui/pa01_layout.py`):**
   - Lowered `MisoraApp.minsize` from `(720, 620)` to `(620, 560)` in `misora.py`.
   - Packed `self.action_bar` (`before=self.h_paned`) in `ui/mixins/chrome.py` so shrinking to `620x560` keeps the bottom footer visible without clipping.
   - Added `sync_pa01_footer_labels()` in `ui/pa01_layout.py`: below `760px`, footer labels shorten to `"Sync XUAT"`, `"Revert"`, `"Save / Patch"` and restore full labels when `>= 760px` (preserving the `"Dialogue Box"` tooltip on `btn_revert`).

6. **Preserved Official "Dialogue Box" Terminology & Widget Lifecycle Fix (`misora.py`, `ui/mixins/all_script_view.py`, `ui/mixins/chrome.py`, `ui/mixins/panels.py`, `ui/pa01_layout.py`):**
   - Preserved all official `"Dialogue Box"` / `"dialogue box"` / `"Dialogue Box(es)"` tooltips and notifications while keeping `DEC-04` (`"Some selected"`).
   - Updated `MisoraApp.destroy()` in `misora.py` (`_dead_widgets` cleanup) to clear `_w._tooltip` (canceling timers and clearing `widget`/`_label`/`tip_window`) and `_w._pa01_icon_ref` before `gc.collect()`, eliminating a `Button <-> ToolTip` reference cycle that previously kept `ImageTk.PhotoImage` / `tkapp` alive until background-thread GC and triggered `Tcl_AsyncDelete` during sequential Tk suite runs.

---

## 2. Refreshed QA Screenshots & Measured Layout Metrics

From `D:\Reference\Misora-Reference\pa01_qa_screenshots\metrics.json`:

| Capture | Window Size | `row1_h / row3_h / row4_h` | Header Overlap (`L-C / C-R`) | Nav Text | Mode Flags (`narrow / compact`) | Footer Labels |
|---|---|---|---|---|---|---|
| `02_wide_1280_dialogue_ngui_on_partial.png` | Wide (`1280px`) | `32 / 26 / 22` | `false / false` | `Box 1 / 4` | `false / false` | `Also update matching XUAT .txt dictionary on Save`, ` Revert Box`, ` Save File / Patch Bundle (Ctrl+Shift+S)` |
| `06_snap_768_dialogue.png` | Snapped (`768px`) | `32 / 26 / 22` | `false / false` | `Box 1 / 4` | `true / false` | `Also update matching XUAT .txt dictionary on Save`, ` Revert Box`, ` Save File / Patch Bundle (Ctrl+Shift+S)` |
| `08_wide_1280_dark_theme.png` | Dark (`1280px`) | `32 / 26 / 22` | `false / false` | `Box 1 / 4` | `false / false` | `Also update matching XUAT .txt dictionary on Save`, ` Revert Box`, ` Save File / Patch Bundle (Ctrl+Shift+S)` |
| `10_min_620_dialogue.png` | Min (`620x560`) | `32 / 26 / 22` | `false / false` | `Box 1 / 4` | `true / true` | `Sync XUAT`, `Revert`, `Save / Patch` |

Compact Row-4 button widths at `620x560` (`10_min_620_dialogue.png`):
- `player`: `26x22`, `color`: `24x20`, `grad`: `24x20`, `clear`: `29x20`, `ruby`: `24x20`, `B`: `29x20`, `I`: `26x20`, `U`: `26x20`, `S`: `26x20`, `Sub`: `24x20`, `Sup`: `24x20`, `Size`: `29x20` (`swatch`: `20x20`).

Visual inspection notes (`read_file` on `02`, `06`, `08`, `10`):
- `02` & `08`: Light and Dark themes render crisp Row-1 (`Dialogue`, `All Script`, `Preview`, `< Prev | Box 1 / 4 | Next >`), shortened Row-3 Box labels (`Select | Cut | Copy | Insert | Replace`), and Row-4 NGUI icons/fonts (`Grad`, `Ruby`, `B`, `I`, `U`, `S`, `Sub`, `Sup`) with legacy red `Pin`.
- `06`: At `768x720`, left/right drawers auto-collapse cleanly, Row 1 keeps full text labels without collapsing, and both `Redo` (Row 3) and `MTL` (right rail) fit unclipped.
- `10`: At `620x560`, Row 1 retains `Dialogue`, `All Script`, `Preview`, `< Prev | Box 1 / 4 | Next >`, Row 3/4 collapse to icon-only square buttons (`>= 24px` wide), and the footer displays `Sync XUAT | Revert | Save / Patch` cleanly inside the bottom frame.

---

## 3. Post-Final-Edit Verification Gates

1. **BOM-safe In-Memory Compile:**
   - Command: `py -3.12 -B -W error::SyntaxWarning -c "..."` (`utf-8-sig` over `git ls-files '*.py'`)
   - Result: `COMPILE PASS: 149 tracked Python files`
2. **29 CI Headless Suites (`.github/workflows/ci-headless.yml`):**
   - Command: `py -3.12 -B -W error::SyntaxWarning -m unittest ...` (all 29 CI headless modules)
   - Result: `Ran 203 tests in 6.543s — OK` (`0 FAIL, 0 ERROR, 0 SKIP`)
3. **18 Live Windows 11 Tk Suites (Single-Process Full Run):**
   - Command: `py -3.12 -B -W error::SyntaxWarning -m unittest ...` (`test_misora_ui_integration`, `test_p3_s13_ribbon_shortcuts`, `test_p3_s14_toolbar_search_ui`, `test_p3_s15_selection_drawer_open`, `test_phase5_mtl_security_preview`, `test_stab_w2_01_t03_all_script_highlight`, `test_stab_w2_03_t08b1_narrow_reachability`, `test_stab_w2_04_t15_cross_file_clipboard_meta`, `test_t01_empty_state_overlay`, `test_t02_next_tooltip`, `test_t04_overflow_line4_numerator`, `test_t08a_tooltip_clamping`, `test_v15_s03_all_script_preview_paste`, `test_v15_s04_layout_drawer_controls`, `test_v15_s05_speaker_console_about`, `test_v15_s09_core_fixes_54d`, `test_v15_s11d_import_ux_productivity`, `test_v15_s11e_polish_splash_menu_tooltips`)
   - Result: `Ran 164 tests in 257.384s — OK (skipped=5)` (`0 FAIL, 0 ERROR`)
4. **Hygiene & Scope Guards:**
   - `.pyc` count after all runs: `152` (identical to baseline; 0 new `.pyc` files generated)
   - `__init__.py`: `__version__ = "1.4.15.38"`
   - `tools/generate_symbol_index.py --check` expectedly exited 1 because `git status` has uncommitted working-tree changes (no commit/push performed per Project Lead instruction).

---

## 4. Changed & Added Files (`git status --short`)

Modified tracked files (15):
- `misora.py`
- `tools/generate_pa01_icons.py`
- `ui/pa01_layout.py`
- `ui/mixins/all_script_view.py`
- `ui/mixins/chrome.py`
- `ui/mixins/panels.py`
- `tests/test_p3_s14_toolbar_search_ui.py`
- `tests/test_p3_s15_selection_drawer_open.py`
- `tests/test_pa01_layout_contract.py`
- `tests/test_pa01_layout_helpers.py`
- `tests/test_stab_w2_03_t08b1_narrow_reachability.py`
- `tests/test_v15_s04_layout_drawer_controls.py`
- `tests/test_v15_s09_core_fixes_54d.py`
- `tests/test_v15_s11d_import_ux_productivity.py`
- `tests/test_v15_s11e_polish_splash_menu_tooltips.py`

Added untracked icon assets (8):
- `assets/icons/pa01/dark/fmt_sub.png`
- `assets/icons/pa01/dark/fmt_sup.png`
- `assets/icons/pa01/dark/grad.png`
- `assets/icons/pa01/dark/ruby.png`
- `assets/icons/pa01/light/fmt_sub.png`
- `assets/icons/pa01/light/fmt_sup.png`
- `assets/icons/pa01/light/grad.png`
- `assets/icons/pa01/light/ruby.png`
