# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `13` — lines `6808:1` to `7302:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `section_comment` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7035` (heuristic only)

## Enclosing scope
- `MisoraApp`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._build_side_drawer** (function, L6811–L6873)
  - Signature: `def _build_side_drawer(self) -> None:`
  - Calls: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_mtl_tab`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._build_customize_tab** (function, L6875–L7097)
  - Signature: `def _build_customize_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._detect_active_preset_name`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
- **MisoraApp._build_glossary_tab** (function, L7099–L7172)
  - Signature: `def _build_glossary_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._render_glossary_list`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
- **MisoraApp._open_side_drawer** (function, L7174–L7184)
  - Signature: `def _open_side_drawer(self, tab: str = "customize") -> None:`
  - Calls: `MisoraApp._switch_side_drawer_tab`
  - Called by: `MisoraApp._toggle_side_drawer`
- **MisoraApp._close_side_drawer** (function, L7186–L7195)
  - Signature: `def _close_side_drawer(self) -> None:`
  - Calls: `hasattr`, `self.h_paned.forget`, `self.h_paned.panes`, `self.h_paned.winfo_exists`, `self.side_drawer.winfo_exists`, `str`
  - Called by: `MisoraApp._toggle_side_drawer`, `MisoraApp.on_import_from_xuat`
- **MisoraApp._toggle_side_drawer** (function, L7197–L7201)
  - Signature: `def _toggle_side_drawer(self, tab: str) -> None:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._open_side_drawer`
  - Called by: `MisoraApp.on_open_translator_assistant`
- **MisoraApp._switch_side_drawer_tab** (function, L7203–L7229)
  - Signature: `def _switch_side_drawer_tab(self, tab: str) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._build_side_drawer`, `MisoraApp._open_side_drawer`
- **MisoraApp._on_font_pref_changed** (function, L7231–L7258)
  - Signature: `def _on_font_pref_changed(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._on_custom_font_selected** (function, L7260–L7268)
  - Signature: `def _on_custom_font_selected(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._refresh_custom_fonts** (function, L7270–L7281)
  - Signature: `def _refresh_custom_fonts(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp.set_status`, `MisoraApp.show_toast`
- **MisoraApp._open_fonts_folder** (function, L7283–L7293)
  - Signature: `def _open_fonts_folder(self) -> None:`
  - Calls: `MisoraApp.set_status`
- **MisoraApp._adjust_dialogue_font_size** (function, L7295–L7301)
  - Signature: `def _adjust_dialogue_font_size(self, delta: int) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`

## Nearby declarations
- Previous: `MisoraApp._insert_compiled_ngui_text.emit_styled_run` (L6693–L6724)
- Next: `MisoraApp._pick_theme_color` (L7303–L7318)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 6784–6807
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

### After — source lines 7303–7326
```text
    def _pick_theme_color(self, key: str) -> None:
        cur = self.theme.get(key, "#ffffff")
        chosen = colorchooser.askcolor(color=cur, title=f"Select Color ({key})", parent=self)
        if chosen and chosen[1]:
            hex_val = chosen[1].lower()
            self.theme[key] = hex_val
            if key in self._theme_hex_vars:
                self._theme_hex_vars[key].set(hex_val)
            if key in self._theme_swatch_buttons:
                self._theme_swatch_buttons[key].configure(bg=hex_val, activebackground=hex_val)
            if key == "misora_pink":
                self.theme["misora_pink_hover"] = self._shift_hex(hex_val, 22)
                self.theme["misora_pink_active"] = self._shift_hex(hex_val, -26)
            if hasattr(self, "var_preset"):
                self.var_preset.set(self._detect_active_preset_name())
            self._apply_theme_and_fonts_live(save=True)

    def _commit_theme_hex(self, key: str) -> None:
        hvar = self._theme_hex_vars.get(key)
        if not hvar:
            return
        val = hvar.get().strip()
        if not val.startswith("#"):
            val = "#" + val
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
