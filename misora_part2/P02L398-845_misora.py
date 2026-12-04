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
        "misora_pink_hover": "#ff99ba",
        "misora_pink_active": "#e05a87",
        "accent_blue": "#68b5f3",
        "accent_green": "#6ad18a",
        "accent_yellow": "#f5c26b",
        "highlight_bg": "#382433",
    },
    "Midnight Violet": {
        "bg_dark": "#161224",
        "bg_panel": "#201a33",
        "bg_editor": "#130f20",
        "border": "#3a2f5c",
        "fg_text": "#f1ecfa",
        "fg_muted": "#9c8ec0",
        "misora_pink": "#a66cff",
        "misora_pink_hover": "#b98aff",
        "misora_pink_active": "#894be8",
        "accent_blue": "#79c0ff",
        "accent_green": "#7ee787",
        "accent_yellow": "#e3b341",
        "highlight_bg": "#362459",
    },
    "Clean Daylight": {
        "bg_dark": "#eceef2",
        "bg_panel": "#ffffff",
        "bg_editor": "#f8f9fb",
        "border": "#cfd5e0",
        "fg_text": "#1f2430",
        "fg_muted": "#606a7e",
        "misora_pink": "#6f42c1",
        "misora_pink_hover": "#8458d4",
        "misora_pink_active": "#5932a3",
        "accent_blue": "#0969da",
        "accent_green": "#1a7f37",
        "accent_yellow": "#9a6700",
        "highlight_bg": "#e6dcf8",
    },
}

DIALOGUE_MAX_DIGITS: int = 54
DIALOGUE_MAX_LINES: int = 3

DEFAULT_PREFS: Dict[str, Any] = {
    "dialogue_font_family": PRESET_GLOBAL,
    "dialogue_font_size": 11,
    "raw_font_size": 9,
    "ui_font_size": 9,
    "theme": dict(THEME_PRESETS["Misora Purple & White"]),
    "debug": {
        "log_to_file": False,
        "level": "Info",
        "categories": {cat: True for cat in LOG_CATEGORIES},
    },
}

PRICONNE_SWATCHES: List[Tuple[str, str]] = [
    ("Misora Purple", "#7b42bc"),
    ("Misora Pink", "#ff7da7"),
    ("Astrum Blue", "#4a90e2"),
    ("Pecorine Gold", "#e5a93b"),
    ("Kokkoro Mint", "#2e9e5b"),
    ("Kyaru Violet", "#8e44ad"),
    ("Crimson Alert", "#d94862"),
    ("Pure White", "#ffffff"),
    ("Deep Plum", "#221833"),
    ("Soft Silver", "#9aa3b2"),
]

NGUI_GLOSSARY_ITEMS: List[Dict[str, str]] = [
    {
        "tag": "[rub:ruby]base[/rub]",
        "title": "Ruby / Furigana Text (Priconne NGUI)",
        "syntax": "[rub:Command]Wish[/rub]",
        "insert_open": "[rub:]",
        "insert_close": "[/rub]",
        "action": "ruby",
        "desc": "Cygames' custom Priconne NGUI tag. Renders 'ruby' in small text centered directly above 'base' (e.g., [rub:めいれい]願い[/rub]). Double-click or press Ctrl+R to wrap selected text.",
    },
    {
        "tag": "[RRGGBB]",
        "title": "Hex RGB Text Color",
        "syntax": "[7B42BC]Colored text[-]",
        "insert_open": "[7B42BC]",
        "insert_close": "[-]",
        "desc": "Changes text color starting at the tag using a 6-digit hexadecimal RGB code. Always close with [-] to restore default label color.",
    },
    {
        "tag": "[RRGGBBAA]",
        "title": "Hex RGBA Color + Alpha",
        "syntax": "[FFFFFF80]Semi-transparent[-]",
        "insert_open": "[FFFFFF80]",
        "insert_close": "[-]",
        "desc": "Sets both RGB color and alpha opacity (00 = invisible, FF = opaque) in NGUI UILabel.",
    },
    {
        "tag": "[RRGGBB-RRGGBB]",
        "title": "Vertical Gradient Color (Top-Bottom)",
        "syntax": "[7B42BC-FF7DA7]Gradient text[-]",
        "insert_open": "[7B42BC-FF7DA7]",
        "insert_close": "[-]",
        "desc": "Applies a top-to-bottom vertical gradient using a hyphen (-) between top and bottom hex colors. Note: NGUI requires '-' (comma syntax displays as literal text). Close with [-].",
    },
    {
        "tag": "[RRGGBBAA-RRGGBBAA]",
        "title": "Vertical Gradient Color + Alpha",
        "syntax": "[FF7DA7FF-68B5F380]Alpha gradient[-]",
        "insert_open": "[FF7DA7FF-68B5F380]",
        "insert_close": "[-]",
        "desc": "Applies a top-to-bottom vertical gradient with per-stop alpha opacity (00 = invisible, FF = opaque). Close with [-].",
    },
    {
        "tag": "[-]",
        "title": "Reset / Close Color Tag",
        "syntax": "[68B5F3]Blue[-] Normal",
        "insert_open": "[-]",
        "insert_close": "",
        "desc": "Pops the active [RRGGBB] or gradient color override and returns to the default dialogue text color.",
    },
    {
        "tag": "[/]",
        "title": "Reset / Close Style Tag (Shorthand)",
        "syntax": "[b][i]Bold italic[/] Normal",
        "insert_open": "[/]",
        "insert_close": "",
        "desc": "NGUI shorthand tag that closes active text formatting styles ([b], [i], [u], [s], [sub], [sup]).",
    },
    {
        "tag": "[b]...[/b]",
        "title": "Bold Style",
        "syntax": "[b]Emphasized text[/b]",
        "insert_open": "[b]",
        "insert_close": "[/b]",
        "desc": "Renders enclosed text in bold weight inside NGUI rich-text labels.",
    },
    {
        "tag": "[i]...[/i]",
        "title": "Italic Style",
        "syntax": "[i]Whispered thought[/i]",
        "insert_open": "[i]",
        "insert_close": "[/i]",
        "desc": "Slants enclosed text in italics for inner monologues, emphasis, or foreign terms.",
    },
    {
        "tag": "[u]...[/u]",
        "title": "Underline Style",
        "syntax": "[u]Underlined phrase[/u]",
        "insert_open": "[u]",
        "insert_close": "[/u]",
        "desc": "Draws an underline beneath the enclosed characters.",
    },
    {
        "tag": "[s]...[/s]",
        "title": "Strikethrough Style",
        "syntax": "[s]Crossed-out text[/s]",
        "insert_open": "[s]",
        "insert_close": "[/s]",
        "desc": "Draws a horizontal strikethrough line across the enclosed text.",
    },
    {
        "tag": "[sub]...[/sub]",
        "title": "Subscript Text",
        "syntax": "H[sub]2[/sub]O",
        "insert_open": "[sub]",
        "insert_close": "[/sub]",
        "desc": "Shrinks and lowers enclosed characters below the text baseline.",
    },
    {
        "tag": "[sup]...[/sup]",
        "title": "Superscript Text",
        "syntax": "10[sup]th[/sup] Anniversary",
        "insert_open": "[sup]",
        "insert_close": "[/sup]",
        "desc": "Shrinks and raises enclosed characters above the text baseline.",
    },
    {
        "tag": "[url=...]...[/url]",
        "title": "Clickable URL / Link Tag",
        "syntax": "[url=https://example.com]Link[/url]",
        "insert_open": "[url=]",
        "insert_close": "[/url]",
        "desc": "Marks a clickable text span retrievable via NGUI UILabel.GetUrlAtPosition().",
    },
    {
        "tag": "[c]...[/c]",
        "title": "Ignore Label Tint",
        "syntax": "[c]Untinted text[/c]",
        "insert_open": "[c]",
        "insert_close": "[/c]",
        "desc": "Prevents NGUI's widget color multiplier from tinting the enclosed characters.",
    },
    {
        "tag": "{playername}",
        "title": "Player Name Placeholder",
        "syntax": "Good morning, {playername}!",
        "insert_open": "{playername}",
        "insert_close": "",
        "desc": "Represents the protagonist's name in Misora & XUAT .txt dictionaries. Automatically compiled to {0} when saving .unity3d bundles.",
    },
    {
        "tag": "\\n",
        "title": "Explicit Line Break",
        "syntax": "First line\\nSecond line",
        "insert_open": "\\n",
        "insert_close": "",
        "desc": "Forces a line break inside the ADV dialogue box. Pressing Enter in the editor automatically serializes the bundle's line break format.",
    },
    {
        "tag": "──",
        "title": "ADV Dialogue Pause / Dash",
        "syntax": "──Wait right there!",
        "insert_open": "──",
        "insert_close": "",
        "desc": "Standard double box-drawing horizontal dash used at the start of Priconne dialogue interruptions.",
    },
]


# -----------------------------------------------------------------------------
# WCAG 2.1 Contrast-Safe Color Utilities (#13)
# -----------------------------------------------------------------------------
def wcag_relative_luminance(hex_color: str) -> float:
    """Compute WCAG 2.1 relative luminance in [0.0, 1.0] for a #RRGGBB hex string."""
    if not HEX_COLOR_RE.match(hex_color):
        return 0.0

    def _lin(c8: int) -> float:
        s = c8 / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r = _lin(int(hex_color[1:3], 16))
    g = _lin(int(hex_color[3:5], 16))
    b = _lin(int(hex_color[5:7], 16))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag_contrast_ratio(hex_a: str, hex_b: str) -> float:
    """Compute WCAG 2.1 contrast ratio in [1.0, 21.0] between two #RRGGBB colors."""
    la = wcag_relative_luminance(hex_a)
    lb = wcag_relative_luminance(hex_b)
    hi, lo = (la, lb) if la >= lb else (lb, la)
    return (hi + 0.05) / (lo + 0.05)


def best_contrast_fg(
    bg_hex: str,
    dark_fg: str = "#14141a",
    light_fg: str = "#ffffff",
) -> str:
    """Pick whichever of `dark_fg` or `light_fg` maximizes WCAG contrast on `bg_hex`."""
    if not HEX_COLOR_RE.match(bg_hex):
        return light_fg
    c_dark = wcag_contrast_ratio(bg_hex, dark_fg)
    c_light = wcag_contrast_ratio(bg_hex, light_fg)
    return light_fg if c_light >= c_dark else dark_fg


def _ensure_wcag_fg(
    preferred_hex: str,
    bg_hex: str,
    dark_fg: str = "#14141a",
    light_fg: str = "#ffffff",
    min_ratio: float = 4.5,
) -> str:
    """Return `preferred_hex` if it achieves >= `min_ratio` on `bg_hex`, else `best_contrast_fg`."""
    if HEX_COLOR_RE.match(preferred_hex) and HEX_COLOR_RE.match(bg_hex):
        if wcag_contrast_ratio(preferred_hex, bg_hex) >= min_ratio:
            return preferred_hex
    return best_contrast_fg(bg_hex, dark_fg, light_fg)


def _wcag_muted_fg(
    muted_hex: str,
    bg_hex: str,
    fallback_fg: str,
    min_ratio: float = 4.6,
) -> str:
    """Adjust `muted_hex` toward `fallback_fg` only as needed to reach WCAG `min_ratio` on `bg_hex`."""
    if not (HEX_COLOR_RE.match(muted_hex) and HEX_COLOR_RE.match(bg_hex) and HEX_COLOR_RE.match(fallback_fg)):
        return fallback_fg
    if wcag_contrast_ratio(muted_hex, bg_hex) >= min_ratio:
        return muted_hex
    mr, mg, mb = int(muted_hex[1:3], 16), int(muted_hex[3:5], 16), int(muted_hex[5:7], 16)
    fr, fg_c, fb = int(fallback_fg[1:3], 16), int(fallback_fg[3:5], 16), int(fallback_fg[5:7], 16)
    for step in range(1, 21):
        alpha = step / 20.0
        cand = f"#{int(mr + (fr - mr) * alpha):02x}{int(mg + (fg_c - mg) * alpha):02x}{int(mb + (fb - mb) * alpha):02x}"
        if wcag_contrast_ratio(cand, bg_hex) >= min_ratio:
            return cand
    return fallback_fg


def init_process_dpi_awareness() -> None:
    """Set process DPI awareness once at application startup before creating Tk root (Rule 23).

    Ensures consistent rendering scale across displays without mutating process DPI
    awareness dynamically during GUI execution.
    """
    if sys.platform != "win32":
        return
    try:
        # Try SetProcessDpiAwarenessContext (Windows 10 1703+)
        # -2 = DPI_AWARENESS_CONTEXT_SYSTEM_AWARE
        ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-2))
    except Exception:
        try:
            # Fallback to shcore (Windows 8.1+)
            # 1 = PROCESS_SYSTEM_DPI_AWARE
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            try:
                # Fallback to user32 (Vista+)
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def _parse_tk_geometry(geom_str: str) -> Optional[Tuple[int, int, int, int]]:
    """Parse a Tk geometry string WxH+X+Y (including signed +-N and legacy -N offsets) into (w, h, x, y)."""
    if not isinstance(geom_str, str) or not geom_str.strip():
        return None
    m = re.match(
        r"^\s*(\d+)x(\d+)(?:\+([+-]?\d+)|(-\d+))(?:\+([+-]?\d+)|(-\d+))\s*$",
        geom_str,
    )
    if not m:
        return None
    w = int(m.group(1))
    h = int(m.group(2))
    if w <= 0 or h <= 0:
        return None
    x = int(m.group(3) if m.group(3) is not None else m.group(4))
    y = int(m.group(5) if m.group(5) is not None else m.group(6))
    return (w, h, x, y)


def _resolve_persistable_window_geometry(app_obj: Any) -> str:
    """Resolve main-window geometry for persistence, keeping _saved_geometry when minimized/withdrawn/degenerate (MAP-042)."""
    fallback = getattr(app_obj, "_saved_geometry", "")
    fallback_str = fallback.strip() if isinstance(fallback, str) else ""
    try:
        state_fn = getattr(app_obj, "state", None)
        cur_state = state_fn() if callable(state_fn) else "normal"
    except Exception:
        cur_state = "normal"
    if isinstance(cur_state, str) and cur_state in ("iconic", "withdrawn"):
        return fallback_str
    geom_fn = getattr(app_obj, "geometry", None)
    if not callable(geom_fn):
        return fallback_str
    try:
        cur_geom = geom_fn()
    except Exception:
        return fallback_str
    if not isinstance(cur_geom, str):
        return fallback_str
    parsed = _parse_tk_geometry(cur_geom)
    if parsed is None:
        return fallback_str
    gw, gh, gx, gy = parsed
    if gw < 200 or gh < 150 or gx <= -30000 or gy <= -30000:
        return fallback_str
    clean_geom = cur_geom.strip()
    try:
        app_obj._saved_geometry = clean_geom
    except Exception:
        pass
    return clean_geom


def sanitize_window_geometry(
    geom_str: str,
    screen_w: int,
    screen_h: int,
    work_area: Optional[Tuple[int, int, int, int]] = None,
    work_area_fn: Optional[Callable[[int, int], Tuple[int, int, int, int]]] = None,
) -> str:
    """Validate and clamp a Tk geometry string strictly inside monitor work-area bounds (S9c / MAP-042)."""
    parsed = _parse_tk_geometry(geom_str)
    if parsed is None:
        return ""
    w, h, x, y = parsed

    resolved_wa: Optional[Tuple[int, int, int, int]] = None
    if work_area is not None:
        try:
            if len(work_area) == 4:
                wl, wt, wr, wb = (int(v) for v in work_area)
                if wr > wl and wb > wt:
                    resolved_wa = (wl, wt, wr, wb)
        except (TypeError, ValueError):
            resolved_wa = None

    if resolved_wa is None and work_area_fn is not None:
        try:
            cand = work_area_fn(x + w // 2, y + h // 2)
            if cand is not None and len(cand) == 4:
                wl, wt, wr, wb = (int(v) for v in cand)
                if wr > wl and wb > wt:
                    resolved_wa = (wl, wt, wr, wb)
        except Exception:
            resolved_wa = None

    if resolved_wa is None:
        resolved_wa = (0, 0, int(screen_w), int(screen_h))

    wa_left, wa_top, wa_right, wa_bottom = resolved_wa
    wa_w = wa_right - wa_left
    wa_h = wa_bottom - wa_top

    # Clamp dimensions first (safe even if work area is smaller than 400x300)
    if wa_w > 0:
        w = max(min(400, wa_w), min(w, wa_w))
    if wa_h > 0:
        h = max(min(300, wa_h), min(h, wa_h))

    # Full-containment clamp with wa_top / wa_left enforced last
    if wa_w > 0:
        x = max(wa_left, min(x, max(wa_left, wa_right - w)))
    if wa_h > 0:
        y = max(wa_top, min(y, max(wa_top, wa_bottom - h)))

    return f"{w}x{h}+{x}+{y}"


