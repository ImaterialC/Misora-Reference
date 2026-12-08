# `MOD-08` Pre-PR Blueprint & Seam Inventory (`SideDrawerMixin`)

**Target Repository:** `D:\Misora-Editor` (strictly read-only audit)  
**Baseline:** `main` @ `05410783885e2d89d8eaac186556dc7fc12a3a4b` (`v1.4.15.26`)  
**Target Module:** `ui/mixins/side_drawer.py` (`SideDrawerMixin`)  
**Date:** 2026-12-04  

---

## 1. Preflight Check (Verified)

| Check | Observed Value | Status |
|---|---|---|
| `git rev-parse HEAD` | `05410783885e2d89d8eaac186556dc7fc12a3a4b` | PASS |
| `git rev-parse --abbrev-ref HEAD` | `main` | PASS |
| `git status --short --untracked-files=all` | *(empty)* | PASS |
| `__init__.__version__` | `1.4.15.26` | PASS |
| `pre_pyc_count` | `145` | RECORDED |
| `misora.py` line count | `17,994` | PASS |

---

## 2. Exact Candidate Method Inventory in `MisoraApp` (`misora.py`)

`MisoraApp` currently inherits `(ChromeMixin, PanelsMixin, tk.Tk)`.  
Total candidate methods for `SideDrawerMixin`: **22 methods** (**631 lines** of method bodies across 2 regions: `L4340–L4984` contiguous cluster of 21 methods = 625 lines, plus `_toggle_side_drawer_pin` at `L15116–L15121` = 6 lines).

### 2.1 Candidate Side-Drawer Methods (22 Methods — Move to `ui/mixins/side_drawer.py`)

#### A. Drawer Shell & Tab Builders (3 methods, 360 lines)

| Symbol | Lines | Count | Decorators | Exact Signature | Immediate Neighboring Methods |
|---|---|---|---|---|---|
| `_build_side_drawer` | `L4340–L4402` | 63L | *(none)* | `def _build_side_drawer(self) -> None:` | Prev: `_insert_compiled_ngui_text` (`L4202–L4335`); Next: `_build_customize_tab` (`L4404–L4626`) |
| `_build_customize_tab` | `L4404–L4626` | 223L | *(none)* | `def _build_customize_tab(self, parent: tk.Frame) -> None:` | Prev: `_build_side_drawer` (`L4340–L4402`); Next: `_build_glossary_tab` (`L4628–L4701`) |
| `_build_glossary_tab` | `L4628–L4701` | 74L | *(none)* | `def _build_glossary_tab(self, parent: tk.Frame) -> None:` | Prev: `_build_customize_tab` (`L4404–L4626`); Next: `_open_side_drawer` (`L4703–L4713`) |

#### B. Drawer Visibility, Pin & Tab-Switching Handlers (5 methods, 59 lines)

| Symbol | Lines | Count | Decorators | Exact Signature | Immediate Neighboring Methods |
|---|---|---|---|---|---|
| `_open_side_drawer` | `L4703–L4713` | 11L | *(none)* | `def _open_side_drawer(self, tab: str='customize') -> None:` | Prev: `_build_glossary_tab` (`L4628–L4701`); Next: `_close_side_drawer` (`L4715–L4724`) |
| `_close_side_drawer` | `L4715–L4724` | 10L | *(none)* | `def _close_side_drawer(self) -> None:` | Prev: `_open_side_drawer` (`L4703–L4713`); Next: `_toggle_side_drawer` (`L4726–L4730`) |
| `_toggle_side_drawer` | `L4726–L4730` | 5L | *(none)* | `def _toggle_side_drawer(self, tab: str) -> None:` | Prev: `_close_side_drawer` (`L4715–L4724`); Next: `_switch_side_drawer_tab` (`L4732–L4758`) |
| `_switch_side_drawer_tab` | `L4732–L4758` | 27L | *(none)* | `def _switch_side_drawer_tab(self, tab: str) -> None:` | Prev: `_toggle_side_drawer` (`L4726–L4730`); Next: `_on_font_pref_changed` (`L4760–L4787`) |
| `_toggle_side_drawer_pin` | `L15116–L15121` | 6L | *(none)* | `def _toggle_side_drawer_pin(self) -> None:` | Prev: `on_open_paths_dialog` (`L14909–L15111`); Next: `on_open_mtl_settings` (`L15126–L15128`) |

#### C. Customize-Tab UI Handlers (9 methods, 149 lines)

| Symbol | Lines | Count | Decorators | Exact Signature | Immediate Neighboring Methods |
|---|---|---|---|---|---|
| `_on_font_pref_changed` | `L4760–L4787` | 28L | *(none)* | `def _on_font_pref_changed(self) -> None:` | Prev: `_switch_side_drawer_tab` (`L4732–L4758`); Next: `_on_custom_font_selected` (`L4789–L4797`) |
| `_on_custom_font_selected` | `L4789–L4797` | 9L | *(none)* | `def _on_custom_font_selected(self) -> None:` | Prev: `_on_font_pref_changed` (`L4760–L4787`); Next: `_refresh_custom_fonts` (`L4799–L4810`) |
| `_refresh_custom_fonts` | `L4799–L4810` | 12L | *(none)* | `def _refresh_custom_fonts(self) -> None:` | Prev: `_on_custom_font_selected` (`L4789–L4797`); Next: `_open_fonts_folder` (`L4812–L4822`) |
| `_open_fonts_folder` | `L4812–L4822` | 11L | *(none)* | `def _open_fonts_folder(self) -> None:` | Prev: `_refresh_custom_fonts` (`L4799–L4810`); Next: `_adjust_dialogue_font_size` (`L4824–L4830`) |
| `_adjust_dialogue_font_size` | `L4824–L4830` | 7L | *(none)* | `def _adjust_dialogue_font_size(self, delta: int) -> None:` | Prev: `_open_fonts_folder` (`L4812–L4822`); Next: `_pick_theme_color` (`L4832–L4847`) |
| `_pick_theme_color` | `L4832–L4847` | 16L | *(none)* | `def _pick_theme_color(self, key: str) -> None:` | Prev: `_adjust_dialogue_font_size` (`L4824–L4830`); Next: `_commit_theme_hex` (`L4849–L4869`) |
| `_commit_theme_hex` | `L4849–L4869` | 21L | *(none)* | `def _commit_theme_hex(self, key: str) -> None:` | Prev: `_pick_theme_color` (`L4832–L4847`); Next: `_apply_theme_preset` (`L4871–L4892`) |
| `_apply_theme_preset` | `L4871–L4892` | 22L | *(none)* | `def _apply_theme_preset(self, preset_name: str) -> None:` | Prev: `_commit_theme_hex` (`L4849–L4869`); Next: `_reset_customization_defaults` (`L4894–L4916`) |
| `_reset_customization_defaults` | `L4894–L4916` | 23L | *(none)* | `def _reset_customization_defaults(self) -> None:` | Prev: `_apply_theme_preset` (`L4871–L4892`); Next: `_filter_glossary` (`L4918–L4931`) |

#### D. Glossary-Tab Handlers (5 methods, 63 lines)

| Symbol | Lines | Count | Decorators | Exact Signature | Immediate Neighboring Methods |
|---|---|---|---|---|---|
| `_filter_glossary` | `L4918–L4931` | 14L | *(none)* | `def _filter_glossary(self) -> None:` | Prev: `_reset_customization_defaults` (`L4894–L4916`); Next: `_render_glossary_list` (`L4933–L4955`) |
| `_render_glossary_list` | `L4933–L4955` | 23L | *(none)* | `def _render_glossary_list(self) -> None:` | Prev: `_filter_glossary` (`L4918–L4931`); Next: `_on_glossary_click` (`L4957–L4964`) |
| `_on_glossary_click` | `L4957–L4964` | 8L | *(none)* | `def _on_glossary_click(self, event: tk.Event) -> str:` | Prev: `_render_glossary_list` (`L4933–L4955`); Next: `_on_glossary_double_click` (`L4966–L4969`) |
| `_on_glossary_double_click` | `L4966–L4969` | 4L | *(none)* | `def _on_glossary_double_click(self, event: tk.Event) -> str:` | Prev: `_on_glossary_click` (`L4957–L4964`); Next: `_insert_selected_glossary_tag` (`L4971–L4984`) |
| `_insert_selected_glossary_tag` | `L4971–L4984` | 14L | *(none)* | `def _insert_selected_glossary_tag(self) -> None:` | Prev: `_on_glossary_double_click` (`L4966–L4969`); Next: `_insert_text_wrapper` (`L4986–L5048`, **KEEP**) |

### 2.2 Explicit Boundary & Theme Kernel Exclusions (MUST STAY in `misora.py`)

#### Theme & Font Kernel Methods (MUST STAY in `misora.py`)

| Symbol | Lines | Count | Decorators | Exact Signature | Reason to Keep in `misora.py` |
|---|---|---|---|---|---|
| `_detect_active_preset_name` | `L1814–L1819` | 6L | *(none)* | `def _detect_active_preset_name(self) -> str:` | Shared theme kernel queried by drawer & prefs |
| `_is_dark_color` | `L1822–L1824` | 3L | `@staticmethod` | `def _is_dark_color(hex_color: str) -> bool:` | Used across theme/styling kernel |
| `_is_light_theme` | `L1826–L1828` | 3L | *(none)* | `def _is_light_theme(self) -> bool:` | Used by theme/gutter/styles kernel (`L2080–2081`, etc.) |
| `_shift_hex` | `L1831–L1838` | 8L | `@staticmethod` | `def _shift_hex(hex_color: str, delta: int) -> str:` | Core color math helper used in `_apply_theme_and_fonts_live`, `_apply_styles`, etc. |
| `_tag_role` | `L1840–L1843` | 4L | *(none)* | `def _tag_role(self, widget: tk.Widget, role: str) -> tk.Widget:` | Core live-retheming widget role registry used across entire app |
| `dialogue_font_family` | `L1846–L1848` | 3L | `@property` | `def dialogue_font_family(self) -> str:` | Public app font property backed by `self.prefs` + `font_manager` |
| `dialogue_font_family` | `L1851–L1855` | 5L | `@dialogue_font_family.setter` | `def dialogue_font_family(self, value: str) -> None:` | Public app font setter |
| `dialogue_font_size` | `L1858–L1860` | 3L | `@property` | `def dialogue_font_size(self) -> int:` | Public app font property |
| `dialogue_font_size` | `L1863–L1867` | 5L | `@dialogue_font_size.setter` | `def dialogue_font_size(self, value: int) -> None:` | Public app font setter |
| `_get_available_font_families` | `L1869–L1873` | 5L | *(none)* | `def _get_available_font_families(self) -> Tuple[str, ...]:` | Tk font enumeration kernel |
| `_resolve_active_dialogue_font_parts` | `L1875–L1879` | 5L | *(none)* | `def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:` | Font resolution kernel via `self.font_manager` |
| `_get_dialogue_font_tuple` | `L1881–L1892` | 12L | *(none)* | `def _get_dialogue_font_tuple(self, size: Optional[int]=None, *styles: str) -> Tuple[Any, ...]:` | Shared dialogue font tuple builder |
| `_apply_theme_and_fonts_live` | `L1894–L2257` | 364L | *(none)* | `def _apply_theme_and_fonts_live(self, save: bool=True) -> None:` | App-wide live widget walk, editor/gutter/ruler/glossary/MTL re-theme & save kernel |
| `_sweep_cstyle_tags` | `L2264–L2270` | 7L | *(none)* | `def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:` | Editor compiled NGUI tag cleanup kernel |
| `_configure_editor_rich_tags` | `L2272–L2319` | 48L | *(none)* | `def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:` | Editor rich-tag styling kernel |
| `_apply_styles` | `L2897–L3254` | 358L | *(none)* | `def _apply_styles(self) -> None:` | Global `ttk.Style` configuration kernel |

#### Adjacent Non-Drawer Methods (MUST STAY in `misora.py`)

- `_insert_text_wrapper` (`L4986–L5048`, 63L): Adjacent immediately after `_insert_selected_glossary_tag`, but is a general editor NGUI wrapper helper (touches `txt_box0_summary`, `_card_widgets`, `txt_continuous`, `txt_dialogue`). Notably, `_insert_selected_glossary_tag` calls `self.apply_ngui_wrapper(...)` and `self.on_insert_ruby()`, NOT `_insert_text_wrapper`.
- `on_open_translator_assistant` (`L15134–L15136`, 3L): Translator suite shortcut/menu action (`self._toggle_side_drawer("mtl")`) — keep with Translator Suite / MTL handlers.
- `_build_mtl_tab` (`L15155–L15245`, 91L) and `_build_mtl_all_script_pane`..`_on_mtl_drawer_apply_engine` (`L15247–L15980`): Belong to the MTL Drawer subsystem (separate future extraction unit), called via `self._build_mtl_tab(self.tab_mtl_frame)` and `self._refresh_mtl_drawer_box()`.

### 2.3 `super()`, Class-Body Aliases & Collision Audit

- **`super()` calls inside the 22 candidate methods:** `0`.
- **Class-body aliases on `MisoraApp`:** None of the 22 candidate names are aliased in `MisoraApp` body (`MisoraApp` class-body assigns are strictly `_TK_VAR_ATTRS` at `L1280`, `_prompt_insert_ruby = on_insert_ruby` at `L5192`, `on_copy_script_triple_enter = on_copy_script` at `L7160`, `_MTL_DRAWER_*` at `L15141–L15150`, `on_apply_translation_clipboard = on_paste_cross_box` at `L17545`).
- **Name collisions with `ChromeMixin`, `PanelsMixin`, `tk.Tk`, `tk.Misc`, `tk.Wm`:** `0` collisions across all 22 candidate methods.

---

## 3. Exhaustive Free-Global, Import & State Dependency Map

### 3.1 Module-Level Globals / Imports Referenced Inside the 22 Candidate Methods (13 Symbols)

| Symbol | Origin in `misora.py` | Canonical Origin Module | Used In (Method:Lines) | Seam / Import Strategy for `ui/mixins/side_drawer.py` |
|---|---|---|---|---|
| `tk` | `L28` (`import tkinter as tk`) | `tkinter` (stdlib) | `_build_side_drawer:L4343,4345,4393,4396,4399`; `_build_customize_tab:L4404–4617`; `_build_glossary_tab:L4628–4689`; `_render_glossary_list:L4936`; `_on_glossary_click:L4957`; `_on_glossary_double_click:L4966` | Direct `import tkinter as tk` |
| `ttk` | `L34` (`from tkinter import ttk`) | `tkinter.ttk` (stdlib) | `_build_side_drawer:L4348,4356,4364,4373,4383`; `_build_customize_tab:L4434,4474,4487,4495,4543,4553,4619`; `_build_glossary_tab:L4692` | Direct `from tkinter import ttk` |
| `colorchooser` | `L34` (`from tkinter import colorchooser`) | `tkinter.colorchooser` (stdlib) | `_pick_theme_color:L4834` | `from tkinter import colorchooser` + `resolve_legacy_symbol("colorchooser", colorchooser)` inside `_pick_theme_color` |
| `os` | `L20` (`import os`) | `os` (stdlib) | `_open_fonts_folder:L4818` | Direct `import os` (or `resolve_legacy_symbol("os", os)` if patchable) |
| `sys` | `L25` (`import sys`) | `sys` (stdlib) | `_open_fonts_folder:L4817` | Direct `import sys` + `resolve_legacy_symbol("sys", sys)` if needed for `sys.platform` test patching |
| `BUILTIN_FONT_PRESETS` | `L115 / L155` (`from core import BUILTIN_FONT_PRESETS`) | `core.font_manager` (re-exported by `core`) | `_build_customize_tab:L4432,4437`; `_on_font_pref_changed:L4763` | Import from `core.font_manager` as fallback + `resolve_legacy_symbol("BUILTIN_FONT_PRESETS", BUILTIN_FONT_PRESETS)` inside methods |
| `PRESET_GLOBAL` | `L115 / L155` (`from core import PRESET_GLOBAL`) | `core.font_manager` (re-exported by `core`) | `_build_customize_tab:L4431,4432` | Import from `core.font_manager` as fallback + `resolve_legacy_symbol("PRESET_GLOBAL", PRESET_GLOBAL)` inside `_build_customize_tab` |
| `HEX_COLOR_RE` | `L63` (`from ui.theme_utils import HEX_COLOR_RE`) | `ui.theme_utils` | `_commit_theme_hex:L4856` | Import from `ui.theme_utils` as fallback + `resolve_legacy_symbol("HEX_COLOR_RE", HEX_COLOR_RE)` inside `_commit_theme_hex` |
| `THEME_PRESETS` | `L63` (`from ui.theme_utils import THEME_PRESETS`) | `ui.theme_utils` | `_build_customize_tab:L4546`; `_apply_theme_preset:L4879` | Import from `ui.theme_utils` as fallback + `resolve_legacy_symbol("THEME_PRESETS", THEME_PRESETS)` inside methods |
| `create_tooltip` | `L72` (`from ui.widgets import create_tooltip`) | `ui.widgets` | `_build_side_drawer:L4371,4381,4391`; `_build_customize_tab:L4443,4483,4494,4502,4552,4560,4626`; `_build_glossary_tab:L4653,4699` | Import from `ui.widgets` as fallback + `resolve_legacy_callable("create_tooltip", create_tooltip)` inside methods |
| `DEFAULT_PREFS` | `L256` (`DEFAULT_PREFS: Dict[str, Any] = ...`) | `misora.py` (module-level dict; NOT yet in `core/` or `ui/`) | `_reset_customization_defaults:L4895,4896,4897,4898,4900` | **SEAM NOTE:** Resolve dynamically via `resolve_legacy_symbol("DEFAULT_PREFS", _FALLBACK_DEFAULT_PREFS)` where `_FALLBACK_DEFAULT_PREFS` mirrors `dialogue_font_family`, `dialogue_font_size`, `raw_font_size`, `ui_font_size`, and `theme` (`THEME_PRESETS["Misora Purple & White"]`) — see Section 4.1 for why fallback completeness matters when `misora.py` is loaded under non-`"misora"` module names (`misora_main`, `misora_s1`..`s3`). |
| `NGUI_GLOSSARY_ITEMS` | `L269` (`NGUI_GLOSSARY_ITEMS: List[Dict[str, str]] = ...`) | `misora.py` (module-level list; NOT yet in `core/` or `ui/`) | `_filter_glossary:L4921,4924` | **SEAM NOTE:** Either move canonical `NGUI_GLOSSARY_ITEMS` to a shared `ui/`/`core/` module with `misora.py` re-export, OR keep in `misora.py` and resolve via `resolve_legacy_symbol("NGUI_GLOSSARY_ITEMS", _FALLBACK_NGUI_GLOSSARY_ITEMS)` (prefer moving to `ui/ngui_glossary.py` or resolving with complete fallback so `misora_main` / isolated mixin tests still see items). |
| `SCRIPT_DIR` | `L49` (`SCRIPT_DIR = Path(__file__).resolve().parent`) | `misora.py` | `_open_fonts_folder:L4814` | `resolve_legacy_symbol("SCRIPT_DIR", Path(__file__).resolve().parent.parent.parent)` (2 levels up from `ui/mixins/side_drawer.py` equals repo root). |

*Note:* `best_contrast_fg`, `_ensure_wcag_fg`, `_wcag_muted_fg`, and `get_available_fonts` are **NOT** referenced in the 22 candidate methods (`best_contrast_fg`, `_ensure_wcag_fg`, `_wcag_muted_fg` live in `_apply_theme_and_fonts_live` / `_apply_styles` / `PanelsMixin` / `ChromeMixin`; font enumeration uses `self.font_manager` and `_get_available_font_families`).

### 3.2 Tk Variables (`tk.*Var`) Created or Referenced in Candidate Methods

#### Created (8 `tk.*Var` creations: 7 scalar `self.var_*` + 1 dict-stored `hvar`)

| Attribute / Target | Line | Type | `master=self`? | In `MisoraApp._TK_VAR_ATTRS` (`L1280–L1291`)? | Teardown Coverage (`_teardown_app_resources`) |
|---|---|---|---|---|---|
| `self.var_font_family` | `L4433` | `tk.StringVar` | YES (`master=self`) | YES (`L1286`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |
| `self.var_custom_font` | `L4473` | `tk.StringVar` | YES (`master=self`) | YES (`L1286`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |
| `self.var_dlg_font_sz` | `L4504` | `tk.IntVar` | YES (`master=self`) | YES (`L1287`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |
| `self.var_raw_font_sz` | `L4505` | `tk.IntVar` | YES (`master=self`) | YES (`L1287`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |
| `self.var_ui_font_sz` | `L4506` | `tk.IntVar` | YES (`master=self`) | YES (`L1287`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |
| `self.var_preset` | `L4542` | `tk.StringVar` | YES (`master=self`) | YES (`L1287`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |
| `hvar` (`self._theme_hex_vars[key]`) | `L4597–L4598` | `tk.StringVar` | YES (`master=self`) | N/A (dict container, not scalar attr) | Explicitly cleared via `self._theme_hex_vars.clear()` (`L1441–L1444`) |
| `self.var_glossary_filter` | `L4637` | `tk.StringVar` | YES (`master=self`) | YES (`L1288`) | Cleared via `_TK_VAR_ATTRS` loop (`L1438–L1440`) |

All 8 `tk.*Var` instantiations pass `master=self`, and all 7 standalone `self.var_*` attributes are already registered in `MisoraApp._TK_VAR_ATTRS` (and `self._theme_hex_vars` is explicitly `.clear()`ed in `_teardown_app_resources` at `L1441–L1444`).

### 3.3 `after()` / `after_idle()` / `after_cancel()` & Timer Attributes

- **`after()` / `after_idle()` / `after_cancel()` calls inside the 22 candidate methods:** **0** (`[]`).
- **Timer attributes touched:** **None**.

### 3.4 `self.<attr>` Writes/Reads and `self.<method>()` Callbacks into `MisoraApp`

#### `self.<attr>` Writes (31 distinct attributes written across 35 write sites)

- **State flags / indices (5):**
  `_side_drawer_visible` (3 writes: `L4712, L4717, L4724`), `_side_drawer_tab` (1: `L4733`), `_side_drawer_pinned` (1: `L15117`), `_filtered_glossary_items` (2: `L4921, L4923`), `_selected_glossary_idx` (2: `L4930, L4962`).
- **Tk variables (7):**
  `var_font_family` (`L4433`), `var_custom_font` (`L4473`), `var_dlg_font_sz` (`L4504`), `var_raw_font_sz` (`L4505`), `var_ui_font_sz` (`L4506`), `var_preset` (`L4542`), `var_glossary_filter` (`L4637`).
- **Widgets / frames / buttons / comboboxes / entries / text (19):**
  `side_drawer` (`L4343`), `btn_tab_customize` (`L4348`), `btn_tab_glossary` (`L4356`), `btn_tab_mtl` (`L4364`), `btn_close_drawer` (`L4373`), `btn_drawer_pin` (`L4383`), `tab_customize_frame` (`L4393`), `tab_glossary_frame` (`L4396`), `tab_mtl_frame` (`L4399`), `cb_font` (`L4434`), `cb_custom_font` (`L4474`), `btn_refresh_fonts` (`L4487`), `btn_open_fonts_folder` (`L4495`), `cb_preset` (`L4543`), `btn_apply_preset` (`L4553`), `btn_reset_custom` (`L4619`), `ent_glossary_filter` (`L4638`), `txt_glossary` (`L4661`), `btn_insert_glossary` (`L4692`).

#### `self.<attr>` Reads (45 distinct non-method attributes read; plus mutated containers)

- **Container mutations (populated/read via subscript/methods):**
  - `self._theme_swatch_buttons` (6 reads: `L4595, L4840, L4841, L4860, L4861, L4889`; stores `tk.Button` widgets; **not** in `_teardown_app_resources()`, destroyed with `super().destroy()`).
  - `self._theme_hex_vars` (4 reads: `L4598, L4838, L4839, L4850`; cleared in `_teardown_app_resources()` at `L1441–L1444`).
  - `self._glossary_line_map` (3 reads: `L4934, L4952, L4960`).
  - `self.prefs` (24 reads/mutated keys: `dialogue_font_family`, `dialogue_font_size`, `raw_font_size`, `ui_font_size`).
  - `self.theme` (21 reads/mutated keys: `.get`, `[key] = ...`, `.update(...)`, `.clear()`).
- **External `MisoraApp` state/widgets read:**
  - `self.h_paned` (7 reads: `L4343, L4704, L4708, L4711, L4716, L4721, L4723` — owned by `PanelsMixin._build_main_panels`).
  - `self.font_manager` (4 reads: `L4471, L4803, L4806, L4807` — initialized in `MisoraApp.__init__` `L753`).
  - `self.lbl_status` (3 reads: `L4876, L4891, L4915` — owned by `ChromeMixin._build_status_bar`).
  - `self.logger` (3 reads: `L4877, L4892, L4916` — initialized in `MisoraApp.__init__` `L725`).
- **Drawer-owned attributes read internally:**
  `side_drawer`, `tab_customize_frame`, `tab_glossary_frame`, `tab_mtl_frame`, `btn_tab_customize`, `btn_tab_glossary`, `btn_tab_mtl`, `btn_close_drawer`, `btn_drawer_pin`, `cb_font`, `cb_custom_font`, `btn_refresh_fonts`, `btn_open_fonts_folder`, `cb_preset`, `btn_apply_preset`, `btn_reset_custom`, `ent_glossary_filter`, `txt_glossary`, `btn_insert_glossary`, `_side_drawer_visible`, `_side_drawer_tab`, `_side_drawer_pinned`, `_filtered_glossary_items`, `_selected_glossary_idx`, `var_font_family`, `var_custom_font`, `var_dlg_font_sz`, `var_raw_font_sz`, `var_ui_font_sz`, `var_preset`, `var_glossary_filter`, plus method references passed as callbacks (`self._toggle_side_drawer_pin`, `self._refresh_custom_fonts`, `self._open_fonts_folder`, `self._reset_customization_defaults`, `self._on_glossary_double_click`).

#### `self.<method>()` Callbacks Back into `MisoraApp` (10 external methods vs 14 internal)

- **External `MisoraApp` methods called by `SideDrawerMixin` (10):**
  1. `self._tag_role(widget, role)` — 30 calls across `_build_side_drawer`, `_build_customize_tab`, `_build_glossary_tab`
  2. `self._apply_theme_and_fonts_live(save=...)` — 9 calls across all customize handlers (`L4787, 4797, 4810, 4830, 4847, 4867, 4875, 4890, 4914`)
  3. `self._shift_hex(hex_val, delta)` — 4 calls (`L4843, 4844, 4863, 4864`)
  4. `self._detect_active_preset_name()` — 3 calls (`L4542, 4846, 4866`)
  5. `self.set_status(...)` (`ChromeMixin`) — 3 calls (`L4807, 4820, 4822`)
  6. `self.show_toast(...)` (`ChromeMixin`) — 2 calls (`L4809, L15121`)
  7. `self._build_mtl_tab(self.tab_mtl_frame)` — 1 call (`L4400`)
  8. `self._refresh_mtl_drawer_box()` — 1 call (`L4755`)
  9. `self.on_insert_ruby()` — 1 call (`L4979`)
  10. `self.apply_ngui_wrapper(open_tag, close_tag)` — 1 call (`L4984`)
- **Internal `SideDrawerMixin` methods called internally (14):**
  `_build_customize_tab`, `_build_glossary_tab`, `_open_side_drawer`, `_close_side_drawer`, `_switch_side_drawer_tab`, `_on_font_pref_changed`, `_on_custom_font_selected`, `_pick_theme_color`, `_commit_theme_hex`, `_apply_theme_preset`, `_filter_glossary`, `_render_glossary_list`, `_on_glossary_click`, `_insert_selected_glossary_tag`.

*(Inbound calls from `misora.py` & `ChromeMixin` into `SideDrawerMixin`: `MisoraApp.__init__:L972` calls `_build_side_drawer()`; `MisoraApp._apply_theme_and_fonts_live:L2239` calls `_render_glossary_list()`; `MisoraApp._bind_shortcuts:L5710–5711` calls `_toggle_side_drawer("customize"|"glossary")`; `MisoraApp.on_open_translator_assistant:L15136` calls `_toggle_side_drawer("mtl")`; `MisoraApp.on_import_from_xuat:L17358` calls `_close_side_drawer()`; `ChromeMixin._build_menu:L321,322,371,372,379,385` calls `_toggle_side_drawer`, `_adjust_dialogue_font_size`, `_apply_theme_preset`, `_reset_customization_defaults`.)*

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

Scanned all **90** files in `tests/*.py`.

### 4.1 AST / `inspect.getsource` / Source-Scan Impact Analysis

| Test File & Lines | What It Inspects | Will Moving the 22 Methods Break It? |
|---|---|---|
| `tests/test_mod_06_ui_mixins_chrome_extract.py:L68–70` | Checks `ChromeMixin in MisoraApp.__bases__`, `MisoraApp.__bases__[-1] is tk.Tk`, and `mro.index(ChromeMixin) < mro.index(tk.Tk)` | **NO**, provided `MisoraApp` keeps `tk.Tk` last: `class MisoraApp(ChromeMixin, PanelsMixin, SideDrawerMixin, tk.Tk):` |
| `tests/test_mod_07_ui_mixins_panels_extract.py:L71–76` | Checks `PanelsMixin in MisoraApp.__bases__`, `MisoraApp.__bases__[-1] is tk.Tk`, and `mro.index(PanelsMixin) < mro.index(tk.Tk)` | **NO**, provided `tk.Tk` remains last in `MisoraApp.__bases__` |
| `tests/test_misora_ui_integration.py:L24–28` | Loads `misora.py` via `importlib.util.spec_from_file_location("misora_main", misora_script)` (registered in `sys.modules["misora_main"]`, **NOT** `"misora"`). Later calls `_commit_theme_hex` (`L220`) and `_apply_theme_preset` (`L377`). | **NO** for those two methods *if* `HEX_COLOR_RE` and `THEME_PRESETS` fallbacks are imported from `ui.theme_utils`. **CRITICAL SEAM RULE:** Any symbol without a shared-module fallback (notably `DEFAULT_PREFS` and `NGUI_GLOSSARY_ITEMS`) **must** have complete local/shared fallbacks in `SideDrawerMixin` because `ui/legacy_seam._get_legacy_host_module()` only inspects `sys.modules["misora"]` and `__main__`, returning `None` when `misora.py` is loaded as `"misora_main"` (or `"misora_s1"`..`"misora_s3"`). |
| `tests/test_s1_open_file_safety.py:L17`, `test_s2_dirty_contract.py:L28`, `test_s3_document_close.py:L28` | Load `misora.py` as `"misora_s1"`, `"misora_s2"`, `"misora_s3"` | Same non-`"misora"` module-name note as above; none call side-drawer methods directly. |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:L467–471` | Reads `misora.py` + `ui/mixins/panels.py` source for `get_icon(...)` strings | **NO** (side-drawer methods contain zero `get_icon(...)` calls). |
| `tests/test_stab_w2_03_t08b1_narrow_reachability.py:L309–327` | AST-parses `misora.py` asserting all 4 `winfo_ismapped` calls live in `_redraw_pixel_rulers` | **NO** (candidate methods contain zero `winfo_ismapped` calls). |
| `tests/test_v15_s03_all_script_preview_paste.py:L384–387` | Scans `misora.py` and `assets/preview_frames.py` for `AtlasAdv` | **NO** |
| `tests/test_v15_s08_release_gate_stress.py:L390–400` | AST-checks `_get_app_version`, `_load_app_version`, `on_about` in `misora.py` | **NO** |
| `tests/test_p3_s11_mtl_threading.py:L100–139` | Uses `inspect.getsource` / AST for `on_translate_current_box`, `MTLSettingsDialog`, `TranslatorAssistantDialog` | **NO** |
| `tests/test_s8b4_ui_polishing.py:L70–80` | `inspect.getsource(misora.NguiColorPickerPopup)` | **NO** |
| `tests/test_stab_w2_02_t08a_geometry_win64.py:L173` | `inspect.getsource(MisoraApp._get_monitor_work_area)` | **NO** |

### 4.2 `mock.patch` / `patch.object` Targeting `misora.<symbol>`

Across all 90 test files, scanning for `patch` / `patch.object` referencing any of the 22 candidate method names or 13 free globals used in those methods:
- **`tests/test_mod_07_ui_mixins_panels_extract.py:L173`**: `with mock.patch.object(misora, "HEX_COLOR_RE", re.compile(r"^#legacy$")):` (tests `PanelsMixin._set_ribbon_colors`, not `SideDrawerMixin`, though `SideDrawerMixin._commit_theme_hex` should still resolve `HEX_COLOR_RE` via `resolve_legacy_symbol("HEX_COLOR_RE", HEX_COLOR_RE)` for seam parity).
- **`tests/test_mod_01_ui_foundation_extract.py:L59`**, **`test_stab_w2_02_t08a_geometry_win64.py:L217,229,239`**, **`test_t08a_tooltip_clamping.py:L155,184,192,197,202,210`**: `mock.patch.object(misora.sys, "platform", ...)` (mutations on the shared `sys` module object, visible automatically to `import sys` in `ui/mixins/side_drawer.py`).
- **`tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py:L326`**, **`test_v15_s11b_scanner_save_preview.py:L390`**: patch `misora.tk.Toplevel.destroy` / `misora.tk.Menu` (mutations on the shared `tkinter` module object).
- **0** tests patch `misora.colorchooser`, `misora.NGUI_GLOSSARY_ITEMS`, `misora.THEME_PRESETS`, `misora.DEFAULT_PREFS`, `misora.create_tooltip`, `misora.BUILTIN_FONT_PRESETS`, `misora.PRESET_GLOBAL`, `misora.SCRIPT_DIR`, or any of the 22 candidate methods directly.

### 4.3 Direct Mentions of Candidate Methods Across `tests/*.py` (24 Call Sites Across 9 Files)

| Test File | Lines & Symbols Called |
|---|---|
| `tests/test_misora_ui_integration.py` | `L220` (`_commit_theme_hex`), `L377` (`_apply_theme_preset`) |
| `tests/test_p3_s20_mtl_drawer_dialogue.py` | `L184` (`_open_side_drawer`) |
| `tests/test_p3_s21_mtl_drawer_all_script.py` | `L109, L177, L228` (`_open_side_drawer`) |
| `tests/test_p3_s22_import_xuat.py` | `L212, L363` (`_open_side_drawer`) |
| `tests/test_s8b4_ui_polishing.py` | `L243` (`_open_side_drawer`), `L250` (`_close_side_drawer`) |
| `tests/test_v15_s01_stability_remediation.py` | `L207` (`_open_side_drawer`) |
| `tests/test_v15_s02_fonts_ruler_metrics.py` | `L148, L155, L187, L189, L204` (`_on_font_pref_changed`) |
| `tests/test_v15_s04_layout_drawer_controls.py` | `L199, L303, L338, L446` (`_open_side_drawer`), `L252, L255` (`_toggle_side_drawer`), `L372` (`_apply_theme_preset`) |
| `tests/test_v15_s09_core_fixes_54d.py` | `L591` (`_switch_side_drawer_tab`) |

Also note widget/variable assertions in `tests/` touching SideDrawer attributes:
- `tests/test_v15_s02_fonts_ruler_metrics.py:L106,114` (`self.app.tab_customize_frame`), `L146–203` (`var_dlg_font_sz`, `var_font_family`)
- `tests/test_v15_s11e_polish_splash_menu_tooltips.py:L174` (`txt_glossary`), `L642–644` (`cb_custom_font`, `btn_refresh_fonts`, `btn_open_fonts_folder`, `cb_preset`, `btn_apply_preset`, `btn_reset_custom`, `ent_glossary_filter`, `btn_insert_glossary` tooltips)
- `tests/test_s8b4_ui_polishing.py:L240–254` (`_side_drawer_visible`, `side_drawer`)
- `tests/test_v15_s04_layout_drawer_controls.py:L254,257,450` (`_side_drawer_visible`, `tab_mtl_frame`)

### 4.4 Recommended Targeted `tests.*` Gate Sub-Batches for `MOD-08` (Windows / `py -3.12 -B`)

*(Excludes fixture-dependent `test_s8b2_memory_guards`, `test_phase2_required`, `test_misora_ui_integration`, `test_misora_core`, `test_phase1_manual_verification`, `test_s1_open_file_safety`, `test_s2_dirty_contract`, `test_s9b_replace_all_bundle_safety`; note `test_misora_ui_integration` tests `test_10_theme_swatches_and_commit_hex` & `test_18_custom_theme_apply` can also be run individually via `-k` if desired without the bundle fixture.)*

1. **Sub-batch 1 — MOD Headless Extraction & Seam Guards (`8` suites):**
   - `tests.test_mod_08_ui_mixins_side_drawer_extract` *(new MOD-08 test suite)*
   - `tests.test_mod_07_ui_mixins_panels_extract`
   - `tests.test_mod_06_ui_mixins_chrome_extract`
   - `tests.test_mod_05_ui_dialogs_xuat_extract`
   - `tests.test_mod_04_ui_dialogs_mtl_extract`
   - `tests.test_mod_03_ui_dialogs_common_extract`
   - `tests.test_mod_02_ui_widgets_extract`
   - `tests.test_mod_01_ui_foundation_extract`
2. **Sub-batch 2 — Side Drawer, Customize, Fonts, Themes & Tooltips (`5` suites):**
   - `tests.test_v15_s04_layout_drawer_controls`
   - `tests.test_v15_s02_fonts_ruler_metrics`
   - `tests.test_s8b4_ui_polishing`
   - `tests.test_v15_s11e_polish_splash_menu_tooltips`
   - `tests.test_v15_s01_stability_remediation`
3. **Sub-batch 3 — MTL Drawer, Import/XUAT Auto-Close & Ruby/Formatting (`5` suites):**
   - `tests.test_p3_s20_mtl_drawer_dialogue`
   - `tests.test_p3_s21_mtl_drawer_all_script`
   - `tests.test_p3_s22_import_xuat`
   - `tests.test_v15_s09_core_fixes_54d`
   - `tests.test_p3_s13_ribbon_shortcuts`
4. **Sub-batch 4 — Lifecycle, Teardown, Config & Reachability (`4` suites):**
   - `tests.test_stab_w0_02_teardown_lifecycle`
   - `tests.test_stab_w0_03_timer_dialog_hygiene`
   - `tests.test_p3_s12_lifecycle_security`
   - `tests.test_stab_w2_03_t08b1_narrow_reachability`
5. **Optional Targeted Un-skipped Integration Check (non-fixture methods only):**
   - `py -3.12 -B -m unittest tests.test_misora_ui_integration.TestMisoraUIIntegration.test_10_theme_swatches_and_commit_hex tests.test_misora_ui_integration.TestMisoraUIIntegration.test_18_custom_theme_apply`

---

## 5. Final Hygiene Check (Verified)

| Check | Observed Value | Status |
|---|---|---|
| `pre_pyc_count` | `145` | — |
| `post_pyc_count` | `145` | PASS (`post_pyc_count == pre_pyc_count`) |
| `git status --short --untracked-files=all` (`D:\Misora-Editor`) | *(empty)* | PASS |
| Repository edits in `D:\Misora-Editor` | `0` files created, edited, deleted, committed, or pushed | PASS |
