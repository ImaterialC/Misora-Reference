# Part context — misora.py

- Source SHA-256: `fca14ccdca8d6ac7317941988029d8dc91f7f93042903954f557ec8880ede9cf`
- Part: `1` — lines `1:1` to `397:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `file_start` → `top_level`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `4486` (heuristic only)

## Enclosing scope
- Top-level / no known enclosing scope

## Declarations overlapping this part
- **_put_queue_cancellable** (function, L161–L180)
  - Signature: `def _put_queue_cancellable( q: queue.Queue, item: Any, cancel_event: Optional[threading.Event] = None, legacy_flag_getter: Optional[Callable[[], bool]] = None, ) -> bool:`
  - Calls: `cancel_event.is_set`, `legacy_flag_getter`, `q.put`
  - Called by: `MisoraApp._run_background_search`, `MisoraApp._run_background_search.on_prog`
- **_get_app_version** (function, L183–L201)
  - Signature: `def _get_app_version() -> str:`
  - Calls: `hasattr`, `init_file.is_file`, `init_file.read_text`, `init_file.read_text.splitlines`, `len`, `line.split`, `line.strip`, `line.strip.startswith`, `strip`, `strip.strip`
- **_get_work_area** (function, L206–L264)
  - Signature: `def _get_work_area(x: int, y: int, fallback_widget: Optional[tk.Widget] = None) -> Tuple[int, int, int, int]:`
  - Calls: `_MONITORINFO`, `_wt.POINT`, `ctypes.POINTER`, `ctypes.WinDLL`, `ctypes.byref`, `ctypes.sizeof`, `fallback_widget.winfo_screenheight`, `fallback_widget.winfo_screenwidth`, `get_monitor_info`, `getattr`, `int`, `monitor_from_point`
  - Called by: `MisoraApp._get_monitor_work_area`, `ToolTip.show_tip`
- **_get_work_area._RECT** (class, L218–L224)
  - Signature: `class _RECT`
- **_get_work_area._MONITORINFO** (class, L226–L232)
  - Signature: `class _MONITORINFO`
- **ToolTip** (class, L267–L388)
  - Signature: `class ToolTip`
- **ToolTip.__init__** (function, L270–L282)
  - Signature: `def __init__(self, widget: tk.Widget, text: str, delay_ms: int = 350):`
  - Calls: `hasattr`, `self.widget.bind`, `setattr`
- **ToolTip.set_text** (function, L284–L292)
  - Signature: `def set_text(self, text: str) -> None:`
  - Calls: `self._label.configure`, `self._label.winfo_exists`
  - Called by: `ImportFromXUATDialog._update_group_header_state`
- **ToolTip.on_enter** (function, L294–L301)
  - Signature: `def on_enter(self, _event=None) -> None:`
  - Calls: `ToolTip.cancel_timer`, `ToolTip.widget_exists`
- **ToolTip.on_leave** (function, L303–L305)
  - Signature: `def on_leave(self, _event=None) -> None:`
  - Calls: `ToolTip.cancel_timer`, `ToolTip.hide_tip`
- **ToolTip.on_destroy** (function, L307–L309)
  - Signature: `def on_destroy(self, _event=None) -> None:`
  - Calls: `ToolTip.cancel_timer`, `ToolTip.hide_tip`
- **ToolTip.cancel_timer** (function, L311–L317)
  - Signature: `def cancel_timer(self) -> None:`
  - Calls: `ToolTip.widget_exists`
  - Called by: `ToolTip.on_destroy`, `ToolTip.on_enter`, `ToolTip.on_leave`
- **ToolTip.widget_exists** (function, L319–L323)
  - Signature: `def widget_exists(self) -> bool:`
  - Calls: `bool`, `self.widget.winfo_exists`
  - Called by: `ToolTip.cancel_timer`, `ToolTip.on_enter`, `ToolTip.show_tip`
- **ToolTip.show_tip** (function, L325–L378)
  - Signature: `def show_tip(self) -> None:`
  - Calls: `MisoraApp.deiconify`, `MisoraApp.withdraw`, `ToolTip.hide_tip`, `ToolTip.widget_exists`, `_ReplaceRowProxy.pack`, `_get_work_area`
- **ToolTip.hide_tip** (function, L380–L388)
  - Signature: `def hide_tip(self, _event=None) -> None:`
  - Calls: `self.tip_window.destroy`, `self.tip_window.winfo_exists`
  - Called by: `ToolTip.on_destroy`, `ToolTip.on_leave`, `ToolTip.show_tip`
- **create_tooltip** (function, L391–L393)
  - Signature: `def create_tooltip(widget: tk.Widget, text: str, delay_ms: int = 350) -> ToolTip:`
  - Calls: `ToolTip`
  - Called by: `ImportFromXUATDialog._build_ui`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._make_tristate_group_header`, `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._rebuild_mtl_drawer_cards` (+1 more)

## Nearby declarations
- Previous: none
- Next: `wcag_relative_luminance` (L642–L654)

Imports and constructor attributes are listed once in the source-level AI guide. Do not load every context note or the machine-oriented manifest for routine navigation.

### After — source lines 398–421
```text
THEME_PRESETS: Dict[str, Dict[str, str]] = {
    "Misora Purple & White": {
        "bg_dark": "#f3eefb",
        "bg_panel": "#ffffff",
        "bg_editor": "#faf8fe",
        "border": "#d4c4ec",
        "fg_text": "#221833",
        "fg_muted": "#6b5a88",
        "misora_pink": "#7b42bc",
        "misora_pink_hover": "#9056d2",
        "misora_pink_active": "#612ea0",
        "accent_blue": "#536dfe",
        "accent_green": "#2e7d32",
        "accent_yellow": "#8e24aa",
        "highlight_bg": "#e8dbfa",
    },
    "Misora Classic (Dark)": {
        "bg_dark": "#14141a",
        "bg_panel": "#1e1e26",
        "bg_editor": "#181820",
        "border": "#30303e",
        "fg_text": "#f0f0f5",
        "fg_muted": "#9898a8",
        "misora_pink": "#ff7da7",
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
