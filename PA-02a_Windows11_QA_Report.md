# PA-02a Windows 11 GUI/DPI QA & Live-Tk Polish Report

- **Target PR:** `#32` (`feat/pa-02a-bottom-dock-debug-pyw`)
- **Checked-out Base Commit (`HEAD`):** `b01347c5e0d71f627b10fe7c46efb9e4c07043fb` (local working tree holds uncommitted Part 1 live-Tk polish fixes + live-Tk test module; NO `git commit` and NO `git push` per `misora-safety.md` Rule 2)
- **Internal Version (`__init__.__version__`):** `1.4.15.38` (unchanged)
- **Scope:** Strictly `PA-02a` (`ui/dual_view.py`: absent, `ui/dialogs/options_modal.py`: absent)
- **Environment:** Windows 11 · Python `3.12` (`py -3.12 -B -W error::SyntaxWarning` & `pyw -3.12`) · Host display `1920x1080` at `96 DPI` (`100%`, `tk scaling = 1.3333`) + simulated `125%` DPI scaling (`tk scaling = 1.6683`)
- **Date:** `2026-12-07`
- **Screenshots Directory:** `D:\Reference\Misora-Reference\pa02a_qa_screenshots\`

---

## 1. Part 1 — Live-Tk Polish Items & Teardown Bug Fixes Applied

1. **`ui/dialogs/debug_console.py` (`_set_level`, Pop-out Theme Parity, Icon & Teardown):**
   - Stored `self._last_theme` in `DebugConsoleView.apply_theme(theme)` and extracted `_apply_level_button_styles()`, invoked from both `apply_theme()` and `_set_level(level)` so clicking `All` / `INFO` / `WARN` / `ERROR` immediately updates active/inactive pill colors (`misora_pink` accent vs `bg_panel`).
   - Updated `DebugConsoleView._build()` to resolve the initial palette from `getattr(getattr(self.controller, "app", None), "theme", None)` (falling back to `winfo_toplevel().theme`), ensuring Pop-out `Toplevel` windows inherit Light or Dark theme accurately on open.
   - Updated `DebugConsoleController.open_popout()` to set `bg=app_theme["bg_panel"]` and apply `assets.icon.apply_window_icon(window)` when `isinstance(window, tk.Toplevel)`.
   - Added `DebugConsoleController.apply_theme(theme)` (updating both the open Pop-out `Toplevel` background and all attached `DebugConsoleView` instances) and wired `BottomDockMixin._update_bottom_tab_styles()` to invoke it so live Light <-> Dark switches update both docked and Pop-out consoles immediately.
   - **Live-Tk Teardown Leak Fixed in `DebugConsoleView._on_destroy()`:** Removed the `StringVar` trace (`self._search.trace_remove("write", trace_id)`), cleared child widget `ToolTip` references (`_tooltip`), and cleared `_level` / `_search` / `_level_buttons` / `_entries` / `_last_theme` on destroy. Before this fix, `tests/test_stab_w0_02_teardown_lifecycle.py` (`test_01`, `test_02`, `test_07`) failed because the destroyed `DebugConsoleView`'s `StringVar` + `CallWrapper` retained a strong reference to `MisoraApp`. After the fix, `weakref.ref(app)()` releases cleanly to `None`.

2. **`ui/mixins/bottom_dock.py` (`txt_raw_text` Read-Only Tint & Dynamic Tooltips):**
   - Added `_compute_readonly_tint(bg_hex)` (`-8` RGB shift on Light `bg_editor` e.g. `#faf8fe -> #f2f0f6`; `+8` RGB shift on Dark `bg_editor` e.g. `#181820 -> #202028`) and applied it to `self.raw_text_body` and `self.txt_raw_text` in `_build_bottom_dock()` and `_update_bottom_tab_styles()`, keeping `txt_raw_text` visually distinct from editable boxes (`txt_dialogue`, `txt_quick_edit`) while preserving high WCAG contrast (`#221833` on `#f2f0f6` and `#ffffff` on `#202028`, both `> 13:1`).
   - Verified `btn_bottom_collapse` (`"Collapse Bottom Dock"` <-> `"Expand Bottom Dock"`) and `btn_restore_dialogue_box` tooltips update dynamically via `ToolTip.set_text()`.

3. **`misora.py` (`MisoraApp.destroy()` & Dark `TCombobox` Readonly Map):**
   - Added `"ToolTip"` and `"DebugConsoleController"` to the final `MisoraApp.destroy()` attribute-clearing sweep so `_raw_text_restore_tooltip`, `_bottom_collapse_tooltip`, and `_debug_console_controller` drop any remaining instance references cleanly.
   - Added `style.map("TCombobox", ...)` for `"readonly"` state in `_apply_styles()` so `TCombobox` inherits themed `fieldbackground` / `foreground`.

4. **`tests/test_pa02a_live_tk.py` (New Live-Tk Verification Module):**
   - Added 4 live-Tk tests covering:
     1. `DebugConsoleView._set_level()` active pill switching + Pop-out Light/Dark theme parity + `txt_raw_text` read-only tint & WCAG contrast.
     2. `WM_DELETE_WINDOW` and `[↙ Re-dock]` teardown without closing `logger` or leaving orphan timers + `weakref.ref(app)` release.
     3. Bottom Dock collapse/expand (`v` <-> `^`) + tab click reopen + dynamic tooltip sync.
     4. `Raw Text` tab display + `[↺ Restore Dialogue Box]` on normal edited box (1 Undo), locked box (lock preserved + 1 Undo), Box 0 `Meta` (disabled), and `Quick Edit` tab visibility across Dialogue vs All Script modes.

---

## 2. Part 2.1 — Windowless `pyw` & Console Fallback (`DEC-05`)

- **`misora.bat` (`pyw -3.12` via `start ""`):**
  - Launched `cmd.exe /c D:\Misora-Editor\misora.bat --no-splash`: `cmd.exe` exited with `rc=0` in `0.059s` (no lingering black CMD window); `pythonw` (`pyw -3.12`) presented the `'Misora: Story Editor'` window.
  - Note on local `misora_config.json` session restore: when restoring the user's pre-existing `.unity3d` session file, `UnityPy` emitted a non-empty `UnityVersionFallbackWarning` (`571` bytes) to `sys.stderr`, which `core/boot_guard.py` lazily recorded into `misora_boot_crash.log` (subsequently deleted so the working tree stays clean).
  - Under real `pyw -3.12` with `restore_session=False` (clean startup without `UnityPy` warnings), **no** `misora_boot_crash.log` (0-byte or otherwise) was created.
- **`misora_console.bat` (`--console`):**
  - Launched `py -3.12` (`proc='python'`) with console stdout/stderr diagnostics attached (`[INFO] [UI / Theme / Config] Misora initialized...` printed directly to console output) and created no `misora_boot_crash.log`.
- **`core/boot_guard.py` (Isolated `pyw -3.12` Verification in Temp Dir):**
  - Empty `sys.stderr.write("")` + `flush()` -> **no** `misora_boot_crash.log` created.
  - `sys.stderr.write("pyw-stderr-marker\n")` -> created `misora_boot_crash.log` containing `"pyw-stderr-marker"`.
  - Unhandled pre-Tk `RuntimeError("pyw-early-crash-marker")` -> `sys.excepthook` wrote `[Misora early-boot crash]` + traceback to `misora_boot_crash.log`.
  - All temp logs cleaned up (`misora_boot_crash.log` absent in `D:\Misora-Editor`).

---

## 3. Part 2.2 — Post-Final-Edit Test Gates (`py -3.12 -B -W error::SyntaxWarning`)

| Gate | Command / Scope | Result | Notes |
|---|---|---|---|
| **BOM-safe in-memory compile** | `utf-8-sig` `compile()` across all tracked `.py` files + `tests/test_pa02a_live_tk.py` | **PASS (`154` files)** | 0 warnings, 0 errors |
| **30 CI Headless Suites** (`.github/workflows/ci-headless.yml`) | `py -3.12 -B -W error::SyntaxWarning -m unittest ...` (all 30 modules incl. `test_pa02a_headless_contract`, `test_mod_07`, `test_mod_10`) | **226 / 226 PASS** (`10.177s`) | `0 SKIP / 0 FAIL / 0 ERROR` |
| **12 Live Windows 11 Tk Suites** | `test_t04_overflow_line4_numerator`, `test_v15_s10_all_script_quick_edit`, `test_v15_s11c_quick_edit_unified`, `test_v15_s11e_polish_splash_menu_tooltips`, `test_s7_undo_speaker_safety`, `test_stab_w0_02_teardown_lifecycle`, `test_stab_w0_03_timer_dialog_hygiene`, `test_stab_w2_03_t08b1_narrow_reachability`, `test_pa01_layout_helpers`, `test_pa01_layout_contract`, `test_misora_ui_integration`, `test_pa02a_live_tk` | **123 run: 118 PASS, 5 SKIP (`storydata_1001005.unity3d` missing fixture), 0 FAIL, 0 ERROR** (`191.366s`) | All 5 skips are pre-existing missing proprietary fixture skips |
| **N-4 Symbol Index Check** | Not regenerated on uncommitted tree | Deferred until commit | `tools/generate_symbol_index.py` requires committed indexed `.py` sources |
| **Repo & Bytecode Hygiene** | `git status --short`, `.pyc` scan | **0 tracked `.pyc`**; **0 new `.pyc`** during `-B` test gates | `156` ignored `__pycache__/*.pyc` (newest `11:01:48` from `misora.bat`/`misora_console.bat` launch without `-B`); `__version__ = "1.4.15.38"`; 0 PA-02b files |

---

## 4. Part 2.3 — Visual QA Screenshots & Measured Geometries (`pa02a_qa_screenshots/`)

Captured via Win32 `PrintWindow` from live `MisoraApp` on Windows 11 (`metrics.json` saved alongside PNGs):

| Screenshot | Geometry / Theme / Mode | Measured Dock & Control Metrics | Visual Verification |
|---|---|---|---|
| `01_dialogue_raw_text_light.png` | `1280x760` · Light (`Misora Purple & White`) · Dialogue mode | `bottom_view_h = 200`, `bottom_tab_bar_w = 898`, `bottom_tab_bar_h = 23`; `quick_edit` hidden (`mapped=false`); `txt_raw_text_bg = "#f2f0f6"` vs `txt_dialogue_bg = "#faf8fe"`; `restore_state = "normal"` | 3 visible tabs (`Raw Commands \| Raw Text \| Debug Console`), `Raw Text` active showing Japanese actor + dialogue snapshot, `[↺ Restore Dialogue Box]`, `[Original]`, `[↗ Pop-out]`, `[v]`. |
| `02_all_script_quick_edit_light.png` | `1280x760` · Light · All Script mode | All 4 tabs visible (`raw_commands`, `raw_text`, `quick_edit`, `debug_console`); clicking Box #2 card synced `current_box_idx = 1`, `quick_edit_synced_text`, and `raw_text_synced_preview` (`ミソラ`) | `[BOX #002] ミソラ` highlighted in All Script; all 4 Bottom Dock tabs rendered unclipped; `Raw Text` displays synced Box #2 snapshot. |
| `03_dialogue_box0_meta_raw_text.png` | `1280x760` · Light · Dialogue mode · Box 0 `Meta` | `is_box0_active = true`, `restore_state = "disabled"` | `[↺ Restore Dialogue Box]` disabled; `Raw Text` displays `"Meta (Box 0) is metadata, not a dialogue box. Restore is disabled."`. |
| `04_debug_console_docked_and_popout_light.png` | `1280x760` · Light · `Debug Console` + Pop-out `Toplevel` | `dock_warn_bg = "#7b42bc"`, `dock_all_bg = "#ffffff"`, `popout_bg = "#ffffff"`, `popout_view_bg = "#ffffff"`, `popout_redock_text = "↙ Re-dock"` | Docked `WARN` pill visibly highlighted filtering to `[WARNING]`; Pop-out `Toplevel` styled in Light Theme with Misora icon and `[↙ Re-dock]`. |
| `05_bottom_dock_collapsed.png` | `1280x760` · Light · Collapsed | `bottom_view_h = 32`, `bottom_tab_bar_h = 23`, `collapsed = true`, `collapse_btn_text = "^"`, `collapse_tooltip = "Expand Bottom Dock"` | Dock collapsed cleanly to `32px` strip; tab bar, `[↗ Pop-out]`, and `[^]` toggle 100% visible and reachable. |
| `06_dark_theme_raw_text_and_console.png` | `1280x760` · Dark (`Misora Classic (Dark)`) · `Raw Text` + Pop-out | `txt_raw_text_bg = "#202028"`, `txt_raw_text_fg = "#ffffff"`, `txt_dialogue_bg = "#181820"`, `popout_bg = "#1e1e26"`, `INFO = "#68b5f3"`, `WARN = "#f5c26b"`, `ERROR = "#ff7da7"` | Subtle dark read-only tint on `Raw Text`; Pop-out `Toplevel` updated live to Dark Theme with high-contrast semantic log colors and zero rendering glitches. |
| `07_snap_768_and_min_620_125dpi.png` | `768x720` @ simulated `125%` DPI (`tk scaling = 1.6683`) & `620x560` min width | `768`: `tab_bar_w = 664`, `popout` `544..628`, `collapse` `632..662` (`clipped = false`); `620`: `tab_bar_w = 516`, `popout` `396..480`, `collapse` `484..514` (`clipped = false`) | Zero clipping across `Raw Commands \| Raw Text \| Debug Console`, `[↗ Pop-out]`, and `[v]` at both `768px` @ 125% DPI and `620x560`. |

---

## 5. Modified & Added Files (`D:\Misora-Editor`)

- `M` [ui/dialogs/debug_console.py](file:///D:/Misora-Editor/ui/dialogs/debug_console.py)
- `M` [ui/mixins/bottom_dock.py](file:///D:/Misora-Editor/ui/mixins/bottom_dock.py)
- `M` [misora.py](file:///D:/Misora-Editor/misora.py)
- `??` [tests/test_pa02a_live_tk.py](file:///D:/Misora-Editor/tests/test_pa02a_live_tk.py)

Working tree left uncommitted and unpushed for Project Lead visual sign-off.
