# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `27` — lines `14631:1` to `15232:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7481` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_results_click`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_results_click** (function, L14631–L14648)
  - Signature: `def _on_results_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_search_results`, `MisoraApp._select_result_index`
- **MisoraApp._on_results_step** (function, L14650–L14661)
  - Signature: `def _on_results_step(self, delta: int) -> str:`
  - Calls: `MisoraApp._select_result_index`
- **MisoraApp._select_result_index** (function, L14663–L14749)
  - Signature: `def _select_result_index(self, idx: int, jump: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`, `MisoraApp._update_views`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._on_results_step`
- **MisoraApp.on_clear_search** (function, L14751–L14759)
  - Signature: `def on_clear_search(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._reset_search_results_state`
- **MisoraApp._sync_recent_files_menu** (function, L14764–L14783)
  - Signature: `def _sync_recent_files_menu(self) -> None:`
  - Calls: `getattr`, `hasattr`, `isinstance`, `p.exists`, `self.recent_menu.add_command`, `self.recent_menu.add_separator`, `self.recent_menu.delete`
- **MisoraApp._clear_recent_files** (function, L14785–L14788)
  - Signature: `def _clear_recent_files(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.show_toast`
- **MisoraApp.on_open_file** (function, L14790–L14826)
  - Signature: `def on_open_file(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_open_folder** (function, L14828–L14835)
  - Signature: `def on_open_folder(self) -> None:`
  - Calls: `MisoraApp._process_opened_folder`
  - Called by: `MisoraApp.on_browse_scope_path`
- **MisoraApp._get_project_display_path** (function, L14837–L14851)
  - Signature: `def _get_project_display_path(self) -> str:`
  - Calls: `Path`, `Path.exists`, `first_root.exists`, `getattr`, `str`
  - Called by: `MisoraApp._sync_scope_widgets`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_paths_dialog`
- **MisoraApp._on_folder_path_var_trace** (function, L14853–L14868)
  - Signature: `def _on_folder_path_var_trace(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
- **MisoraApp._sync_scope_widgets** (function, L14870–L14902)
  - Signature: `def _sync_scope_widgets(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp._process_opened_folder`, `MisoraApp.on_show_find`, `MisoraApp.on_show_replace`, `MisoraApp.open_project`
- **MisoraApp.on_browse_scope_path** (function, L14904–L14910)
  - Signature: `def on_browse_scope_path(self) -> None:`
  - Calls: `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_folder`
- **MisoraApp.on_browse_project_folder** (function, L14912–L14922)
  - Signature: `def on_browse_project_folder(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp._save_user_prefs`, `MisoraApp._set_project_folder`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_browse_scope_path`
- **MisoraApp.on_show_find** (function, L14927–L14936)
  - Signature: `def on_show_find(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`
  - Called by: `MisoraApp._on_ctrl_f`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_show_find_in_files`
- **MisoraApp.on_show_find_in_files** (function, L14938–L14940)
  - Signature: `def on_show_find_in_files(self) -> None:`
  - Calls: `MisoraApp.on_show_find`
  - Called by: `MisoraApp._on_ctrl_shift_f`
- **MisoraApp.on_show_replace** (function, L14942–L14950)
  - Signature: `def on_show_replace(self) -> None:`
  - Calls: `MisoraApp._show_replace_row`, `MisoraApp._sync_scope_widgets`
  - Called by: `MisoraApp._on_ctrl_h`, `MisoraApp._on_misora_shortcut`
- **MisoraApp._hide_search_bar** (function, L14952–L14957)
  - Signature: `def _hide_search_bar(self) -> None:`
  - Calls: `hasattr`, `self.search_frame.pack_forget`, `self.var_continuous_view.get`, `target.focus_set`
- **MisoraApp._apply_compiled_replacement** (function, L14959–L15004)
  - Signature: `def _apply_compiled_replacement( self, text: str, matcher: Callable[[str], List[Any]], replacement: str, is_regex: bool = False, ignore_ws: bool = False, count: int = 0, regex_pattern: Optional[re.Pattern] = None, ) -...`
  - Calls: `getattr`, `getattr.get`, `hasattr`, `isinstance`, `len`, `matcher`, `re.compile`, `reversed`, `rx.subn`, `self.var_case.get`
  - Called by: `MisoraApp._replace_box_preserving_segments`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`
- **MisoraApp._replace_box_preserving_segments** (function, L15006–L15074)
  - Signature: `def _replace_box_preserving_segments( self, doc: Any, box_index: int, matcher: Callable[[str], List[Any]], replace_text: str, is_regex: bool = False, ignore_ws: bool = False, regex_pattern: Optional[re.Pattern] = None...`
  - Calls: `MisoraApp._apply_compiled_replacement`
  - Called by: `MisoraApp.on_replace_all`
- **MisoraApp._confirm_closed_files_for_op** (function, L15076–L15114)
  - Signature: `def _confirm_closed_files_for_op(self, op: Any, is_undo: bool = True) -> bool:`
  - Calls: `MisoraApp._find_open_doc_key`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp.on_replace_next** (function, L15116–L15231)
  - Signature: `def on_replace_next(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`

## Nearby declarations
- Previous: `MisoraApp._render_search_results` (L14568–L14629)
- Next: `MisoraApp.on_replace_all` (L15233–L15864)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 14607–14630
```text
                    self.txt_results.insert(f"{line_no}.end", speaker_prefix, row_tags)

                snip_col_start = len(prefix_indent) + len(box_str) + len(speaker_prefix)
                self.txt_results.insert(f"{line_no}.end", snippet + "\n", row_tags)

                if r.match_in_speaker and r.speaker:
                    sp_offset = len(prefix_indent) + len(box_str) + 1
                    hs = sp_offset + max(0, r.snippet_start)
                    he = sp_offset + max(r.snippet_start, r.snippet_end)
                    if he > hs:
                        self.txt_results.tag_add("match_hl", f"{line_no}.{hs}", f"{line_no}.{he}")
                else:
                    hs = snip_col_start + max(0, r.snippet_start)
                    he = snip_col_start + max(r.snippet_start, r.snippet_end)
                    if he > hs:
                        self.txt_results.tag_add("match_hl", f"{line_no}.{hs}", f"{line_no}.{he}")

                self._result_line_map[line_no] = ("item", res_idx)
                self._result_idx_to_line[res_idx] = line_no
                line_no += 1

        self.txt_results.config(state="disabled")
        self.txt_results.yview_moveto(y_frac)

```

### After — source lines 15233–15256
```text
    def on_replace_all(self) -> None:
        """Replace all occurrences in current file or across project/folder (BUG-24)."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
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
            matcher = compile_fn(opts)
        except Exception as e:
            self.set_status(f"Invalid search pattern: {e}", is_error=True)
            messagebox.showerror("Search Error", f"Invalid search pattern:\n{e}")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
