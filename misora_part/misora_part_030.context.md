# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `30` — lines `14209:1` to `14671:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5811` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_reload`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_reload** (function, L14209–L14211)
  - Signature: `def on_reload(self) -> None:`
  - Calls: `MisoraApp.open_file`
- **MisoraApp.on_start_search** (function, L14216–L14360)
  - Signature: `def on_start_search(self) -> None:`
  - Calls: `MisoraApp._reset_search_results_state`, `MisoraApp._resolve_project_search_roots`, `MisoraApp._set_project_folder`, `MisoraApp._switch_dock_tab`
- **MisoraApp._reset_search_results_state** (function, L14362–L14372)
  - Signature: `def _reset_search_results_state(self) -> None:`
  - Calls: `self._file_group_lookup.clear`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.active_search_results.clear`, `self.search_file_groups.clear`, `self.txt_results.config`, `self.txt_results.delete`
  - Called by: `MisoraApp.on_clear_search`, `MisoraApp.on_start_search`
- **MisoraApp.on_cancel_search** (function, L14374–L14384)
  - Signature: `def on_cancel_search(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self._progress_mgr.cancel`, `self._search_cancel_event.set`, `self.btn_cancel.config`, `self.lbl_status.config`, `self.logger.info`
- **MisoraApp._run_background_search** (function, L14386–L14476)
  - Signature: `def _run_background_search( self, paths: List[Path], options: SearchOptions, mem_docs: Optional[Dict[Path, Any]] = None, search_seq: int = 1, skip_paths: Optional[set] = None, initial_skipped: Optional[List[Tuple[Path...`
  - Calls: `_put_queue_cancellable`
- **MisoraApp._run_background_search._is_cancelled** (function, L14401–L14402)
  - Signature: `def _is_cancelled() -> bool:`
  - Calls: `bool`, `cancel_event.is_set`, `getattr`
- **MisoraApp._run_background_search._is_cancelled** (function, L14404–L14410)
  - Signature: `def _is_cancelled() -> bool:`
  - Calls: `bool`, `ev.is_set`, `getattr`
- **MisoraApp._run_background_search.on_prog** (function, L14412–L14424)
  - Signature: `def on_prog(cur, tot, filename):`
  - Calls: `_put_queue_cancellable`
- **MisoraApp._run_background_search.on_err** (function, L14426–L14427)
  - Signature: `def on_err(fp, reason):`
  - Calls: `Path`, `skipped_entries.append`, `str`
- **MisoraApp._process_search_queue** (function, L14478–L14588)
  - Signature: `def _process_search_queue(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`
- **MisoraApp._render_search_results** (function, L14590–L14651)
  - Signature: `def _render_search_results(self) -> None:`
  - Calls: `len`, `max`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.txt_results.config`, `self.txt_results.delete`, `self.txt_results.insert`, `self.txt_results.tag_add`, `self.txt_results.yview`, `self.txt_results.yview_moveto`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`
- **MisoraApp._on_results_click** (function, L14653–L14670)
  - Signature: `def _on_results_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_search_results`, `MisoraApp._select_result_index`

## Nearby declarations
- Previous: `MisoraApp._save_document_entry` (L14076–L14207)
- Next: `MisoraApp._on_results_step` (L14672–L14683)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 14185–14208
```text
                        orig_jp_map=orig_by_uid,
                        backup_dir=backup_dir,
                    )
                    if orphan_uids:
                        self.logger.info(
                            "XUAT Sync",
                            f"Cleared {len(orphan_uids)} orphan modified box UID(s) for '{cur_p.name}' without active status mutation.",
                        )
                    clearable_uids, _clear_idx, _failed = self._clearable_xuat_sets(result, meta, extra_uids=orphan_uids)
                    entry["modified_box_uids"] = modified_uids - clearable_uids
                except Exception as e:
                    entry["modified_box_uids"] = modified_uids
                    self.logger.warning("XUAT Sync", f"Secondary XUAT sync failed for inactive doc: {e}")
            else:
                entry["modified_box_uids"] = set()

            self._refresh_opened_files_list()
            return True
        except Exception as exc:
            if restore_stale_on_fail and isinstance(entry, dict):
                entry["stale_disk_diverged"] = True
            self.logger.exception(f"Failed saving document entry '{cur_p}':", exc)
            return False

```

### After — source lines 14672–14695
```text
    def _on_results_step(self, delta: int) -> str:
        """Navigate up/down through visible search hits using keyboard arrow keys."""
        if not self.active_search_results:
            return "break"

        if self._selected_result_idx is None:
            next_idx = 0
        else:
            next_idx = max(0, min(len(self.active_search_results) - 1, self._selected_result_idx + delta))

        self._select_result_index(next_idx, jump=True)
        return "break"

    def _select_result_index(self, idx: int, jump: bool = True) -> None:
        """Highlight selected search row and jump to the matching file/box."""
        if not (0 <= idx < len(self.active_search_results)):
            return

        self._selected_result_idx = idx
        res = self.active_search_results[idx]

        grp = self._file_group_lookup.get(str(res.file_path))
        if grp and grp["collapsed"]:
            grp["collapsed"] = False
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
