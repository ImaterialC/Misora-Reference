## Response:
gpt-6-t-mini

> Worked for 12m 22s

# MISORA: STORY EDITOR - Post-T-04 Read-Only Audit

BASELINE VERIFIED

**Audited baseline**

| Item | Verified value |
|--------|--------|
| Repository | `ImaterialC/Misora-Editor` |
| Branch | `main` |
| Commit | `8affb7c53b6af6047ace423c7e4d830a978eb644` |
| Product version | `1.4.15` |
| Reference repository | `ImaterialC/Misora-Reference` |
| Existing test baseline | 473 PASS / 35 SKIP / 6 FAIL / 2 ERROR |
| Audit mode | Strictly read-only |

The pinned commit resolves successfully. Its commit title is *T-04: Closeout M-1..M-9 Windows QA PASS &amp; regenerate MISORA\_SYMBOL\_INDEX.md (516 tests)*\.

The five mandatory context documents were retrieved. The three existing post-T-04 reports were also inspected. No source changes, test executions, or release operations were performed.

## Findings

### $$SCAN-001$$ All Script navigation captures the new index as the previous active index

**Wave &amp; assessed severity\:** Wave 2 - P2 (confirmed defect mechanism; UI-state corruption, without evidence of document-data corruption).

**Evidence label\:** `SOURCE-OBSERVED + NEEDS-REPRO`

**Location\:**

- `misora.py:13394-13414` - `MisoraApp.on_next_box`
- `misora.py:13369-13392` - `MisoraApp.on_prev_box`
- `misora.py:12447-12486` - `MisoraApp._focus_continuous_box`
- `misora.py:12087-12101` - `MisoraApp._set_as_active_card`

**Verbatim snippets\:**

`misora.py:13409-13414`

```python
        if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
            self.current_box_idx += 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
```

`misora.py:12458-12466`

```python
        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
```

`misora.py:12094-12097`

```python
        if old_idx is not None and old_idx >= 0 and old_idx != new_idx:
            old_card = vis_cards.get(old_idx)
            if old_card is not None and old_card.winfo_exists() and old_card.bound_box_idx == old_idx:
                self._apply_as_card_visual_state(old_card, False)
```

**Failure mechanism**

The Next handler increments `current_box_idx` before calling `_focus_continuous_box()`\.

The latter then captures `old_idx` from the already-incremented value. Consequently, the previous index is lost. The resulting call to `_set_as_active_card(old_idx, target_idx)` receives equal indices, so the previous card is not de-highlighted.

Prev has the corresponding decrement-before-focus sequence.

This explains the reported accumulation of purple cards and why subsequently clicking another card clears only the immediately previous active highlight.

The pool-recycling theory in the earlier priority-watch report is not the primary root cause: rebinding calls `_patch_as_card_header()`, which recalculates active styling. The index-capture ordering is more directly supported by the source.

**Minimal verification probe**

1. Open a story with enough boxes to navigate.
2. Switch to All Script.
3. Navigate several consecutive boxes using Down, Up, Alt+Right, or Alt+Left.
4. Observe whether earlier cards retain the purple active background.
5. Repeat by clicking a distant visible card and compare the resulting highlights.

The expected verification is that the previous card remains highlighted after keyboard navigation, while the active index changes. The Windows reproductions already recorded in `OPEN_ISSUES.md` provide independent reported evidence for the visible defect.

## $$SCAN-002$$ XUAT cleanup scan survives parent application teardown

**Wave &amp; assessed severity\:** Wave 0 - P2. Conditional process-level stability risk when the application closes during an active cleanup scan. The scan is reachable through normal post-import cleanup; the reported Tcl abort remains unproven as a direct consequence.

**Evidence label\:** `SOURCE-OBSERVED + NEEDS-REPRO`

**Location\:**

- `misora.py:2802-2811` - `MisoraApp.destroy`
- `misora.py:22390-22426` - `XuatCleanupDialog._start_async_scan`
- `misora.py:22815-22854` - `XuatCleanupDialog._cancel_async_work` / `_on_close`

**Verbatim snippets - `misora.py:2802-2808`\:**

```python
        for dlg_attr in ("_xuat_cleanup_dialog", "_xuat_cleanup_settings_dialog", "_import_xuat_dialog"):
            dlg_obj = getattr(self, dlg_attr, None)
            if dlg_obj is not None:
                try:
                    safe_grab_release(dlg_obj)
                    if dlg_obj.winfo_exists():
                        dlg_obj.destroy()
```

**Verbatim snippet - `misora.py:22390-22397`\:**

```python
        def _on_prog(processed: int, total: int) -> None:
            if cancel_ev.is_set():
                return
            with scan_prog_lock:
                self_prog = (gen, processed, total)
                scan_prog_box[0] = self_prog
            frac = (processed / total) if total > 0 else -1.0
            _mgr_post_prog(frac, self._format_scan_progress(processed, total))
```

**Verbatim snippet - `misora.py:22839-22844`\:**

```python
    def _on_close(self) -> None:
        self._cancel_async_work()
        self._item_to_cand.clear()
        self._cand_items.clear()
        self.var_duplicate_scope = None  # type: ignore[assignment]
        self.var_linebreak_policy = None  # type: ignore[assignment]
```

**Failure mechanism &amp; minimal verification probe**

The cleanup dialog's cancellation routine is reached through `_on_close()`\. However, the application's `destroy()` method directly invokes `dlg_obj.destroy()`\.

That direct destruction does not invoke the dialog's `WM_DELETE_WINDOW` handler. Consequently, when the cleanup scan is still running\:

1. `_scan_cancel_event` is not necessarily set.
2. The daemon worker can continue after its Toplevel and parent root have been destroyed.
3. `_on_prog` closes over the dialog's `self` reference, despite the nearby worker-design comment explicitly requiring workers not to retain Tk widgets or the app.
4. When the worker eventually releases those references, Tk variables and associated objects may be finalized from the worker thread.

This is a plausible route to cross-thread Tk finalization and the `Variable.__del__` / `Tcl_AsyncDelete` failures. It is **not yet proof** of the exact C-level abort mechanism.

**Minimal probe\:** Block `classify_cleanup_candidates()` on a test-controlled `threading.Event`, open the cleanup dialog, and call `app.destroy()` on the UI thread. Inspect the dialog's cancellation event and worker liveness after destruction. Release the worker and check for late callbacks, `Variable.__del__` warnings, or a Tcl abort during repeated teardown.

**Additional Wave 0 inventory**

The pinned `misora.py` source scan found\:

| Item | Observed count |
|--------|--------|
| `.after()` scheduling calls | 26 |
| `.after_idle()` calls | 10 |
| `.after_cancel()` calls | 42 |
| `threading.Thread()` startup sites | 7 |
| `ThreadPoolExecutor` creation sites | 1 |
| Tk Variable constructor occurrences across `misora.py` | 83 |

The six daemon thread locations supplied in the audit brief are present. There is also a seventh daemon worker at `misora.py:14403`, the background search worker. Its cancellation event is set on teardown, but the search thread is not joined by `MisoraApp.destroy()`\.

One older concern can be closed: `_mtl_all_executor` is not missing teardown. `_cancel_mtl_all_batch()` calls `executor.shutdown(wait=False, cancel_futures=True)` at `misora.py:18133-18139`, and the root destruction paths call that cancellation helper.

---

## $$SCAN-003$$ Multi-file Replace All silently skips failed files

**Wave &amp; assessed severity\:** Wave 1 - P2. A bulk operation can finish with incomplete coverage while the UI does not identify the omitted or failed files.

**Evidence label\:** `SOURCE-OBSERVED + NEEDS-REPRO`

**Location\:**

- `misora.py:15389-15421` - `MisoraApp.on_replace_all`, candidate discovery
- `misora.py:15530-15531` - per-file replacement exception handler
- `misora.py:15581-15583` - completion reporting

**Verbatim snippet - `misora.py:15420-15421`\:**

```python
                except Exception:
                    pass
```

**Verbatim snippet - `misora.py:15530-15531`\:**

```python
                except Exception as ex:
                    self.logger.error("Search", f"Failed replacing in {fpath}: {ex}")
```

**Verbatim snippet - `misora.py:15581-15583`\:**

```python
            self.lbl_status.config(text=f"Bulk Replace Complete: Updated {replaced_files_count} file(s).")
            self.logger.info("Search", f"Bulk replaced '{find_text}' -> '{replace_text}' in {replaced_files_count} file(s)")
            messagebox.showinfo("Replace All Complete", f"Successfully replaced '{find_text}' across {replaced_files_count} file(s).")
```

**Failure mechanism &amp; minimal verification probe**

During candidate discovery, an exception from bundle loading, strict text decoding, or file I/O is swallowed. That file is not added to `matching_files`, and no failure record is retained.

During the replacement pass, a per-file error is logged, but the completion path still reports success for the successful subset without displaying which target files failed.

The user can therefore receive a successful completion dialog without knowing that a target file was skipped or failed. The actual replacement count is displayed, but not the failure count or failed paths.

**Minimal probe\:** Use a folder containing two files with the same replacement target. Inject a `load_bundle_story()` or `read_text_file_strictly()` exception for one file during discovery, allowing the other file to proceed. Then repeat with a write exception during the replacement phase. Inspect the final UI: the successful file is reported, but the failed file is not identified to the user.

This is a new observation, not a re-report of the already verified close/save behavior.

---

## $$SCAN-004$$ Failed bundle cache refresh leaves disk and open-document state divergent

**Wave &amp; assessed severity\:** Wave 1 - P2. Conditional data-integrity risk: a later save can overwrite a successful disk mutation with stale in-memory document content.

**Evidence label\:** `SOURCE-OBSERVED + NEEDS-REPRO`

**Location\:**

- `misora.py:15543-15558` - `MisoraApp.on_replace_all`, open-document cache refresh
- `misora.py:15982-16000` - `MisoraApp._apply_delta`, `BulkFileDelta` rollback
- `misora.py:16015-16018` - rollback error reporting

**Verbatim snippet - `misora.py:15543-15550`\:**

```python
                            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
                            old_env = entry.get("env")
                            if old_env is not None and old_env is not b_env:
                                dispose_unity_env(old_env)
                            entry["doc"] = b_doc
                            entry["env"] = b_env
                            entry["obj"] = b_obj
                            entry["dirty"] = False
```

**Verbatim snippet - `misora.py:15557-15558`\:**

```python
                        except Exception as ex_refresh:
                            self.logger.error("Search", f"Failed refreshing bundle cache for {fp}: {ex_refresh}")
```

**Verbatim snippet - `misora.py:15999-16000`\:**

```python
                                except Exception:
                                    pass
```

**Verbatim snippet - `misora.py:16015-16018`\:**

```python
                messagebox.showerror(
                    "Undo/Redo Error",
                    f"Failed applying bulk file changes:\n{ex}\n\nOperation was safely rolled back."
                )
```

**Failure mechanism &amp; minimal verification probe**

There are two instances of the same underlying problem.

**Replace All\:** The bundle is saved to disk and added to `per_file_deltas`\. The application then tries to reload the saved bundle to refresh any open document cache. If this reload fails, the exception is logged, but the old `doc`, `env`, and `obj` references remain in `open_documents` and possibly `current_doc`\. The user still receives the bulk completion message.

**Bulk undo/redo rollback\:** The rollback restores the backup bytes, then attempts to reload the restored bundle into memory. If this reload fails, the exception is swallowed. The code subsequently reports that the operation was safely rolled back, even though the in-memory cache may still represent the state being undone.

In either case, disk and live document state can diverge. A later edit and save using the stale in-memory document could overwrite the disk version that was just successfully written or restored.

The existing plain-text bulk rollback test does not establish this bundle-cache failure case.

**Minimal verification probes\:**

1. Open a bundle, perform multi-file Replace All, allow the discovery and replacement loads to succeed, then inject an exception only during the subsequent cache-refresh load. Compare the disk document with `open_documents[path]["doc"]`\. Make a harmless edit and save to test whether the replacement is overwritten.
2. Construct a `BulkFileDelta` containing two open bundles. Allow the first application to succeed, force the second to fail, and then inject a `load_bundle_story()` exception during the first file's rollback cache reload. Compare restored disk bytes with `current_doc` and the corresponding `open_documents` entry. Attempt a subsequent save.

Neither probe was executed in this audit.

---

## $$SCAN-005$$ Main-window minimum width conflicts with the reported half-screen geometry

**Wave &amp; assessed severity\:** Wave 2 - P2. Reported UI clipping under a common snapped-window configuration; the source establishes a geometry constraint conflict, not the complete visual root cause.

**Evidence label\:** `SOURCE-OBSERVED + NEEDS-REPRO`

**Location\:**

- `misora.py:2115-2125` - `MisoraApp.__init__`
- `misora.py:9121-9128` - Save and Revert controls

**Verbatim snippet - `misora.py:2121-2123`\:**

```python
        self.title("Misora: Story Editor")
        self.geometry("1280x820")
        self.minsize(980, 620)
```

**Verbatim snippet - `misora.py:9121-9123` and `9126-9128`\:**

```python
        self.ico_revert = self.get_icon("revert", (15, 15))
        self.btn_revert = ttk.Button(action_bar, text=" Revert Box", image=self.ico_revert, compound="left", style="TButton", command=self.on_revert_box)
        self.btn_revert.pack(side="right", padx=4)
```

```python
        self.ico_save = self.get_icon("save", (15, 15))
        self.btn_save = ttk.Button(action_bar, text=" Save File / Patch Bundle (Ctrl+Shift+S)", image=self.ico_save, compound="left", style="Pink.TButton", command=self.on_save)
        self.btn_save.pack(side="right", padx=4)
```

**Failure mechanism &amp; minimal verification probe**

The reported half-screen width is approximately 960 pixels on a 1920-pixel-wide display. The application declares a minimum width of 980 pixels.

That 20-pixel mismatch is a concrete constraint conflict. Depending on the Windows window manager's handling of the minimum-size hint, a snapped window may be wider than its allocated half-screen area or may not fit the intended geometry. The right-packed Save/Revert controls are plausible affected controls, but source inspection alone does not establish that this is the complete cause of their reported clipping.

**Minimal probe\:** On Windows 11 at 1920×1080, test 100% and 125% DPI. Snap the application to half-screen and record actual window width, `winfo_width()`, and the Save/Revert buttons' right edges relative to the client area. Compare the observed geometry to the 980-pixel minimum before making any change.

---

## $$SCAN-006$$ Three core helper methods have no in-repository callers

**Wave &amp; assessed severity\:** Wave 3 - P3. Conservative dead-code finding. No present runtime failure established.

**Evidence label\:** `VERIFIED-UNREFERENCED`

**Location\:**

- `core/xuat_cleanup.py:110-111` - `CleanupAnalysis.selected_candidates`
- `core/font_manager.py:223-229` - `FontManager.resolve_font_family`
- `core/xunity_sync.py:188-190` - `XUnitySyncManager.clear_jp_keys`

**Verbatim snippets\:**

`core/xuat_cleanup.py:110-111`

```python
    def selected_candidates(self) -> List[CleanupCandidate]:
        return [c for c in self.candidates if c.selected]
```

`core/font_manager.py:223-229`

```python
    def resolve_font_family(
        self,
        selection: Optional[str],
        available_families: Optional[Iterable[str]] = None,
    ) -> str:
        fam, _ = self.resolve_font_parts(selection, available_families=available_families)
        return fam
```

`core/xunity_sync.py:188-190`

```python
    def clear_jp_keys(self) -> None:
        """Clear cached Japanese source keys."""
        self.jp_source_cache.clear()
```

**Failure mechanism &amp; minimal verification probe**

No internal production caller or test caller was found for these three methods in the pinned repository. They are not demonstrated runtime bugs; they are unreferenced helper methods and possible maintenance debt.

The font method is a thin wrapper around the used `resolve_font_parts()`\. The cleanup method returns a simple filtered list. The XUAT method clears the cache, but the current internal lifecycle uses other cache registration/unregistration paths.

**Minimal probe\:** Cross-reference each exact symbol name across all production source and tests, including `getattr`, `hasattr`, callback registration and string-based dispatch. The repository-wide symbol search and test-source name scan found no caller. Check downstream consumers before considering removal; external API usage is outside this verification boundary.

---

## $$SCAN-007$$ Six Misora UI helpers have no current call or callback path

**Wave &amp; assessed severity\:** Wave 3 - P3. Private, apparently stale helpers. No current user-visible failure established.

**Evidence label\:** `VERIFIED-UNREFERENCED`

**Location\:**

| Symbol | Location |
|--------|--------|
| `MisoraApp._copy_single_card_dialogue` | `misora.py:10632-10638` |
| `MisoraApp._card_shortcut_wrap` | `misora.py:10640-10650` |
| `MisoraApp._on_cont_mousewheel` | `misora.py:10681-10687` |
| `MisoraApp._resize_cont_canvas` | `misora.py:10689-10696` |
| `ImportFromXUATDialog._build_section_header` | `misora.py:20768-20780` |
| `ImportFromXUATDialog._select_candidate` | `misora.py:21424-21426` |

**Verbatim snippets\:**

`misora.py:10632-10634`

```python
    def _copy_single_card_dialogue(self, box_idx: int) -> None:
        """Copy dialogue from a single Box Card to clipboard."""
        if self.current_doc and 0 <= box_idx < len(self.current_doc.boxes):
```

`misora.py:10640-10642`

```python
    def _card_shortcut_wrap(self, w: tk.Text, open_t: str, close_t: str) -> None:
        """Wrap selected text in card editor with NGUI tags."""
        try:
```

`misora.py:10681-10683`

```python
    def _on_cont_mousewheel(self, event) -> str:
        """Scroll continuous stream canvas smoothly and prevent child widgets from eating the scroll event."""
        if hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
```

`misora.py:10689-10691`

```python
    def _resize_cont_canvas(self, width: int) -> None:
        """Debounced canvas window resize to eliminate sash-drag stutter."""
        self._cont_resize_job = None
```

`misora.py:20768-20770`

```python
    def _build_section_header(self, title: str, t: dict) -> tk.Frame:
        hdr = tk.Frame(self.rows_frame, bg=t["bg_dark"], padx=8, pady=4)
        hdr.pack(fill="x", padx=4, pady=(6, 2))
```

`misora.py:21424-21426`

```python
    def _select_candidate(self, row_idx: int, cand_idx: int) -> None:
        self._select_section_candidate(self._rows, row_idx, cand_idx)
```

**Failure mechanism &amp; minimal verification probe**

No caller or registered Tk callback was found for these methods in the pinned production source or the 66 Python test files. No `command=`, `.bind`, `.after`, `.protocol`, `getattr`, or `hasattr` dispatch referencing these exact method names was found.

They therefore appear to be leftover helpers from previous card and import-dialog implementations. Their presence is harmless at runtime if they remain unreferenced, but they can mislead future maintenance by suggesting a UI operation is still implemented through these methods.

**Minimal probe\:** Search each exact identifier in the full repository and check callback declarations and test usage. That static cross-reference was performed. A final deletion decision would still require an explicit compatibility review; this audit does not authorize removal.

---

## $$SCAN-008$$ Compatibility and duck-typed methods remain unverified dead candidates

**Wave &amp; assessed severity\:** Wave 3 - P3. No present failure established; deleting these methods could break compatibility paths outside the repository.

**Evidence label\:** `UNVERIFIED-DEAD`

**Location\:**

- `misora.py:1626-1630` - `_ReplaceRowProxy.winfo_viewable` / `winfo_manager`
- `misora.py:12514-12516` - `MisoraApp._nearest_continuous_box_to_index`
- `misora.py:16906-16908` - `MisoraApp.on_open_bepinex_folder`

**Verbatim snippets\:**

`misora.py:1626-1630`

```python
    def winfo_viewable(self) -> bool:
        return bool(getattr(self.app, "_replace_row_visible", False))

    def winfo_manager(self) -> str:
        return "grid" if getattr(self.app, "_replace_row_visible", False) else ""
```

`misora.py:12514-12516`

```python
    def _nearest_continuous_box_to_index(self, tk_index: str) -> int:
        """Return active box index (compatibility shim)."""
        return self.current_box_idx
```

`misora.py:16906-16908`

```python
    def on_open_bepinex_folder(self) -> None:
        """Backward-compatible alias for on_open_project_folder."""
        self.on_open_project_folder()
```

**Failure mechanism &amp; minimal verification probe**

No internal caller was identified. However\:

- `winfo_viewable()` is a widget-proxy compatibility surface. A plain name-reference scan is not enough to rule out duck-typed use.
- `_nearest_continuous_box_to_index()` explicitly calls itself a compatibility shim.
- `on_open_bepinex_folder()` explicitly calls itself a backward-compatible alias.

These methods may be retained for callers not represented in the current repository, so absence of local references does not establish that removal is safe.

**Minimal probe\:** Exercise the proxy through the code paths that consume `_ReplaceRowProxy` as a widget, and inspect downstream scripts or integrations for calls to the alias and compatibility shim. No external-consumer inventory was available.

---

## $$SCAN-009$$ Obsolete All Script preview generators remain exported from the assets package

**Wave &amp; assessed severity\:** Wave 3 - P3. Harmless if unused internally, but potentially misleading public API surface.

**Evidence label\:** `UNVERIFIED-DEAD`

**Location\:**

- `assets/preview_frames.py:200-205` - `get_all_script_card_top_image`
- `assets/preview_frames.py:240-245` - `get_all_script_card_bottom_image`
- `assets/preview_frames.py:280-285` - `get_all_script_dotted_rule_image`
- `assets/preview_frames.py:310-315` - `get_voice_badge_image`
- `assets/preview_frames.py:390-392` - `clear_preview_cache`
- `assets/__init__.py:4-28` - package imports and `__all__` exports

**Verbatim snippets\:**

`assets/preview_frames.py:200-201`

```python
def get_all_script_card_top_image(
    width: int,
```

`assets/preview_frames.py:240-241`

```python
def get_all_script_card_bottom_image(
    width: int,
```

`assets/preview_frames.py:280-281`

```python
def get_all_script_dotted_rule_image(
    width: int,
```

`assets/preview_frames.py:310-311`

```python
def get_voice_badge_image(
    size: int = 20,
```

`assets/preview_frames.py:390-392`

```python
def clear_preview_cache() -> None:
    """Clear all cached preview PhotoImage references."""
    _PREVIEW_CACHE.clear()
```

**Failure mechanism &amp; minimal verification probe**

These five public module-level functions have no current application caller in the inspected source. The four image generators correspond to All Script presentation elements that are no longer called by the current card renderer.

However, `assets/__init__.py` still imports these symbols and includes them in `__all__`\. They remain package exports, so external callers are possible. Their lack of internal callers does not establish that they are safe to remove.

The distinction matters for `clear_icon_cache()` as well: unlike `clear_preview_cache()`, it is referenced by `tests/test_s8b2_memory_guards.py` and should not be classified as unused.

**Minimal probe\:** Search downstream consumers for imports from `assets` and `assets.preview_frames`, and check whether any external tooling depends on these exported names. That consumer check was not available here. Do not remove the exports based on repository-local references alone.

**Public top-level function sweep\:** The checked `misora.py` and core modules yielded no zero-reference public top-level functions among the scanned non-private `def` declarations. The two public module-level functions in `core/xunity_sync.py` also have callers. The five `assets.preview_frames` functions above are the additional exported, internally unreferenced candidates.

---

## Wave 2 review notes - other requested checks

**Remaining `winfo_ismapped()` calls**

All five pinned-source occurrences were checked\:

| Location | Use | Assessment |
|--------|--------|--------|
| `misora.py:10778` | Dialogue Select Box checkbox visibility | No T-01-class defect established |
| `misora.py:13756` | Dialogue ruler alignment | Mapping check is only used to calculate the text-origin offset |
| `misora.py:13767` | First visible All Script text widget | Falls back when none is mapped |
| `misora.py:13770` | All Script ruler alignment | Mapping check is only used for offset calculation |
| `misora.py:23597` | MTL composition frame packing | No duplicate-widget or visibility failure established |

No new T-01-class defect is supported by these five sites.

**T-08a - startup geometry**

The relevant source path was traced\:

- `sanitize_window_geometry()` at `misora.py:734-759`
- Saved geometry application at `misora.py:2417-2425`
- `_deferred_restore()` at `misora.py:2455-2515`

The geometry sanitizer clamps against `winfo_screenwidth()` / `winfo_screenheight()`\. This is a source-observed mitigation, but it does not establish correct placement across every monitor/work-area configuration. The reported main-window off-screen startup issue remains an open reproduction item; I did not establish its complete root cause.

**MTL worker stale-result handling**

The MTL threading tests include cases for document switching, source text edits, UID-based target re-resolution after insertion, and translator-assistant navigation. Those safeguards are distinct from the XUAT cleanup dialog teardown risk above. I found no additional source-observed MTL stale-result defect in the inspected paths.

**T-12**

The synchronous XUAT `batch_sync()` call remains the accepted S11b2 Option A waiver. No new P1 issue is reported.

---

## Compact deduplicated summary

| ID | Wave | Severity | Evidence label | Finding |
|--------|--------|--------|--------|--------|
| SCAN-001 | 2 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | All Script previous active index captured after navigation mutation |
| SCAN-002 | 0 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | Cleanup dialog scan can survive parent teardown |
| SCAN-003 | 1 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | Multi-file Replace All hides discovery and per-file failures |
| SCAN-004 | 1 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | Post-mutation bundle cache reload failures leave stale in-memory state |
| SCAN-005 | 2 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | 980px minimum width conflicts with reported 960px snap target |
| SCAN-006 | 3 | P3 | VERIFIED-UNREFERENCED | Three core helper methods have no in-repository callers |
| SCAN-007 | 3 | P3 | VERIFIED-UNREFERENCED | Six private Misora UI helper methods have no call/dispatch path |
| SCAN-008 | 3 | P3 | UNVERIFIED-DEAD | Three compatibility/duck-typed methods lack local callers |
| SCAN-009 | 3 | P3 | UNVERIFIED-DEAD | Five obsolete preview helpers remain exported |

No new P1 defect was established. The highest risk areas from this read-only pass are the cleanup worker teardown path and the two bulk-operation consistency/reporting paths.

---

## Verification Boundary

**Pinned source and context retrieved**

- `ImaterialC/Misora-Editor` at `8affb7c53b6af6047ace423c7e4d830a978eb644`; the full `misora.py` blob was retrieved and confirmed to contain 24,004 lines.
- Mandatory context files: `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md`, and `docs/architecture/MISORA_SYMBOL_INDEX.md`\.
- Reference reports: `audit_post_t04/00_AUDIT_SUMMARY.md`, `01_ast_static_report.md`, and `04_priority_watch_audit.md`\.
- `misora.py` targeted reads: `734-760`, `2112-2125`, `2417-2425`, `2455-2515`, `2585-2628`, `2630-2718`, `2720-2877`, `3028-3105`, `10632-10696`, `10765-10783`, `11940-12210`, `12447-12495`, `12514-12516`, `13369-13414`, `13751-13779`, `14174-14259`, `14329-14412`, `15237-15583`, `15647-16035`, `16260-16367`, `16906-16908`, `18133-18139`, `18473-18502`, `19119-19131`, `20768-20780`, `21424-21426`, `21515-21815`, `22001-22458`, `22815-22854`, `23059-23090`, `23586-23648`, and `23890-23931`\.
- Other targeted reads: `core/xunity_sync.py` \(full file retrieved); `core/xuat_cleanup.py:103-112`; `core/font_manager.py:218-238`; `assets/preview_frames.py:200-205, 240-245, 280-285, 310-315, 390-392`; `assets/__init__.py:4-28`\.
- Test evidence inspected: `tests/test_s8b2_memory_guards.py`, `tests/test_s8b3_encoding_detection.py`, relevant bulk rollback coverage in `tests/test_s5_bulk_replace_safety.py:225-275`, and relevant MTL threading and replacement-cache probes in `tests/test_p3_s11_mtl_threading.py` and `tests/test_p3_s09_replace_all_backups.py`\.
- The pinned tree contains 66 Python test files. The 12 listed dead-code candidate names were cross-referenced against those test files and the relevant production source; this was a static reference scan, not semantic review of every test.

**Not fully inspected or independently verified**

- `core/bundle_io.py`\: not reread in this pass; its atomic-write safeguards remain accepted from the already-completed baseline audit.
- `core/font_manager.py` beyond `218-238`, and `core/xuat_cleanup.py` beyond the targeted candidate method and caller path, were not semantically audited line by line.
- The complete test suite, UnityPy binary AST edge cases, and all XUAT combinations (BOM, CRLF/LF, duplicate keys, empty values, Japanese Unicode) were not executed.
- T-03, T-08a, and T-08b were not reproduced in a live Windows GUI. No Tk teardown stress test or failure-injection probe was run.
- `ruff` and `vulture` were not run. No test command was executed, so this report makes no new PASS/FAIL claims.
- The Dropbox mirror was not independently inspected. Although the connection was reported as successful, no Dropbox file-browsing or file-reading operation was exposed in the active audit tool surface. This report therefore establishes the GitHub commit baseline only and does not claim byte parity with the Dropbox copy.
- No `docs/archive/` file was intentionally fetched or opened. A repository code-search response incidentally surfaced brief archived text-match excerpts; those excerpts were not used as audit evidence.

**Verification status\:** Read-only source audit completed. No source, test, configuration, version, index, or release files were modified.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)