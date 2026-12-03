# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `24` — lines `12989:1` to `13495:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6800` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._update_char_overflow_indicator`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._update_char_overflow_indicator** (function, L12989–L13014)
  - Signature: `def _update_char_overflow_indicator(self, text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._is_light_theme`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `MisoraApp.apply_auto_word_wrap`
- **MisoraApp._apply_overflow_highlights** (function, L13016–L13047)
  - Signature: `def _apply_overflow_highlights(self, widget: Optional[tk.Text]) -> None:`
  - Calls: `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_ngui_tags_for_widget`
- **MisoraApp._apply_gutter_overflow_tag** (function, L13049–L13072)
  - Signature: `def _apply_gutter_overflow_tag(self, gutter_widget: Optional[tk.Text]) -> None:`
  - Calls: `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_card_text_edited`, `MisoraApp._update_gutter_clean`
- **MisoraApp._draw_single_pixel_ruler** (function, L13074–L13125)
  - Signature: `def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._redraw_pixel_rulers`
- **MisoraApp._redraw_pixel_rulers** (function, L13127–L13154)
  - Signature: `def _redraw_pixel_rulers(self) -> None:`
  - Calls: `MisoraApp._draw_single_pixel_ruler`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._render_continuous_view`
- **MisoraApp.on_revert_box** (function, L13156–L13158)
  - Signature: `def on_revert_box(self) -> None:`
  - Calls: `MisoraApp.open_file`
- **MisoraApp.on_insert_playername** (function, L13160–L13161)
  - Signature: `def on_insert_playername(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._build_xuat_batch_targets** (function, L13163–L13236)
  - Signature: `def _build_xuat_batch_targets( self, doc: Any, boxes_or_indices: Iterable[Any], orig_jp_map: Dict[int, str], ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._sync_modified_boxes_to_xuat`
- **MisoraApp._clearable_xuat_sets** (function, L13238–L13258)
  - Signature: `@staticmethod def _clearable_xuat_sets(result: BatchSyncResult, meta: Dict[str, Any], extra_uids: Optional[Set[int]] = None) -> Tuple[Set[int], Set[int], Set[str]]:`
  - Calls: `clearable_indices.update`, `get`, `items`, `set`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._sync_modified_boxes_to_xuat** (function, L13260–L13348)
  - Signature: `def _sync_modified_boxes_to_xuat( self, doc: Any, boxes_or_indices: Iterable[Any], orig_jp_map: Dict[int, str], backup_dir: Optional[Path] = None, ) -> Tuple[BatchSyncResult, Dict[str, Any]]:`
  - Calls: `MisoraApp._build_xuat_batch_targets`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch** (function, L13285–L13308)
  - Signature: `def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:`
  - Calls: `bool`, `join`, `len`, `messagebox.askyesno`, `preview_lines.append`
- **MisoraApp._box_structural_signature** (function, L13353–L13369)
  - Signature: `@staticmethod def _box_structural_signature( box: Any, text_override: Optional[str] = None, ) -> Tuple[str, str, int, str, Tuple[int, ...]]:`
  - Calls: `getattr`, `int`, `len`, `str`, `tuple`
  - Called by: `MisoraApp._build_doc_structural_signatures`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_replace_all`
- **MisoraApp._build_doc_structural_signatures** (function, L13371–L13384)
  - Signature: `@classmethod def _build_doc_structural_signatures( cls, doc: Any, text_overrides: Optional[Dict[int, str]] = None, ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:`
  - Calls: `MisoraApp._box_structural_signature`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`
- **MisoraApp._snapshot_and_remap_doc_metadata** (function, L13386–L13494)
  - Signature: `def _snapshot_and_remap_doc_metadata( self, old_doc: Any, old_entry: Optional[Dict[str, Any]], new_doc: Any, expected_doc: Optional[Any] = None, allow_unlocked_mismatch: bool = False, ) -> Tuple[bool, Set[int], Dict[i...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._build_doc_structural_signatures`, `_get_box_uid`, `get_document_stable_locks`, `restore_stable_locks`
  - Called by: `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`

## Nearby declarations
- Previous: `MisoraApp._measure_dialogue_metrics` (L12920–L12987)
- Next: `MisoraApp._reload_diverged_entry_from_disk` (L13496–L13614)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 12965–12988
```text
                    w_mid = int(f.measure("".join(piece for _, piece in units[:mid])))
                    if w_mid > safe_w:
                        hi = mid
                    else:
                        lo = mid + 1
                overflow_raw_start = units[lo - 1][0]

            line_metrics.append({
                "line_no": line_no,
                "pixel_width": pixel_width,
                "overflow_raw_start": overflow_raw_start,
                "raw_len": len(raw_line),
            })

        line_count = len(raw_lines)
        return {
            "safe_w": safe_w,
            "digit_w": digit_w,
            "line_count": line_count,
            "has_line_overflow": line_count >= 4,
            "has_width_overflow": any(l["overflow_raw_start"] is not None for l in line_metrics),
            "lines": line_metrics,
        }

```

### After — source lines 13496–13519
```text
    def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:
        """Reload an inactive diverged open_documents entry from disk without switching tabs (DEC-21)."""
        new_env = None
        try:
            old_doc = entry.get("doc")
            old_env = entry.get("env")
            old_jp = entry.get("original_jp_by_uid", {})
            old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
            sync_mgr = getattr(self, "sync_manager", None)

            if entry.get("is_bundle", False):
                b_doc, new_env, b_obj, _ = load_bundle_story(file_path)
                new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, file_path)
                new_jp = {
                    _get_box_uid(b): b.clean_text
                    for b in (getattr(b_doc, "boxes", None) or [])
                    if _get_box_uid(b) is not None
                }
                if sync_mgr is not None:
                    if hasattr(sync_mgr, "register_jp_keys"):
                        sync_mgr.register_jp_keys(new_jp)
                    elif hasattr(sync_mgr, "register_jp_key"):
                        for b_uid, jp_txt in new_jp.items():
                            sync_mgr.register_jp_key(b_uid, jp_txt)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
