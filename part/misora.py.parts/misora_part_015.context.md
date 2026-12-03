# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `15` — lines `6830:1` to `7304:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `section_comment` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6767` (heuristic only)

## Enclosing scope
- `MisoraApp`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_side_drawer** (function, L6833–L6895)
  - Signature: `def _build_side_drawer(self) -> None:`
  - Calls: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_mtl_tab`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._build_customize_tab** (function, L6897–L7119)
  - Signature: `def _build_customize_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._detect_active_preset_name`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
- **MisoraApp._build_glossary_tab** (function, L7121–L7194)
  - Signature: `def _build_glossary_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._render_glossary_list`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
- **MisoraApp._open_side_drawer** (function, L7196–L7206)
  - Signature: `def _open_side_drawer(self, tab: str = "customize") -> None:`
  - Calls: `MisoraApp._switch_side_drawer_tab`
  - Called by: `MisoraApp._toggle_side_drawer`
- **MisoraApp._close_side_drawer** (function, L7208–L7217)
  - Signature: `def _close_side_drawer(self) -> None:`
  - Calls: `hasattr`, `self.h_paned.forget`, `self.h_paned.panes`, `self.h_paned.winfo_exists`, `self.side_drawer.winfo_exists`, `str`
  - Called by: `MisoraApp._toggle_side_drawer`, `MisoraApp.on_import_from_xuat`
- **MisoraApp._toggle_side_drawer** (function, L7219–L7223)
  - Signature: `def _toggle_side_drawer(self, tab: str) -> None:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._open_side_drawer`
  - Called by: `MisoraApp.on_open_translator_assistant`
- **MisoraApp._switch_side_drawer_tab** (function, L7225–L7251)
  - Signature: `def _switch_side_drawer_tab(self, tab: str) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._build_side_drawer`, `MisoraApp._open_side_drawer`
- **MisoraApp._on_font_pref_changed** (function, L7253–L7280)
  - Signature: `def _on_font_pref_changed(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._on_custom_font_selected** (function, L7282–L7290)
  - Signature: `def _on_custom_font_selected(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._refresh_custom_fonts** (function, L7292–L7303)
  - Signature: `def _refresh_custom_fonts(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp.set_status`, `MisoraApp.show_toast`

## Nearby declarations
- Previous: `MisoraApp._insert_compiled_ngui_text.emit_styled_run` (L6715–L6746)
- Next: `MisoraApp._open_fonts_folder` (L7305–L7315)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 6806–6829
```text
                elif tok_low in ("[c]", "[/c]", "[/url]") or tok_low.startswith("[url="):
                    pass
                elif tok == "[-]":
                    if color_stack:
                        color_stack.pop()
                elif m.group(4) is not None:
                    c1 = "#" + m.group(4).lower()[:6]
                    c2 = ("#" + m.group(5).lower()[:6]) if m.group(5) else None
                    color_stack.append((c1, c2))
                elif tok in ("{playername}", "{0}"):
                    widget.insert(mark_name, "{playername}", base_tags + ("compiled_player",))
                else:
                    emit_styled_run(tok)

                last_idx = m.end()

            if last_idx < len(raw_text):
                emit_styled_run(raw_text[last_idx:])
        finally:
            try:
                widget.mark_unset(mark_name)
            except Exception:
                pass

```

### After — source lines 7305–7328
```text
    def _open_fonts_folder(self) -> None:
        """Create assets/fonts/ if missing and open it in the file explorer."""
        fonts_dir = SCRIPT_DIR / "assets" / "fonts"
        try:
            fonts_dir.mkdir(parents=True, exist_ok=True)
            if sys.platform == "win32":
                os.startfile(str(fonts_dir))
            else:
                self.set_status(f"Fonts folder: {fonts_dir}")
        except Exception as exc:
            self.set_status(f"Could not open fonts folder: {exc}", is_error=True)

    def _adjust_dialogue_font_size(self, delta: int) -> None:
        cur = int(self.prefs["dialogue_font_size"])
        new_sz = max(8, min(28, cur + delta))
        self.prefs["dialogue_font_size"] = new_sz
        if hasattr(self, "var_dlg_font_sz"):
            self.var_dlg_font_sz.set(new_sz)
        self._apply_theme_and_fonts_live(save=True)

    def _pick_theme_color(self, key: str) -> None:
        cur = self.theme.get(key, "#ffffff")
        chosen = colorchooser.askcolor(color=cur, title=f"Select Color ({key})", parent=self)
        if chosen and chosen[1]:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
