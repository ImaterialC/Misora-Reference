**Created:** 11/29/2026 3:06:15  
**Updated:** 11/29/2026 3:06:15  
**Exported:** 11/29/2026 3:16:22  

## Gemini:

# Misora: Story Editor (`v1.4.15`) — Post-T-04 Read-Only Stabilization, Bug & Dead-Code Audit

- **Audit Baseline:** `ImaterialC/Misora-Editor` (`main` @ **`8affb7c53b6af6047ace423c7e4d830a978eb644`**), product version **`1.4.15`**.
- **Mode:** Strictly **READ-ONLY** stabilization, bug, and dead-code audit (no edits, no new features, no UI redesigns).
- **Already-Verified Exclusions Honored:** `F-GPT-03` per-document Save/Discard/Cancel & abort-on-cancel/fail (`_on_app_exit`, `close_file`, `close_all_files`), `core/bundle_io.py` 7-gate atomic save & `_save_lock` re-entry guard, and `T-12` synchronous XUAT `batch_sync` (~2.899s S11b2 Option A waiver) are not re-reported as new P1 bugs.

---

## Wave 0 — Test Infrastructure & Tk Teardown (`Tcl_AsyncDelete`)

### `[SCAN-001] Tk Variables and Background Workers Not Explicitly Cleared/Joined on Destroy`
- **Wave & Assessed Severity:** **Wave 0 — P1 for monolithic test runner / P2 for app shutdown.** High likelihood during repeated `MisoraApp()` instantiation/teardown in a single Python process (`unittest discover`), causing `Variable.__del__` / `Tcl_AsyncDelete` aborts; low likelihood of corrupting user story data during normal single-session exit, and recoverable by splitting test runs or avoiding cross-test root churn.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:2115-2485` (`MisoraApp.__init__`), `misora.py:2630-2877` (`MisoraApp._on_root_destroy`, `MisoraApp.destroy`), `misora.py:18473-18501` (`MisoraApp._on_mtl_all_script_translate_all`)
- **Verbatim Snippet:**
`​`​`python
def destroy(self) -> None:
    self._destroyed = True
    self.search_cancel_flag = True
    # ... cancels after jobs, XUAT index thread (1s timeout), dialogs, envs, caches ...
    try:
        super().destroy()
    finally:
        if hasattr(self, "logger") and self.logger:
            self.logger.close()
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `MisoraApp` creates 80+ `tk.Variable` instances (`StringVar`, `BooleanVar`, `IntVar`, `DoubleVar`) with `master=self` (or child `Toplevel`s), and `_on_mtl_all_script_translate_all` spawns a `ThreadPoolExecutor` (`_mtl_all_executor`) and a daemon `"MisoraMTLDispatcher"` thread closing over `self`. Neither `_on_root_destroy()` nor `destroy()` clears `tk.Variable` attribute references prior to `super().destroy()`, nor joins active worker threads other than `_xuat_index_thread` (1.0s). When Python's cyclic GC collects a prior `MisoraApp` after the Tk interpreter is torn down, `Variable.__del__` can invoke Tcl commands against a dead interpreter (`RuntimeError` / `Tcl_AsyncDelete`).
  - *Probe:* Run monolithic `python -m unittest discover -s tests -v` in a single process across `MisoraApp`-instantiating suites (`test_s8b2_memory_guards`, `test_s8b3_encoding_detection`, `test_v15_s07_xuat_cleanup_archive`) and observe `Variable.__del__` / `Tcl_AsyncDelete` abort vs. isolated per-module runs.

---

## Wave 1 — Data Integrity, Silent Error Swallowing, UnityPy & XUAT Edge Cases

### `[SCAN-002] Multi-File Replace All Silently Swallows Per-File Load/Decode Exceptions`
- **Wave & Assessed Severity:** **Wave 1 — P2.** Medium likelihood when scanning mixed/corrupt `.unity3d`/`.asset`/`.txt` trees in Project/Folder scope; can silently omit a matching file without error notice or skipped-file reporting, recoverable only by manually inspecting logs/files and re-running.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:15389-15421` (`MisoraApp.on_replace_all`)
- **Verbatim Snippet:**
`​`​`python
for cf in candidate_files:
    try:
        if cf.suffix.lower() in (".unity3d", ".asset"):
            bundle_env = None
            try:
                b_doc, bundle_env, _, _ = load_bundle_story(cf)
`​`​`
`​`​`python
    except Exception:
        pass
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** During multi-file candidate discovery in `on_replace_all`, any exception raised by `load_bundle_story(cf)`, `read_text_file_strictly(cf)`, or `matcher(...)` is caught by `except Exception: pass` with no log entry, warning, or skipped-file counter. If a file containing the search query fails to parse/decode, it is silently excluded from `matching_files` and the final completion dialog reports success across the remaining files as if complete.
  - *Probe:* Provide two `.txt` files under a target folder where both match `find_text`, raise `UnicodeDecodeError` / `OSError` on the first file during `read_text_file_strictly`, and verify `on_replace_all` replaces the second file without logging or reporting the skipped first file.

### `[SCAN-003] BulkFileDelta Undo/Redo Silently Falls Back to Plain Text When `from_v2_text` Fails`
- **Wave & Assessed Severity:** **Wave 1 — P2.** Low-to-medium likelihood during Undo/Redo of a multi-file `BulkFileDelta` touching an open `#!priconne-story` v2 document whose `entry["doc"]` is non-None; can leave `entry["doc"]` / `self.current_doc` out of sync with `plain_text` if `from_v2_text` raises, recoverable by reloading from disk (`F5`).
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:15960-15975` (`MisoraApp._apply_delta`)
- **Verbatim Snippet:**
`​`​`python
if open_k and open_k in self.open_documents:
    entry = self.open_documents[open_k]
    if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
        try:
            v2_doc = StoryDocument.from_v2_text(text_to_set)
`​`​`
`​`​`python
        except Exception:
            pass
    entry["plain_text"] = text_to_set
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** When `text_to_set` begins with `#!priconne-story` and `entry.get("doc")` exists, an exception inside `StoryDocument.from_v2_text(text_to_set)` is swallowed by `except Exception: pass` and execution falls through to store `text_to_set` in `plain_text` while leaving the existing `StoryDocument` (`doc`) un-rebuilt.
  - *Probe:* Open a `.txt` v2 story file, record/trigger a `BulkFileDelta` undo/redo with malformed v2 header/body content where `StoryDocument.from_v2_text` raises, and verify no exception or warning is surfaced while `entry["doc"]` remains stale.

### `[SCAN-004] Checkpoint Recording & Mixed-EOL XUAT Normalization Edge Cases`
- **Wave & Assessed Severity:** **Wave 1 — P3.** Low-to-medium reachability: `_record_saved_checkpoint` swallows hashing/serialization exceptions (`except Exception: pass`), meaning if checkpoint creation fails, `_evaluate_checkpoints_for_op` will not clear `is_dirty` when undoing back to saved content; additionally, `XUnitySyncManager.batch_sync` writes via `encode_with_metadata(..., newline=snap.newline)`, which normalizes any mixed `\r\n` / `\n` lines in a matched XUAT file to a single line-ending style on save. Both are recoverable (re-save or inspect disk).
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:10963-10980` (`MisoraApp._record_saved_checkpoint`), `core/xunity_sync.py:570-590` (`XUnitySyncManager.batch_sync`)
- **Verbatim Snippet:**
`​`​`python
try:
    if doc is not None:
        content = doc.to_v2_text()
    else:
        content = plain_text
    self._saved_state_checkpoints[key] = hashlib.sha256(
        content.encode("utf-8", errors="replace")
    ).hexdigest()
except Exception:
    pass
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** If `doc.to_v2_text()` raises during `_record_saved_checkpoint`, no saved checkpoint hash is recorded for `key`, so subsequent undo/redo operations skip clearing dirty state in `_evaluate_checkpoints_for_op`. In XUAT files containing mixed `\r\n` and `\n` line breaks, `batch_sync` re-encodes the joined lines using a single `snap.newline`.
  - *Probe:* Mock `doc.to_v2_text` to raise during `_record_saved_checkpoint`, perform an edit and undo, and verify `is_dirty` is not cleared; separately run `batch_sync` on a XUAT file with mixed `\r\n` and `\n` lines and inspect output line endings.

---

## Wave 2 — UI & Lifecycle Bugs

### `[SCAN-005] All Script Navigation Mutates `current_box_idx` Before `_focus_continuous_box` & `_set_as_active_card` Only Unhighlights Single `old_idx` (`T-03`)`
- **Wave & Assessed Severity:** **Wave 2 — P1/P2 (matching `OPEN_ISSUES.md` `T-03`).** High reachability whenever navigating boxes in All Script view via `on_next_box` / `on_prev_box` / `_navigate_pinned_speaker` / `_on_toggle_card_lock` / `_commit_speaker_edit`; causes stale `highlight_bg` purple styling to remain on previously visited cards without mutating `_selected_boxes`; recoverable by toggling views or re-rendering.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO` (`T-03` confirmed in `OPEN_ISSUES.md`)
- **Location:** `misora.py:12087-12101` (`MisoraApp._set_as_active_card`), `misora.py:12458-12486` (`MisoraApp._focus_continuous_box`), `misora.py:13388-13415` (`MisoraApp.on_prev_box`, `MisoraApp.on_next_box`)
- **Verbatim Snippet:**
`​`​`python
if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
    self.current_box_idx += 1
    if self.var_continuous_view.get():
        self._focus_continuous_box(self.current_box_idx, move_cursor=True)
`​`​`
`​`​`python
total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
if box_idx == -1:
    self.is_box0_active = True
    target_idx = -1
else:
    self.is_box0_active = False
    self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `on_next_box()`, `on_prev_box()`, and `_navigate_pinned_speaker()` update `self.current_box_idx` **before** calling `self._focus_continuous_box(self.current_box_idx, ...)`. Inside `_focus_continuous_box`, `old_idx` is read from `self.current_box_idx` *after* that mutation, making `old_idx == target_idx`. Consequently, `_set_as_active_card(old_idx, target_idx)` skips the `old_idx != new_idx` unhighlight branch for the card just left, and `_commit_speaker_edit()` calls `_set_as_active_card(None, idx)` with `old_idx=None`. Meanwhile `_selected_boxes` stays empty.
  - *Probe:* Open a multi-box document in All Script view with Select Box and Pin off, invoke `on_next_box()` across boxes 0 -> 1 -> 2, and inspect the visual state / `highlight_bg` of box 0 and box 1 cards.

### `[SCAN-006] Remaining `winfo_ismapped()` Visibility/Geometry Gates Under Withdrawn or Unmapped Parents`
- **Wave & Assessed Severity:** **Wave 2 — P3.** Low-to-medium reachability when windows or parent containers are withdrawn/unmapped during startup, hidden tabs, or offscreen dialogs; recoverable once parent widgets are mapped/shown.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:10778` (`_update_dialogue_select_box_ui`), `misora.py:13756-13772` (`_redraw_pixel_rulers`), `misora.py:23597` (`TranslatorAssistantDialog`)
- **Verbatim Snippet:**
`​`​`python
if not self.cb_dialogue_select.winfo_ismapped():
    if hasattr(self, "lbl_gd_title") and self.lbl_gd_title.winfo_exists():
        self.cb_dialogue_select.pack(side="left", padx=(10, 0), after=self.lbl_gd_title)
`​`​`
`​`​`python
if self.txt_dialogue.winfo_ismapped() and self.ruler_clean.winfo_ismapped():
    x0_clean = (self.txt_dialogue.winfo_rootx() - self.ruler_clean.winfo_rootx()) + int(self.txt_dialogue.cget("bd") or 1) + int(self.txt_dialogue.cget("padx") or 10)
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `winfo_ismapped()` returns `0` whenever the widget or any ancestor `Toplevel` is withdrawn (`super().withdraw()`) or not yet mapped, regardless of `winfo_manager()` (`"pack"` / `"grid"`). In `_redraw_pixel_rulers`, unmapped state causes `x0_clean` / `x0_cont` to fall back to approximate pixel offsets rather than live `winfo_rootx()` delta; in `TranslatorAssistantDialog` (`L23597`), `winfo_ismapped()` on `comp_frame` reflects map/ancestor visibility rather than pack/grid manager state.
  - *Probe:* Withdraw `MisoraApp` or open a dialog while parent is withdrawn and check `winfo_ismapped()` vs. `winfo_manager()` on `cb_dialogue_select`, `txt_dialogue`, `ruler_clean`, `ruler_cont`, and `comp_frame`.

### `[SCAN-007] Window Geometry Clamping & ~960px Snap-Half Action-Bar Clipping (`T-08a` / `T-08b`)`
- **Wave & Assessed Severity:** **Wave 2 — P2.** Medium reachability on Windows 1920px half-screen snap (`~960px` width) or multi-monitor setups; does not corrupt saved documents, and recoverable by resizing or un-snapping the window.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:735-760` (`sanitize_window_geometry`), `misora.py:2121-2124` (`MisoraApp.__init__`), `misora.py:2420-2435` (`_deferred_restore`), `misora.py:9110-9130` (`_build_status_bar`)
- **Verbatim Snippet:**
`​`​`python
self.title("Misora: Story Editor")
self.geometry("1280x820")
self.minsize(980, 620)
`​`​`
`​`​`python
if screen_w > 0:
    if x + 120 > screen_w or x < 0:
        x = max(0, min(x, max(0, screen_w - w)))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** First, `self.minsize(980, 620)` sets a 980px width floor, exceeding a `960px` half-screen snap on a 1920px display, while `action_bar` packs `cb_sync_xuat`, `btn_revert`, and `btn_save` (`"Save File / Patch Bundle (Ctrl+Shift+S)"`) on `side="right"` without responsive overflow handling (`T-08b`). Second, `sanitize_window_geometry` clamps negative `x`/`y` coordinates to `>= 0` using `(screen_w, screen_h)` rather than monitor work-area bounds, which can pull multi-monitor negative-coordinate windows onto the primary screen during `_deferred_restore()` (`T-08a`).
  - *Probe:* Configure `_saved_geometry` with negative `x` (e.g., `-800x800+100+100`) and run `sanitize_window_geometry` / `MisoraApp` init; separately resize/snap main window width to `<= 960px` and inspect `action_bar` button visibility.

---

## Wave 3 — Dead Code Verification (Conservative Policy — Opsi b)

### `[SCAN-008] Production `UNVERIFIED-DEAD` Candidates & Public Top-Level Functions Audit`
- **Wave & Assessed Severity:** **Wave 3 — Informational / P4 (no runtime data corruption; retain under conservative policy unless verified safe to prune).** Low risk to leave in place; removing symbols without checking all dynamic bindings (`command=`, `.bind`, `.after`, `.protocol`, `getattr`, `hasattr`, duck-typing) and all `tests/**` files risks breaking tests or dynamic callers.
- **Evidence Label:** `UNVERIFIED-DEAD` (for symbols without direct static callers in inspected production code; `SOURCE-OBSERVED` where alias/wrapper behavior is directly observed)
- **Location:** `core/xuat_cleanup.py:110` (`CleanupAnalysis.selected_candidates`), `core/font_manager.py:223` (`FontManager.resolve_font_family`), `core/xunity_sync.py:188` (`XUnitySyncManager.clear_jp_keys`), `misora.py:1626` (`_ReplaceRowProxy.winfo_viewable`), `misora.py:10632` (`_copy_single_card_dialogue`), `misora.py:10640` (`_card_shortcut_wrap`), `misora.py:10681` (`_on_cont_mousewheel`), `misora.py:10689` (`_resize_cont_canvas`), `misora.py:12514` (`_nearest_continuous_box_to_index`), `misora.py:16906` (`on_open_bepinex_folder`), `misora.py:20768` (`ImportFromXUATDialog._build_section_header`), `misora.py:21424` (`ImportFromXUATDialog._select_candidate`)
- **Verbatim Snippet:**
`​`​`python
def on_open_bepinex_folder(self) -> None:
    """Backward-compatible alias for on_open_project_folder."""
    self.on_open_project_folder()
`​`​`
`​`​`python
def _nearest_continuous_box_to_index(self, tk_index: str) -> int:
    """Return active box index (compatibility shim)."""
    return self.current_box_idx
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** Each of these 12 methods had zero non-definition token/caller matches in the AST scan of `01_ast_static_report.md` §4. Some are backward-compatible shims/aliases (`_nearest_continuous_box_to_index`, `on_open_bepinex_folder`, `_select_candidate`, `winfo_viewable`) or legacy continuous-view helpers (`_on_cont_mousewheel`, `_resize_cont_canvas`, `_card_shortcut_wrap`, `_copy_single_card_dialogue`) that could still be invoked via `getattr`, `hasattr`, or unit tests not re-read in full here. Top-level functions in `misora.py` not starting with `_` (such as `sanitize_window_geometry`, `create_tooltip`, `wcag_relative_luminance`, `wcag_contrast_ratio`, `best_contrast_fg`, `init_process_dpi_awareness`, `write_atomic_utf8`, `make_collision_resistant_backup_path`, `compute_stable_lock_key`, `get_document_stable_locks`, `restore_stable_locks`, `safe_grab_release`) are either actively called in production/dialogs or referenced by feature/guard tests.
  - *Probe:* Search `tests/` and dynamic attribute lookups (`getattr`/`hasattr`) for each candidate symbol name before any cleanup ticket; never delete without full test + dynamic-reference verification.

---

## Deduplicated Summary Table

| ID | Wave / Severity | Evidence & Status |
|---|---|---|
| `[SCAN-001]` Tk vars & workers on destroy | Wave 0 · P1/P2 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-002]` Replace All silent scan skip | Wave 1 · P2 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-003]` `BulkFileDelta` silent `from_v2_text` fallthrough | Wave 1 · P2 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-004]` Checkpoint & mixed-EOL XUAT edges | Wave 1 · P3 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-005]` All Script (`T-03`) pre-focus index mutation | Wave 2 · P1/P2 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-006]` Remaining `winfo_ismapped()` gates | Wave 2 · P3 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-007]` Geometry clamp & ~960px snap (`T-08a`/`T-08b`) | Wave 2 · P2 | `SOURCE-OBSERVED + NEEDS-REPRO` |
| `[SCAN-008]` 12 dead-code candidates & top-level fns | Wave 3 · Info/P4 | `UNVERIFIED-DEAD` / `SOURCE-OBSERVED` |

---

## Verification Boundary

- **Inspected:** Audit reports in `audit_post_t04/` (`00_AUDIT_SUMMARY.md`, `01_ast_static_report.md`, `04_priority_watch_audit.md`), governance/state docs (`AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md`), `misora.py`, `core/xuat_cleanup.py`, `core/font_manager.py`, `core/xunity_sync.py`, `core/story_ast.py`, and `core/undo_journal.py` as available in the workspace/Drive source.
- **Not Read / Not Executed:** Live `git` / `unittest discover` execution in this environment; full line-by-line contents of every file in `core/` (`bundle_io.py`, `xuat_index.py`, `text_encoding.py`, `mtl_engine.py`, `search_engine.py`, `script_codec.py`, `workspace.py`), `assets/`, all files under `tests/`, and `docs/archive/`.

Powered by Gemini Exporter (https://www.ai-chat-exporter.com)
