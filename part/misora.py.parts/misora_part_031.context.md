# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `31` — lines `14672:1` to `15137:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5790` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_results_step`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_results_step** (function, L14672–L14683)
  - Signature: `def _on_results_step(self, delta: int) -> str:`
  - Calls: `MisoraApp._select_result_index`
- **MisoraApp._select_result_index** (function, L14685–L14771)
  - Signature: `def _select_result_index(self, idx: int, jump: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`, `MisoraApp._update_views`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._on_results_step`
- **MisoraApp.on_clear_search** (function, L14773–L14781)
  - Signature: `def on_clear_search(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._reset_search_results_state`
- **MisoraApp._sync_recent_files_menu** (function, L14786–L14805)
  - Signature: `def _sync_recent_files_menu(self) -> None:`
  - Calls: `getattr`, `hasattr`, `isinstance`, `p.exists`, `self.recent_menu.add_command`, `self.recent_menu.add_separator`, `self.recent_menu.delete`
- **MisoraApp._clear_recent_files** (function, L14807–L14810)
  - Signature: `def _clear_recent_files(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.show_toast`
- **MisoraApp.on_open_file** (function, L14812–L14848)
  - Signature: `def on_open_file(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_open_folder** (function, L14850–L14857)
  - Signature: `def on_open_folder(self) -> None:`
  - Calls: `MisoraApp._process_opened_folder`
  - Called by: `MisoraApp.on_browse_scope_path`
- **MisoraApp._get_project_display_path** (function, L14859–L14873)
  - Signature: `def _get_project_display_path(self) -> str:`
  - Calls: `Path`, `Path.exists`, `first_root.exists`, `getattr`, `str`
  - Called by: `MisoraApp._sync_scope_widgets`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_paths_dialog`
- **MisoraApp._on_folder_path_var_trace** (function, L14875–L14890)
  - Signature: `def _on_folder_path_var_trace(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
- **MisoraApp._sync_scope_widgets** (function, L14892–L14924)
  - Signature: `def _sync_scope_widgets(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp._process_opened_folder`, `MisoraApp.on_show_find`, `MisoraApp.on_show_replace`, `MisoraApp.open_project`
- **MisoraApp.on_browse_scope_path** (function, L14926–L14932)
  - Signature: `def on_browse_scope_path(self) -> None:`
  - Calls: `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_folder`
- **MisoraApp.on_browse_project_folder** (function, L14934–L14944)
  - Signature: `def on_browse_project_folder(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp._save_user_prefs`, `MisoraApp._set_project_folder`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_browse_scope_path`
- **MisoraApp.on_show_find** (function, L14949–L14958)
  - Signature: `def on_show_find(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`
  - Called by: `MisoraApp._on_ctrl_f`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_show_find_in_files`
- **MisoraApp.on_show_find_in_files** (function, L14960–L14962)
  - Signature: `def on_show_find_in_files(self) -> None:`
  - Calls: `MisoraApp.on_show_find`
  - Called by: `MisoraApp._on_ctrl_shift_f`
- **MisoraApp.on_show_replace** (function, L14964–L14972)
  - Signature: `def on_show_replace(self) -> None:`
  - Calls: `MisoraApp._show_replace_row`, `MisoraApp._sync_scope_widgets`
  - Called by: `MisoraApp._on_ctrl_h`, `MisoraApp._on_misora_shortcut`
- **MisoraApp._hide_search_bar** (function, L14974–L14979)
  - Signature: `def _hide_search_bar(self) -> None:`
  - Calls: `hasattr`, `self.search_frame.pack_forget`, `self.var_continuous_view.get`, `target.focus_set`
- **MisoraApp._apply_compiled_replacement** (function, L14981–L15026)
  - Signature: `def _apply_compiled_replacement( self, text: str, matcher: Callable[[str], List[Any]], replacement: str, is_regex: bool = False, ignore_ws: bool = False, count: int = 0, regex_pattern: Optional[re.Pattern] = None, ) -...`
  - Calls: `getattr`, `getattr.get`, `hasattr`, `isinstance`, `len`, `matcher`, `re.compile`, `reversed`, `rx.subn`, `self.var_case.get`
  - Called by: `MisoraApp._replace_box_preserving_segments`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`
- **MisoraApp._replace_box_preserving_segments** (function, L15028–L15096)
  - Signature: `def _replace_box_preserving_segments( self, doc: Any, box_index: int, matcher: Callable[[str], List[Any]], replace_text: str, is_regex: bool = False, ignore_ws: bool = False, regex_pattern: Optional[re.Pattern] = None...`
  - Calls: `MisoraApp._apply_compiled_replacement`
  - Called by: `MisoraApp.on_replace_all`
- **MisoraApp._confirm_closed_files_for_op** (function, L15098–L15136)
  - Signature: `def _confirm_closed_files_for_op(self, op: Any, is_undo: bool = True) -> bool:`
  - Calls: `MisoraApp._find_open_doc_key`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`

## Nearby declarations
- Previous: `MisoraApp._on_results_click` (L14653–L14670)
- Next: `MisoraApp.on_replace_next` (L15138–L15253)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 14648–14671
```text
                line_no += 1

        self.txt_results.config(state="disabled")
        self.txt_results.yview_moveto(y_frac)

    def _on_results_click(self, event: tk.Event) -> str:
        """Handle clicking a file header (collapse/expand) or a match row (jump & highlight)."""
        self.txt_results.focus_set()
        idx_str = self.txt_results.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        entry = self._result_line_map.get(line_no)
        if not entry:
            return "break"

        kind, payload = entry
        if kind == "header":
            grp = self._file_group_lookup.get(payload)
            if grp is not None:
                grp["collapsed"] = not grp["collapsed"]
                self._render_search_results()
        elif kind == "item":
            self._select_result_index(int(payload), jump=True)
        return "break"

```

### After — source lines 15138–15161
```text
    def on_replace_next(self) -> None:
        """Find and replace the next occurrence in the active file."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        if not self.current_file_path:
            messagebox.showinfo("Replace", "No active file open to replace in.")
            return

        match_case = bool(getattr(self, "var_case", None) and self.var_case.get())
        use_regex = bool(getattr(self, "var_regex", None) and self.var_regex.get())
        ignore_ws = bool(getattr(self, "var_ignore_ws", None) and self.var_ignore_ws.get()) if getattr(self, "var_ignore_ws", None) is not None else False

        try:
            opts = SearchOptions(
                query=find_text,
                match_case=match_case,
                use_regex=use_regex,
                ignore_whitespace=ignore_ws,
            )
            search_engine = getattr(self, "search_engine", None)
            compile_fn = search_engine._compile_matcher if search_engine else ProjectSearchEngine._compile_matcher
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
