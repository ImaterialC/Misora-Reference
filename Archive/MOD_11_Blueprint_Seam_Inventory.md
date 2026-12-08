# MOD-11 Pre-PR Blueprint & Seam Inventory (`ShellIntegrationMixin`)

**Repository:** `D:\Misora-Editor`  
**Branch / HEAD:** `main` @ `11260c5b0c39f01f3c83643830b41f9600b57c08`  
**Version (`__init__.__version__`):** `1.4.15.29`  
**Target Module:** `ui/mixins/shell_integration.py` (`ShellIntegrationMixin`)  
**Mode:** Strictly Read-Only Audit on `D:\Misora-Editor` (zero files created, edited, deleted, committed, or pushed inside `D:\Misora-Editor`)

---

## 1. Preflight Check

| Metric | Observed Value | Status |
|---|---|---|
| `git rev-parse --abbrev-ref HEAD` | `main` | Verified |
| `git rev-parse HEAD` | `11260c5b0c39f01f3c83643830b41f9600b57c08` | Verified |
| `git status --short --untracked-files=all` | *(empty)* | Clean |
| `__init__.__version__` | `"1.4.15.29"` | Verified |
| `pre_pyc_count` | `145` | Recorded |
| `misora.py` line count | `15,664` | Verified |
| `MisoraApp.__bases__` | `(ChromeMixin, PanelsMixin, SideDrawerMixin, SpeakerAutocompleteMixin, AllScriptViewMixin, tk.Tk)` | Verified |

---

## 2. Exact Candidate Inventory in `MisoraApp` (`misora.py`)

### 2.1 Collision, Alias & `super()` Audit

- **Absent names from prompt checklist (`0` definitions in `MisoraApp`):** `_setup_drag_and_drop`, `_on_drop_files`, `_is_supported_drop_file`, `_open_directory_in_explorer`, `_open_in_external_editor`, `_load_app_version` (`_get_app_version` is a module-level function at `L235–253`, not a `MisoraApp` method).
- **Existing mixin note:** `_sync_external_editor_menu` is already extracted in `ChromeMixin` (`ui/mixins/chrome.py`).
- **`super()` calls:** `0` across all 27 EXTRACT candidates.
- **Class-body aliases:** `0` across all 27 EXTRACT candidates (`on_open_bepinex_folder` is a `def` wrapper calling `self.on_open_project_folder()`, not an assignment alias).
- **Name collisions:** `0` collisions with `ChromeMixin`, `PanelsMixin`, `SideDrawerMixin`, `SpeakerAutocompleteMixin`, `AllScriptViewMixin`, `tk.Tk`, `tk.Misc`, or `tk.Wm`.

---

### 2.2 Recommended EXTRACT Candidates (`27` methods, `919` lines)

#### A. Drag & Drop Subsystem (`5` EXTRACT, `351` lines)

- **Preceding neighbor:** `[033] _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None` (`L1977–2024`, `48L`, stays in `MisoraApp`)
- **Interleaved kernel method:** `[036] on_force_open_file(self) -> None` (`L2164–2172`, `9L`, **KEEP** — raw/plain-text file open handler)
- **Following neighbor:** `[040] _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None` (`L2395–2495`, `101L`, **KEEP** — see §2.3)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Immediate Neighbors (`prev` / `next`) | Disposition |
|---:|---|---|---:|---|---|---|
| 034 | `_init_drag_and_drop(self) -> None` | `L2029–2139` | 111 | `[]` | `_configure_editor_rich_tags` / `_cleanup_drag_and_drop` | **EXTRACT** |
| 035 | `_cleanup_drag_and_drop(self) -> None` | `L2141–2162` | 22 | `[]` | `_init_drag_and_drop` / `on_force_open_file` | **EXTRACT** |
| 037 | `_check_batch_safety(self, files: List[Path]) -> bool` | `L2174–2213` | 40 | `[]` | `on_force_open_file` / `_on_dnd_settings_dialog` | **EXTRACT** |
| 038 | `_on_dnd_settings_dialog(self) -> None` | `L2215–2303` | 89 | `[]` | `_check_batch_safety` / `_handle_dropped_paths` | **EXTRACT** |
| 039 | `_handle_dropped_paths(self, paths: List[Path]) -> None` | `L2305–2393` | 89 | `[]` | `_on_dnd_settings_dialog` / `_process_opened_folder` | **EXTRACT** |

#### B. External Editor & File-List Context Menu (`9` EXTRACT, `125` lines)

- **Preceding neighbor:** `[231] open_project(self, workspace_path: Union[str, Path]) -> bool` (`L12132–12268`, `137L`, stays in `MisoraApp`)
- **Following neighbor:** `[241] on_launch_datamine(self) -> None` (`L12411–12479`, `69L`, EXTRACT in Cluster C)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Immediate Neighbors (`prev` / `next`) | Disposition |
|---:|---|---|---:|---|---|---|
| 232 | `_on_results_right_click(self, event: tk.Event) -> str` | `L12273–12289` | 17 | `[]` | `open_project` / `_on_opened_files_right_click` | **EXTRACT** |
| 233 | `_on_opened_files_right_click(self, event: tk.Event) -> str` | `L12291–12298` | 8 | `[]` | `_on_results_right_click` / `_show_file_context_menu` | **EXTRACT** |
| 234 | `_show_file_context_menu(self, event: tk.Event, target_path: Path) -> None` | `L12300–12352` | 53 | `[]` | `_on_opened_files_right_click` / `_open_containing_folder` | **EXTRACT** |
| 235 | `_open_containing_folder(self, target_path: Path) -> None` | `L12354–12362` | 9 | `[]` | `_show_file_context_menu` / `_launch_editor_on_file` | **EXTRACT** |
| 236 | `_launch_editor_on_file(self, exe: str, target_path: Path) -> None` | `L12364–12378` | 15 | `[]` | `_open_containing_folder` / `_choose_app_and_open` | **EXTRACT** |
| 237 | `_choose_app_and_open(self, target_path: Path) -> None` | `L12380–12384` | 5 | `[]` | `_launch_editor_on_file` / `_copy_to_clipboard` | **EXTRACT** |
| 238 | `_copy_to_clipboard(self, text: str) -> None` | `L12386–12389` | 4 | `[]` | `_choose_app_and_open` / `on_set_external_editor` | **EXTRACT** |
| 239 | `on_set_external_editor(self) -> None` | `L12392–12401` | 10 | `[]` | `_copy_to_clipboard` / `on_clear_external_editor` | **EXTRACT** |
| 240 | `on_clear_external_editor(self) -> None` | `L12403–12406` | 4 | `[]` | `on_set_external_editor` / `on_launch_datamine` | **EXTRACT** |

#### C. Datamine Launcher & `.unity3d` File Association (`4` EXTRACT, `153` lines)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Immediate Neighbors (`prev` / `next`) | Disposition |
|---:|---|---|---:|---|---|---|
| 241 | `on_launch_datamine(self) -> None` | `L12411–12479` | 69 | `[]` | `on_clear_external_editor` / `on_select_datamine_exe` | **EXTRACT** |
| 242 | `on_select_datamine_exe(self) -> None` | `L12481–12495` | 15 | `[]` | `on_launch_datamine` / `on_open_datamine_folder` | **EXTRACT** |
| 243 | `on_open_datamine_folder(self) -> None` | `L12497–12501` | 5 | `[]` | `on_select_datamine_exe` / `on_open_backups_folder` | **EXTRACT** |
| 312 | `on_register_unity3d_association(self) -> None` | `L15433–15496` | 64 | `[]` | `on_clear_dialogue_skeleton` / `on_about` | **EXTRACT** |

#### D. Folder & Explorer Openers (`7` EXTRACT, `76` lines)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Immediate Neighbors (`prev` / `next`) | Disposition |
|---:|---|---|---:|---|---|---|
| 244 | `on_open_backups_folder(self) -> None` | `L12506–12508` | 3 | `[]` | `on_open_datamine_folder` / `on_open_project_folder` | **EXTRACT** |
| 245 | `on_open_project_folder(self) -> None` | `L12510–12521` | 12 | `[]` | `on_open_backups_folder` / `on_open_bepinex_folder` | **EXTRACT** |
| 246 | `on_open_bepinex_folder(self) -> None` | `L12523–12525` | 3 | `[]` | `on_open_project_folder` / `on_open_program_folder` | **EXTRACT** |
| 247 | `on_open_program_folder(self) -> None` | `L12527–12528` | 2 | `[]` | `on_open_bepinex_folder` / `on_open_xuat_text_folder` | **EXTRACT** |
| 248 | `on_open_xuat_text_folder(self) -> None` | `L12530–12558` | 29 | `[]` | `on_open_program_folder` / `on_open_redirected_resources_folder` | **EXTRACT** |
| 249 | `on_open_redirected_resources_folder(self) -> None` | `L12560–12580` | 21 | `[]` | `on_open_xuat_text_folder` / `on_open_selected_search_folder` | **EXTRACT** |
| 250 | `on_open_selected_search_folder(self) -> None` | `L12582–12587` | 6 | `[]` | `on_open_redirected_resources_folder` / `on_open_paths_dialog` | **EXTRACT** |

#### E. Shell Config Dialog & Debug Log File Opener (`2` EXTRACT, `214` lines)

| Idx | Method & Signature | Lines (`start–end`) | Line Count | Decorators | Immediate Neighbors (`prev` / `next`) | Disposition |
|---:|---|---|---:|---|---|---|
| 048 | `_on_open_debug_log_file(self) -> None` | `L2991–3001` | 11 | `[]` | `_on_debug_settings_changed` / `_on_clear_debug_log_file` | **EXTRACT** *(uses `os.startfile` / `subprocess.Popen(["xdg-open", ...])`; called by `ChromeMixin._build_menu` and `on_open_paths_dialog`)* |
| 251 | `on_open_paths_dialog(self) -> None` | `L12589–12791` | 203 | `[]` | `on_open_selected_search_folder` / `on_open_mtl_settings` | **EXTRACT** *(configures OS paths/exes, reveals `CONFIG_PATH` in Explorer, opens folders in Explorer)* |

*(Total proposed extraction: **27 methods**, **919 lines** removed from `misora.py`.)*

---

### 2.3 Standalone Dialog / Helper Disposition Audit & Kernel Boundary Exclusions (`KEEP` in `misora.py`)

#### A. Audited Disposition Items (Recommended `KEEP` in `misora.py`)

| Idx | Method | Lines (`Count`) | Disposition | Rationale |
|---:|---|---:|---|---|
| 040 | `_process_opened_folder` | `L2395–2495` (101) | **KEEP** | Shared document-open + search-scope kernel called by `__init__` (`L755`), `on_open_folder` (`L9954`), and `_handle_dropped_paths` (`L2388`); contains zero OS/shell calls; directly patched/invoked in `test_s9c_workspace_safety.py` & `test_misora_ui_integration.py`. |
| 313 | `on_about` | `L15498–15607` (110) | **KEEP** | **AST-LOCKED:** `tests/test_v15_s08_release_gate_stress.py:390-400` AST-scans `misora.py` specifically for `FunctionDef` named `on_about` to verify zero hardcoded version literals (`1.4.x`/`1.5.x`). Also application identity modal, not OS/shell integration. |
| 314 | `on_support_me` | `L15609–15620` (12) | **KEEP** | Help/Creator support dialog launcher paired directly with `on_about`; delegates to `SupportMeDialog`. |
| 049 | `_on_clear_debug_log_file` | `L3003–3006` (4) | **KEEP** | Pure `self.logger.clear_log_file()` + `self.show_toast(...)`; zero OS/shell calls; belongs with `_on_debug_settings_changed` (`L2977–2988`). |
| 303 | `_on_xuat_cleanup_settings_dialog` | `L15082–15095` (14) | **KEEP** | XUAT Cleanup domain dialog launcher (`XuatCleanupSettingsDialog`), paired with `_on_toggle_xuat_safety_backup` (`L15052–15080`) and `on_clean_archive_xuat` (`L15143–15171`). |
| 007 / 008 | `safe_clipboard_get` / `safe_clipboard_set` | `L856–885` (11+18) | **KEEP** | Core Tk clipboard retry/CRLF-normalization primitives used across dialogue/box/script/MTL copy-paste paths. |
| 044 | `_detect_environment` | `L2562–2590` (29) | **KEEP** | Startup `__init__` environment/project initializer paired with `_set_project_folder`, `_resolve_xuat_text_root`, `_resolve_project_search_roots`, `_get_backup_dir`. |
| 252–254 | `on_open_mtl_settings` / `on_open_ai_prompt_settings` / `on_open_translator_assistant` | `L12796–12806` (3+3+3) | **KEEP** | MTL / Translator Suite dialog/drawer triggers. |
| 310 | `on_open_auto_word_wrap` | `L15361–15369` (9) | **KEEP** | Tools / Word Wrap dialog trigger. |

#### B. Explicit Kernel Boundary Exclusions (`MUST STAY` in `misora.py`)

| Symbol | Lines (`Count`) | Role |
|---|---:|---|
| `_get_app_version` *(module-level)* | `L235–253` (19) | Single-source version loader (`__init__.__version__`); AST-scanned by `test_v15_s08_release_gate_stress.py`. |
| `_on_app_exit` | `L916–983` (68) | Exit save/discard prompt, after-sweep, prefs flush, `_cleanup_drag_and_drop()`, `destroy()`. |
| `_teardown_app_resources` | `L998–1154` (157) | Idempotent Tk/worker/Toplevel/`_TK_VAR_ATTRS` teardown; calls `_cleanup_drag_and_drop()`. |
| `_on_root_destroy` | `L1156–1158` (3) | `<Destroy>` root guard calling `_teardown_app_resources()`. |
| `_load_user_prefs` / `_save_user_prefs` | `L1274–1517` (152+91) | Persistent `misora_config.json` serialization & DPAPI credential guard. |
| `on_force_open_file` | `L2164–2172` (9) | Raw/plain-text open override bypassing extension checks. |
| `open_file` | `L4483–4768` (286) | Core document loader (Unity3D bundle / v2 / plain text) & fingerprint guard. |
| `on_save` | `L8926–9138` (213) | Core document/bundle save & XUAT sync dispatcher. |
| `on_open_file` / `on_open_folder` | `L9909–9954` (37+8) | Primary file/folder menu open commands (`on_open_folder` calls `_process_opened_folder`). |
| `on_save_project` / `on_open_project` | `L12039–12060`, `L12121–12130` (22+10) | `.misora` workspace save/open commands. |

---

## 3. Exhaustive Free-Global, Import & State Dependency Map (27 EXTRACT Methods)

### 3.1 Module-Level Globals, Functions, Constants & Classes Referenced

| Symbol | Canonical Origin in `misora.py` | Consuming EXTRACT Methods | Recommended Import / Seam in `ui/mixins/shell_integration.py` |
|---|---|---|---|
| `tk` | `import tkinter as tk` (`L28`) | `_on_dnd_settings_dialog`, `_show_file_context_menu`, `on_launch_datamine`, `on_open_paths_dialog` | Direct `import tkinter as tk` (shares exact `tkinter` module object with `misora.tk`, preserving `patch.object(misora.tk, "Menu", ...)`). |
| `ttk` | `from tkinter import ttk` (`L34`) | `_on_dnd_settings_dialog`, `on_launch_datamine`, `on_open_paths_dialog` | Direct `from tkinter import ttk`. |
| `messagebox` | `from tkinter import messagebox` (`L34`) | `_check_batch_safety`, `_on_dnd_settings_dialog`, `_handle_dropped_paths`, `_launch_editor_on_file`, `on_launch_datamine`, `on_open_datamine_folder`, `on_open_project_folder`, `on_open_xuat_text_folder`, `on_open_redirected_resources_folder`, `on_open_selected_search_folder`, `on_open_paths_dialog`, `_on_open_debug_log_file`, `on_register_unity3d_association` | Direct `from tkinter import messagebox` (same `tkinter.messagebox` module object as `misora.messagebox`). |
| `filedialog` | `from tkinter import filedialog` (`L34`) | `_choose_app_and_open`, `on_set_external_editor`, `on_select_datamine_exe`, `on_open_paths_dialog` | Direct `from tkinter import filedialog` (same `tkinter.filedialog` module object as `misora.filedialog`). |
| `os` | `import os` (`L20`) | `_on_open_debug_log_file` (`os.startfile`) | Direct `import os` (module attribute lookup at call time). |
| `sys` | `import sys` (`L25`) | `_init_drag_and_drop`, `_cleanup_drag_and_drop`, `on_launch_datamine`, `_on_open_debug_log_file` | Direct `import sys` (module attribute lookup `sys.platform` / `sys.executable` at call time). |
| `subprocess` | `import subprocess` (`L24`) | `_open_containing_folder`, `_launch_editor_on_file`, `on_launch_datamine`, `on_open_datamine_folder`, `on_open_backups_folder`, `on_open_project_folder`, `on_open_program_folder`, `on_open_xuat_text_folder`, `on_open_redirected_resources_folder`, `on_open_selected_search_folder`, `on_open_paths_dialog`, `_on_open_debug_log_file` | Direct `import subprocess` (module attribute lookup `subprocess.Popen` at call time). |
| `ctypes` | `import ctypes` (`L15`) | `_init_drag_and_drop`, `_cleanup_drag_and_drop`, `on_register_unity3d_association` | Direct `import ctypes`. |
| `wintypes` | `if sys.platform == "win32": from ctypes import wintypes` (`L44–46`) | `_init_drag_and_drop`, `_cleanup_drag_and_drop` | `if sys.platform == "win32": from ctypes import wintypes`. |
| `winreg` | `if sys.platform == "win32": import winreg` (`L44–45`) | `on_register_unity3d_association` | `if sys.platform == "win32": import winreg`. |
| `Path` | `from pathlib import Path` (`L33`) | `_init_drag_and_drop`, `_check_batch_safety`, `_handle_dropped_paths`, `_on_results_right_click`, `_show_file_context_menu`, `_open_containing_folder`, `_launch_editor_on_file`, `_choose_app_and_open`, `on_set_external_editor`, `on_launch_datamine`, `on_select_datamine_exe`, `on_open_datamine_folder`, `on_open_project_folder`, `on_open_xuat_text_folder`, `on_open_redirected_resources_folder`, `on_open_selected_search_folder`, `on_open_paths_dialog` | Direct `from pathlib import Path`. |
| `List`, `Optional`, `Tuple` | `from typing import ...` (`L35`) | Signatures & local annotations | Direct `from typing import List, Optional, Tuple`. |
| `SCRIPT_DIR` | `misora.py` module global (`L49`) | `on_open_program_folder`, `on_open_paths_dialog`, `on_register_unity3d_association` | `resolve_legacy_symbol("SCRIPT_DIR", _DEFAULT_SCRIPT_DIR)` inside method bodies (`_DEFAULT_SCRIPT_DIR = Path(__file__).resolve().parents[2]`). |
| `CONFIG_PATH` | `misora.py` module global (`L205`) | `on_open_paths_dialog` | `resolve_legacy_symbol("CONFIG_PATH", _DEFAULT_CONFIG_PATH)` inside `on_open_paths_dialog`. |
| `DEBUG_LOG_PATH` | `misora.py` module global (`L206`) | `_on_open_debug_log_file`, `on_open_paths_dialog` | `resolve_legacy_symbol("DEBUG_LOG_PATH", _DEFAULT_DEBUG_LOG_PATH)` inside method bodies. |
| `MISORA_WORKSPACE_EXT` | `from [misora.]core import MISORA_WORKSPACE_EXT` (`L104`/`L144`) | `_handle_dropped_paths` | `resolve_legacy_symbol("MISORA_WORKSPACE_EXT", MISORA_WORKSPACE_EXT)` inside `_handle_dropped_paths`. |
| `best_contrast_fg` | `from ui.theme_utils import best_contrast_fg` (`L68`) | `_on_dnd_settings_dialog`, `_show_file_context_menu`, `on_launch_datamine`, `on_open_paths_dialog` | `resolve_legacy_callable("best_contrast_fg", best_contrast_fg)` inside method bodies. |
| `safe_grab_release` | `from ui.dialogs.common import safe_grab_release` (`L168`) | `_on_dnd_settings_dialog`, `on_launch_datamine`, `on_open_paths_dialog` | `resolve_legacy_callable("safe_grab_release", safe_grab_release)` inside method bodies. |

*(Confirmed: `windnd` is not imported or referenced anywhere in `D:\Misora-Editor`.)*

### 3.2 Tk Variables (`tk.*Var`) Created or Referenced

| Method | Line | Variable / Expression | `master=` | In `MisoraApp._TK_VAR_ATTRS`? | Teardown Coverage |
|---|---:|---|---|---|---|
| `_on_dnd_settings_dialog` | `L2240` | `var_filter = tk.BooleanVar(master=dlg, value=...)` | `master=dlg` | N/A (dialog-local) | Swept by `_teardown_app_resources()` child `tk.Toplevel` loop (`L1105–1126`) |
| `_on_dnd_settings_dialog` | `L2256` | `var_batch = tk.StringVar(master=dlg, value=...)` | `master=dlg` | N/A (dialog-local) | Swept by `_teardown_app_resources()` child `tk.Toplevel` loop |
| `_on_dnd_settings_dialog` | `L2265` | `var_size = tk.StringVar(master=dlg, value=...)` | `master=dlg` | N/A (dialog-local) | Swept by `_teardown_app_resources()` child `tk.Toplevel` loop |
| `on_launch_datamine` | `L12431` | `skip_var = tk.BooleanVar(master=dlg, value=False)` | `master=dlg` | N/A (dialog-local) | Swept by `_teardown_app_resources()` child `tk.Toplevel` loop |
| `on_open_paths_dialog` | `L12643` | `var_use_default_bak = tk.BooleanVar(master=dlg, value=(self.backup_folder is None))` | `master=dlg` | N/A (dialog-local) | Swept by `_teardown_app_resources()` child `tk.Toplevel` loop |
| `on_open_paths_dialog` | `L12761–12762` | References `self.scope_var` and `self.folder_path_var` | `master=self` (in `ChromeMixin`) | **YES** (`L990`, `L995`) | Detached in `_teardown_app_resources()` (`L1143–1145`) |

Zero scalar `self.*` `tk.*Var` attributes are created by the 27 EXTRACT methods.

### 3.3 `after()` / `after_idle()` / `after_cancel()` & Timer Attributes

- `_init_drag_and_drop` (`L2120`): `self.after(50, self._handle_dropped_paths, dropped)` inside the Win32 `WM_DROPFILES` `_wndproc`.
- No named `self._*_after_id` timer attribute is stored.
- `_teardown_app_resources()` cancels all pending `after` jobs globally via `self.tk.call("after", "info")` (`L1031–1038`) and calls `self._cleanup_drag_and_drop()` (`L1154`); `_on_app_exit()` likewise sweeps `after info` (`L954–960`) and calls `self._cleanup_drag_and_drop()` (`L978`).

### 3.4 `self.<attr>` State, Outbound Calls & Inbound Callers

- **`self.<attr>` writes:** `_dnd_in_progress`, `_drop_hwnd`, `_wndprocs`, `dnd_batch_threshold`, `dnd_size_threshold_mb`, `dnd_filter_binary`, `external_editor_path`, `datamine_exe`, `_datamine_confirm_skip`, `backup_folder`, `project_folder`, `bepinex_project_folder`, `xuat_search_roots`.
- **`self.<attr>` reads (including `getattr`):** `_dnd_in_progress`, `_wndprocs`, `dnd_batch_threshold`, `dnd_size_threshold_mb`, `dnd_filter_binary`, `theme`, `logger`, `lbl_status`, `_result_line_map`, `active_search_results`, `txt_results`, `txt_opened_files`, `_opened_files_line_map`, `open_documents`, `current_file_path`, `is_dirty`, `notepadpp_path`, `external_editor_path`, `datamine_exe`, `_datamine_confirm_skip`, `backup_folder`, `project_folder`, `bepinex_project_folder`, `xuat_search_roots`, `selected_search_folder`, `scope_var`, `folder_path_var`.
- **Outbound `self.<method>()` calls:**
  - `MisoraApp`: `_save_user_prefs`, `_process_opened_folder`, `open_file`, `open_project`, `close_file`, `close_others`, `close_all_files`, `close_all_unmodified`, `on_save`, `_save_document_entry`, `_get_backup_dir`, `_get_project_display_path`, `_set_project_folder`.
  - `ChromeMixin`: `show_toast`.
  - `tk.Tk` / `tk.Misc`: `update_idletasks`, `winfo_id`, `after`, `clipboard_clear`, `clipboard_append`, `wait_window`.
  - Intra-mixin: `_handle_dropped_paths`, `_check_batch_safety`, `_show_file_context_menu`, `_open_containing_folder`, `_launch_editor_on_file`, `_choose_app_and_open`, `_copy_to_clipboard`, `on_select_datamine_exe`, `on_open_project_folder`, `on_open_paths_dialog`, `_on_open_debug_log_file`.
- **Inbound callers:**
  - `misora.py`: `__init__` (`L692`: `_init_drag_and_drop`), `_on_app_exit` (`L978`: `_cleanup_drag_and_drop`), `_teardown_app_resources` (`L1154`: `_cleanup_drag_and_drop`), `_bind_shortcuts` (`L4288`: `on_launch_datamine` on `<F9>`).
  - `ui/mixins/chrome.py` (`ChromeMixin._build_menu` & `_sync_external_editor_menu`): `L400` `on_open_paths_dialog`, `L405` `on_open_backups_folder`, `L409` `on_open_project_folder`, `L413` `on_open_xuat_text_folder`, `L417` `on_open_redirected_resources_folder`, `L421` `on_open_selected_search_folder`, `L425` `on_open_program_folder`, `L430` `on_register_unity3d_association`, `L513` `on_launch_datamine`, `L519` `on_select_datamine_exe`, `L523` `on_open_datamine_folder`, `L592` `_on_open_debug_log_file`, `L596` `_on_dnd_settings_dialog`, `L934` `on_set_external_editor`, `L935` `on_clear_external_editor`.
  - `ui/mixins/panels.py` (`PanelsMixin._build_main_panels`): `L163` `_on_results_right_click`, `L227` `_on_opened_files_right_click`.

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

### 4.1 AST / `inspect.getsource` / Source Scans Over `misora.py`

| Test File & Lines | Target / Behavior | Moving 27 EXTRACT Candidates Breaks It? |
|---|---|---|
| `tests/test_v15_s08_release_gate_stress.py:390-400` | AST-walks `misora.py`, `core/mtl_engine.py`, `assets/splash.py` for `FunctionDef` named `_get_app_version`, `_load_app_version`, or `on_about` and rejects hardcoded `1.4.x`/`1.5.x` constants. | **Safe ONLY because `on_about` is KEEP in `misora.py`.** |
| `tests/test_mod_06_ui_mixins_chrome_extract.py:68-71, 234-238` | Asserts `ChromeMixin in MisoraApp.__bases__`, `MisoraApp.__bases__[-1] is tk.Tk`, MRO order, and AST-scans `MisoraApp._teardown_app_resources`. | **No** |
| `tests/test_mod_07_ui_mixins_panels_extract.py:71-77, 266-270` | Same MRO & `_teardown_app_resources` AST checks for `PanelsMixin`. | **No** |
| `tests/test_mod_08_ui_mixins_side_drawer_extract.py:86-92, 346-350` | Same MRO & `_teardown_app_resources` AST checks for `SideDrawerMixin`. | **No** |
| `tests/test_mod_09_ui_mixins_speaker_autocomplete_extract.py:78-84, 277-281` | Same MRO & `_teardown_app_resources` AST checks for `SpeakerAutocompleteMixin`. | **No** |
| `tests/test_mod_10_ui_mixins_all_script_view_extract.py:70-73, 214-218` | Same MRO & `_teardown_app_resources` AST checks for `AllScriptViewMixin`. | **No** |
| `tests/test_stab_w2_03_t08b1_narrow_reachability.py:309-327` | AST-scans `misora.py` asserting all 4 `winfo_ismapped` calls belong to `_redraw_pixel_rulers`. | **No** |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:467-481` | Reads `misora.py` + `ui/mixins/panels.py` verifying `get_icon(...)` strings. | **No** |
| `tests/test_v15_s03_all_script_preview_paste.py:384-387` | Scans `misora.py` + `assets/preview_frames.py` for `AtlasAdv` refs. | **No** |
| `tests/test_p3_s11_mtl_threading.py:100-135` | AST-scans `misora.py` for MTL worker/queue functions. | **No** |

### 4.2 `mock.patch` / `patch.object` Seams

| Test File & Line | Patch Expression | Target Method(s) | Status Under `ShellIntegrationMixin` |
|---|---|---|---|
| `tests/test_v15_s11b_scanner_save_preview.py:390` | `patch.object(misora.tk, "Menu", SpyMenu)` | `_show_file_context_menu` | **Works** (`import tkinter as tk` shares module object with `misora.tk`). |
| `tests/test_s9c_workspace_safety.py:68-69` | `patch.object(self.app, "_process_opened_folder")`, `patch.object(self.app, "show_toast")` | `_handle_dropped_paths` | **Works** (`self._process_opened_folder`, `self.show_toast`). |
| `tests/test_stab_w1_08_state_undo_lifecycle_safety.py:548, 579` | `app._cleanup_drag_and_drop = MagicMock()` | `_on_app_exit` | **Works** (instance override). |
| `tests/test_stab_w1_11_bundle_external_fingerprint.py:204` | `app._cleanup_drag_and_drop = lambda: None` | `_teardown_app_resources` | **Works** (instance override). |
| `tests/test_mod_06_ui_mixins_chrome_extract.py:179, 185` | `mock.patch.object(misora, "DEBUG_LOG_PATH", ...)` | `_on_open_debug_log_file`, `on_open_paths_dialog` | **Works** when resolved via `resolve_legacy_symbol("DEBUG_LOG_PATH", ...)`. |

### 4.3 Direct Mentions of Candidate & Audited Methods in `tests/*.py`

- **EXTRACT methods mentioned:**
  - `_cleanup_drag_and_drop`: `test_stab_w1_08_state_undo_lifecycle_safety.py:548, 579`; `test_stab_w1_11_bundle_external_fingerprint.py:204`
  - `_on_dnd_settings_dialog`: `test_s8a_dialog_grab_safety.py:140`
  - `_handle_dropped_paths`: `test_s9c_workspace_safety.py:70`
  - `_show_file_context_menu`: `test_v15_s11b_scanner_save_preview.py:391`
  - `on_open_paths_dialog`: `test_s8a_dialog_grab_safety.py:198`
- **Audited KEEP methods mentioned:**
  - `_process_opened_folder`: `test_misora_ui_integration.py:162, 167, 172, 179`; `test_s9c_workspace_safety.py:68`
  - `on_about`: `test_phase4_import_export_preview.py:99`; `test_v15_s01_stability_remediation.py:433`; `test_v15_s05_speaker_console_about.py:277, 393`; `test_v15_s08_release_gate_stress.py:394`; `test_v15_s11e_polish_splash_menu_tooltips.py:376`
  - `_on_xuat_cleanup_settings_dialog`: `test_v15_s07_xuat_cleanup_archive.py:621`
  - `safe_clipboard_get` / `safe_clipboard_set`: `test_p3_s04_ast_mutations.py:227-228`; `test_p3_s07_undo_locks_raw.py:115`; `test_p3_s13_ribbon_shortcuts.py:339`; `test_phase2_required.py:101, 482, 518-533`; `test_stab_w1_09_jpkey_provenance_xuat_clear.py:147-148`; `test_stab_w2_04_t15_cross_file_clipboard_meta.py:12..354`; `test_v15_s03_all_script_preview_paste.py:269..350`; `test_v15_s08_release_gate_stress.py:356`; `test_v15_s11d_import_ux_productivity.py:547..557`

### 4.4 Recommended Targeted `tests.*` Gate Sub-Batches (Fixture-Independent)

1. **Sub-batch 1 (MOD-01..11 Extraction Gates):**
   `tests.test_mod_11_ui_mixins_shell_integration_extract`, `tests.test_mod_10_ui_mixins_all_script_view_extract`, `tests.test_mod_09_ui_mixins_speaker_autocomplete_extract`, `tests.test_mod_08_ui_mixins_side_drawer_extract`, `tests.test_mod_07_ui_mixins_panels_extract`, `tests.test_mod_06_ui_mixins_chrome_extract`, `tests.test_mod_05_ui_dialogs_xuat_extract`, `tests.test_mod_04_ui_dialogs_mtl_extract`, `tests.test_mod_03_ui_dialogs_common_extract`, `tests.test_mod_02_ui_widgets_extract`, `tests.test_mod_01_ui_foundation_extract`
2. **Sub-batch 2 (Direct Shell/DnD/Context-Menu/Grab Consumers):**
   `tests.test_s8a_dialog_grab_safety`, `tests.test_s9c_workspace_safety`, `tests.test_v15_s11b_scanner_save_preview`, `tests.test_stab_w2_04_t15_cross_file_clipboard_meta`, `tests.test_p3_s15_selection_drawer_open`
3. **Sub-batch 3 (Teardown, Lifecycle & Security):**
   `tests.test_stab_w0_02_teardown_lifecycle`, `tests.test_stab_w0_03_timer_dialog_hygiene`, `tests.test_stab_w1_08_state_undo_lifecycle_safety`, `tests.test_stab_w1_11_bundle_external_fingerprint`, `tests.test_p3_s12_lifecycle_security`
4. **Sub-batch 4 (Release Gate AST & Menu/About/Tooltip):**
   `tests.test_v15_s08_release_gate_stress`, `tests.test_v15_s05_speaker_console_about`, `tests.test_v15_s11e_polish_splash_menu_tooltips`, `tests.test_v15_s01_stability_remediation`, `tests.test_p3_s23_dead_code_cleanup`

---

## 5. Final Hygiene Check

- `pre_pyc_count`: `145`
- `post_pyc_count`: `145` (`post_pyc_count == pre_pyc_count`)
- `git status --short --untracked-files=all` in `D:\Misora-Editor`: *(empty — zero modified or untracked files)*
