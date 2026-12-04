# Part context — misora.py

- Source SHA-256: `fca14ccdca8d6ac7317941988029d8dc91f7f93042903954f557ec8880ede9cf`
- Part: `1` — lines `1:1` to `1452:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `file_start` → `top_level`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `17068` (heuristic only)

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
- **wcag_relative_luminance** (function, L642–L654)
  - Signature: `def wcag_relative_luminance(hex_color: str) -> float:`
  - Calls: `wcag_relative_luminance._lin`
  - Called by: `MisoraApp._is_dark_color`, `wcag_contrast_ratio`
- **wcag_relative_luminance._lin** (function, L647–L649)
  - Signature: `def _lin(c8: int) -> float:`
  - Called by: `wcag_relative_luminance`
- **wcag_contrast_ratio** (function, L657–L662)
  - Signature: `def wcag_contrast_ratio(hex_a: str, hex_b: str) -> float:`
  - Calls: `wcag_relative_luminance`
  - Called by: `_ensure_wcag_fg`, `_wcag_muted_fg`, `best_contrast_fg`
- **best_contrast_fg** (function, L665–L675)
  - Signature: `def best_contrast_fg( bg_hex: str, dark_fg: str = "#14141a", light_fg: str = "#ffffff", ) -> str:`
  - Calls: `wcag_contrast_ratio`
  - Called by: `AIPromptSettingsDialog.__init__`, `AutoWordWrapDialog._build_ui`, `BatchTranslateDialog.__init__`, `ImportFromXUATDialog._build_ui`, `ImportFromXUATDialog._create_paired_box_row`, `MTLSettingsDialog.__init__`, `MisoraApp._apply_as_card_visual_state`, `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._apply_theme_and_fonts_live.walk`, `MisoraApp._bind_as_box0_card` (+35 more)
- **_ensure_wcag_fg** (function, L678–L689)
  - Signature: `def _ensure_wcag_fg( preferred_hex: str, bg_hex: str, dark_fg: str = "#14141a", light_fg: str = "#ffffff", min_ratio: float = 4.5, ) -> str:`
  - Calls: `best_contrast_fg`, `wcag_contrast_ratio`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live.walk`
- **_wcag_muted_fg** (function, L692–L710)
  - Signature: `def _wcag_muted_fg( muted_hex: str, bg_hex: str, fallback_fg: str, min_ratio: float = 4.6, ) -> str:`
  - Calls: `wcag_contrast_ratio`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._apply_styles._configure_toggle_style`, `MisoraApp._apply_theme_and_fonts_live.walk`, `MisoraApp.on_about`, `SupportMeDialog.__init__`
- **init_process_dpi_awareness** (function, L713–L735)
  - Signature: `def init_process_dpi_awareness() -> None:`
  - Calls: `ctypes.c_void_p`, `ctypes.windll.shcore.SetProcessDpiAwareness`, `ctypes.windll.user32.SetProcessDPIAware`, `ctypes.windll.user32.SetProcessDpiAwarenessContext`
  - Called by: `main`
- **_parse_tk_geometry** (function, L738–L754)
  - Signature: `def _parse_tk_geometry(geom_str: str) -> Optional[Tuple[int, int, int, int]]:`
  - Calls: `geom_str.strip`, `int`, `isinstance`, `m.group`, `re.match`
  - Called by: `MisoraApp._clamp_window_to_work_area`, `_resolve_persistable_window_geometry`, `sanitize_window_geometry`
- **_resolve_persistable_window_geometry** (function, L757–L788)
  - Signature: `def _resolve_persistable_window_geometry(app_obj: Any) -> str:`
  - Calls: `_parse_tk_geometry`
  - Called by: `MisoraApp._save_user_prefs`
- **sanitize_window_geometry** (function, L791–L843)
  - Signature: `def sanitize_window_geometry( geom_str: str, screen_w: int, screen_h: int, work_area: Optional[Tuple[int, int, int, int]] = None, work_area_fn: Optional[Callable[[int, int], Tuple[int, int, int, int]]] = None, ) -> str:`
  - Calls: `_parse_tk_geometry`
  - Called by: `MisoraApp.__init__`, `MisoraApp._clamp_window_to_work_area`
- **NguiColorPickerPopup** (class, L846–L1450)
  - Signature: `class NguiColorPickerPopup`
- **NguiColorPickerPopup.__init__** (function, L854–L911)
  - Signature: `def __init__( self, parent: "MisoraApp", primary_hex: str = "#7b42bc", secondary_hex: str = "#ff7da7", ):`
  - Calls: `NguiColorPickerPopup._build_ui`, `NguiColorPickerPopup._render_hue_bar`, `NguiColorPickerPopup._render_sv_map`, `NguiColorPickerPopup._sync_ui_from_hsv`
- **NguiColorPickerPopup._build_ui** (function, L913–L1125)
  - Signature: `def _build_ui(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`, `best_contrast_fg`
  - Called by: `NguiColorPickerPopup.__init__`
- **NguiColorPickerPopup._select_stop** (function, L1127–L1135)
  - Signature: `def _select_stop(self, stop_idx: int) -> None:`
  - Calls: `NguiColorPickerPopup._render_sv_map`, `NguiColorPickerPopup._sync_ui_from_hsv`
- **NguiColorPickerPopup._render_hue_bar** (function, L1137–L1168)
  - Signature: `def _render_hue_bar(self) -> None:`
  - Calls: `Image.frombytes`, `ImageTk.PhotoImage`, `bytearray`, `bytes`, `colorsys.hsv_to_rgb`, `img.put`, `int`, `join`, `max`, `range`, `rows.append`, `self.canvas_hue.create_image` (+2 more)
  - Called by: `NguiColorPickerPopup.__init__`
- **NguiColorPickerPopup._render_sv_map** (function, L1170–L1206)
  - Signature: `def _render_sv_map(self) -> None:`
  - Calls: `Image.frombytes`, `ImageTk.PhotoImage`, `bytearray`, `bytes`, `colorsys.hsv_to_rgb`, `img.put`, `int`, `join`, `max`, `range`, `row_colors.append`, `rows.append` (+3 more)
  - Called by: `NguiColorPickerPopup.__init__`, `NguiColorPickerPopup._on_hue_drag`, `NguiColorPickerPopup._select_stop`, `NguiColorPickerPopup._set_color_hex`
- **NguiColorPickerPopup._render_gradient_preview** (function, L1208–L1244)
  - Signature: `def _render_gradient_preview(self) -> None:`
  - Calls: `Image.frombytes`, `ImageTk.PhotoImage`, `bytearray`, `bytes`, `img.put`, `int`, `join`, `max`, `range`, `rows.append`, `self.canvas_grad_preview.create_image`, `self.canvas_grad_preview.delete` (+1 more)
  - Called by: `NguiColorPickerPopup._sync_ui_from_hsv`
- **NguiColorPickerPopup._sync_ui_from_hsv** (function, L1246–L1282)
  - Signature: `def _sync_ui_from_hsv(self) -> None:`
  - Calls: `NguiColorPickerPopup._render_gradient_preview`, `best_contrast_fg`
  - Called by: `NguiColorPickerPopup.__init__`, `NguiColorPickerPopup._on_hue_drag`, `NguiColorPickerPopup._on_sv_drag`, `NguiColorPickerPopup._select_stop`, `NguiColorPickerPopup._set_color_hex`
- **NguiColorPickerPopup._on_sv_drag** (function, L1284–L1289)
  - Signature: `def _on_sv_drag(self, event: tk.Event) -> None:`
  - Calls: `NguiColorPickerPopup._sync_ui_from_hsv`
- **NguiColorPickerPopup._on_hue_drag** (function, L1291–L1295)
  - Signature: `def _on_hue_drag(self, event: tk.Event) -> None:`
  - Calls: `NguiColorPickerPopup._render_sv_map`, `NguiColorPickerPopup._sync_ui_from_hsv`
- **NguiColorPickerPopup._set_color_hex** (function, L1297–L1309)
  - Signature: `def _set_color_hex(self, hex_str: str) -> None:`
  - Calls: `NguiColorPickerPopup._render_sv_map`, `NguiColorPickerPopup._sync_ui_from_hsv`
  - Called by: `NguiColorPickerPopup._on_hex_entry_commit`, `NguiColorPickerPopup._poll_eyedropper`
- **NguiColorPickerPopup._on_hex_entry_commit** (function, L1311–L1318)
  - Signature: `def _on_hex_entry_commit(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `NguiColorPickerPopup._set_color_hex`
- **NguiColorPickerPopup._toggle_eyedropper** (function, L1320–L1337)
  - Signature: `def _toggle_eyedropper(self) -> None:`
  - Calls: `NguiColorPickerPopup._poll_eyedropper`, `NguiColorPickerPopup._stop_eyedropper`, `best_contrast_fg`
- **NguiColorPickerPopup._poll_eyedropper** (function, L1339–L1399)
  - Signature: `def _poll_eyedropper(self) -> None:`
  - Calls: `NguiColorPickerPopup._set_color_hex`, `NguiColorPickerPopup._stop_eyedropper`
  - Called by: `NguiColorPickerPopup._toggle_eyedropper`
- **NguiColorPickerPopup._stop_eyedropper** (function, L1401–L1416)
  - Signature: `def _stop_eyedropper(self) -> None:`
  - Calls: `best_contrast_fg`
  - Called by: `NguiColorPickerPopup._commit_gradient_color`, `NguiColorPickerPopup._commit_single_color`, `NguiColorPickerPopup._on_close`, `NguiColorPickerPopup._on_escape`, `NguiColorPickerPopup._poll_eyedropper`, `NguiColorPickerPopup._toggle_eyedropper`
- **NguiColorPickerPopup._commit_single_color** (function, L1418–L1422)
  - Signature: `def _commit_single_color(self) -> None:`
  - Calls: `NguiColorPickerPopup._on_close`, `NguiColorPickerPopup._stop_eyedropper`
- **NguiColorPickerPopup._commit_gradient_color** (function, L1424–L1429)
  - Signature: `def _commit_gradient_color(self) -> None:`
  - Calls: `NguiColorPickerPopup._on_close`, `NguiColorPickerPopup._stop_eyedropper`
- **NguiColorPickerPopup._on_escape** (function, L1431–L1435)
  - Signature: `def _on_escape(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `NguiColorPickerPopup._on_close`, `NguiColorPickerPopup._stop_eyedropper`
- **NguiColorPickerPopup._on_close** (function, L1437–L1450)
  - Signature: `def _on_close(self) -> None:`
  - Calls: `NguiColorPickerPopup._stop_eyedropper`, `safe_grab_release`
  - Called by: `NguiColorPickerPopup._commit_gradient_color`, `NguiColorPickerPopup._commit_single_color`, `NguiColorPickerPopup._on_escape`

## Nearby declarations
- Previous: none
- Next: `safe_grab_release` (L1453–L1460)

Imports and constructor attributes are listed once in the source-level AI guide. Do not load every context note or the machine-oriented manifest for routine navigation.

### After — source lines 1453–1476
```text
def safe_grab_release(dialog: Optional[tk.Toplevel]) -> None:
    """Safely release modal grab on a Toplevel dialog before destruction (Rule 3, S8a)."""
    if dialog is not None:
        try:
            if dialog.winfo_exists():
                dialog.grab_release()
        except Exception:
            pass


class ProjectDiffDialog(tk.Toplevel):
    """Modal U-B18 Project Difference Mapping dialog before opening a .misora workspace."""

    def __init__(
        self,
        parent: "MisoraApp",
        diff_entries: List[WorkspaceDiffEntry],
        target_name: str = "",
    ) -> None:
        super().__init__(parent)
        self.parent = parent
        self.result: str = "cancel"
        self.title("Open Project — Review Open Files")
        self.geometry("620x380")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
