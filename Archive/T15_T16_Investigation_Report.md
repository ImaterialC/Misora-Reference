# Misora `T-15` & `T-16` Strict Read-Only Investigation Report

**Date:** 2026-12-03  
**Target Repo:** `D:\Misora-Editor` (strict read-only; zero edits, zero `.pyc` changes)  
**Baseline:** `main` @ `c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b` (code `v1.4.15.17` @ `84da761c` / `6a8db273`, `__version__ = "1.4.15.17"`)  
**Preflight Tree:** clean (`git status --short --untracked-files=all` empty), `pre_pyc_count = 125`

---

## 1. Preflight & Key Symbol Anchors (`c15b2b65`)

| Area | File | Symbol / Anchor | Line(s) |
|---|---|---|---|
| Clipboard helpers | `misora.py` | `MisoraApp.safe_clipboard_get`, `MisoraApp.safe_clipboard_set` | `2663–2687` |
| Box 0 UI & bindings | `misora.py` | `entry_box0_title`, `entry_box0_subtitle`, `txt_box0_summary` | `6647–6747` |
| Active text & shortcuts | `misora.py` | `_get_active_text_widget`, `_on_misora_shortcut`, `_handle_editor_csif_paste` | `9324–9344`, `9371–9495`, `9638–9654` |
| File switch & view sync | `misora.py` | `_flush_active_widget`, `open_file`, `_update_views`, `_save_active_document_state` | `9739–9783`, `9834–10105`, `10132–10322`, `15349–15387` |
| Copy / Select / Paste | `misora.py` | `on_copy_script`, `_on_select_all_boxes`, `on_select_whole_story`, `on_box_copy`, `on_box_paste`, `_on_card_paste_caret`, `_show_paste_preview_and_apply`, `on_paste_cross_box` | `11071–11084`, `11146–11157`, `11237–11256`, `11593–11625`, `11864–12110`, `12111–12254`, `20794–21140`, `21142–21155` |
| Edit commit & Box 0 | `misora.py` | `_commit_widget_edit`, `_on_box0_metadata_edited` | `13811–13917`, `14018–14055` |
| Save & XUAT sync | `misora.py` | `_build_xuat_batch_targets`, `_sync_modified_boxes_to_xuat`, `on_save`, `_save_document_entry` | `14515–14588`, `14612–14700`, `15135–15347`, `15405–15536` |
| XUAT sync engine | `core/xunity_sync.py` | `XUnitySyncManager.batch_sync` | `433–754` |
| XUAT cleanup classifier | `core/xuat_cleanup.py` | `MIN_UNIQUE_RIGHT_SIDE_CHARS = 6`, `classify_cleanup_candidates` | `52`, `443–678` (`661–662`) |

**Git delta check (`v1.4.15.11` @ `fd1d34d` → `HEAD` @ `c15b2b65`):**  
`STAB-W1-09` (`ae6f04b`, `v1.4.15.12`) added `_box_clipboard_jp_keys` and JP-key provenance guards in `open_file()` / `on_box_copy()` / `on_box_paste()`, and `STAB-W1-10..W2-03` touched batch translate, bundle fingerprints, All Script card highlight, geometry, and narrow reachability. None of `safe_clipboard_set`, `_get_active_text_widget`, `_commit_widget_edit`, `_on_box0_metadata_edited`, `_update_views` Box 0 hiding, or `_selected_boxes` lifecycle across `open_file` changed since `v1.4.15.11`.

---

## 2. Investigation A — `T-15` (P1): External Copy/Paste & File Switch Metadata Corruption

### Verdict
- **Cross-file Box 0 metadata corruption (`Title`/`Subtitle`/`Summary` from File A overwriting File B on Copy/Commit):** **`CONFIRMED-ROOT-CAUSE`** (reproduced live on `v1.4.15.17`).
- **Cross-file `_selected_boxes` leak & silent `on_box_copy` / `safe_clipboard_set` clipboard retention of File A:** **`CONFIRMED-ROOT-CAUSE`** (reproduced live on `v1.4.15.17`).
- **Dialogue boxes from File A appearing inside File B without an explicit Paste action:** **`HYPOTHESIS / NEEDS-USER-CLARIFICATION`** — no background timer, `<FocusOut>` handler, or `open_file()` path copies dialogue boxes from File A into File B automatically. Dialogue boxes from File A only enter File B if a paste (`Ctrl+V` CSIF chooser → Insert/Replace, `Ctrl+Alt+V`, or `Ctrl+Shift+V`) ran while File A remained on OS clipboard / `self._box_clipboard` (or if the user observed Box 0 metadata corruption in File B + File A boxes still on the clipboard when pasting externally).

### Exact Root-Cause Call Chains & Code Snippets

#### Cause 1 — Stale Box 0 Widget Values + Retained Focus Overwrite File B's Metadata
1. While editing/viewing Box 0 in File A (`is_box0_active = True`, focus in `txt_box0_summary`), `var_box0_title`, `var_box0_subtitle`, and `txt_box0_summary` hold File A's metadata.
2. User switches to File B via `open_file(B)` (`misora.py:9834`), e.g., `Ctrl+O` / menu / `open_project`. `open_file()` sets `self.is_box0_active = False` (`9995` or `9984`) and calls `_update_views()` (`10091`).
3. When `self.is_box0_active` is `False`, `_update_views()` (`10248–10249`) only unpacks `panel_box0_metadata` — it **never clears/syncs** `var_box0_title`, `var_box0_subtitle`, or `txt_box0_summary`, and **never moves focus** away from `txt_box0_summary`:
```python
# misora.py:10248-10249
if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
    self.panel_box0_metadata.pack_forget()
```
4. `_get_active_text_widget()` (`9324–9328`) returns `self.focus_get()` whenever it is a `tk.Text`, ignoring whether that widget is packed/mapped or whether `is_box0_active` is `False`:
```python
# misora.py:9324-9328
def _get_active_text_widget(self) -> Optional[tk.Text]:
    focused = self.focus_get()
    if isinstance(focused, tk.Text):
        return focused
```
5. Calling `on_copy_script()` (`11077`) or `on_box_copy()` (`11598`) invokes `self._commit_widget_edit()`, which resolves `widget = self.txt_box0_summary`, hits `is_box0` (`13866–13878`), and runs `_on_box0_metadata_edited()` (`14018–14055`) against **File B's** `self.current_doc`, overwriting File B's metadata with File A's stale widget values and marking File B dirty. Any stray `<KeyRelease>` (`6662`, `6693`, `6740`) on those hidden Box 0 widgets also triggers `_on_box0_metadata_edited()` unconditionally.

#### Cause 2 — `_selected_boxes` & `_box_clipboard` Leak Across `open_file()`, Plus Silent Copy No-Op / Clipboard Failure
- `open_file()` (`9834–10105`) never clears `self._selected_boxes` (nor stores/restores it per open document).
- If File A had `{-1, 0..N_A-1}` selected, File B inherits that selection: if `N_A < N_B`, `on_box_copy()` (`11599–11600`) copies only a subset of File B; if `self._selected_boxes == {-1}` (only Box 0), `targets` filters to `[]` and `on_box_copy()` (`11600–11602`) silently returns without updating OS clipboard or `_box_clipboard`, leaving File A on both.
- `safe_clipboard_set()` (`2675–2687`) catches `tk.TclError`/`Exception` across 5 attempts and returns `None` silently without alerting the caller (`on_copy_script` / `on_box_copy` still display `"Copied ... to clipboard"` while the OS clipboard retains File A).
- In `on_box_paste()` (`11871–11885`), `self._box_clipboard` is not bound to a source document; if File A's CSIF remains on the OS clipboard (or matches `_box_clipboard_text`), pasting inserts/replaces File A's boxes into File B.

### Empirical Read-Only Probe Output (`py -3.12 -B -`)
Executed on `v1.4.15.17` with isolated temp `CONFIG_PATH`, mocked `messagebox`, two 2/3-box `StoryDocument` v2 files (`Title A`/`Sub A`/`Summary A` vs `Title B`/`Sub B`/`Summary B`), and clean `destroy()`:
```text
S1.1 File A copied: '@@!title\nTitle A\n@@!subtitle\nSub A\n@@!summary\nSummary A\n@@Yuuki\nFile A box 1\n@@Pecorine\nFile A box 2\n'
S1.2 After open_file(B): is_box0_active= False focus==txt_box0_summary: True doc_b meta BEFORE copy: {'title': 'Title B', 'subtitle': 'Sub B', 'summary': 'Summary B'}
S1.3 After on_copy_script() on File B: doc_b meta AFTER: {'title': 'Title A', 'subtitle': 'Sub A', 'summary': 'Summary A'} is_dirty: True
S2.1 After open_file(B), stale _selected_boxes: [-1, 0, 1]
S2.2 File B has 3 boxes, but on_box_copy copied boxes: ['File B box 1', 'File B box 2'] | Title B in clip?: False
S3 After on_box_copy() with _selected_boxes={-1}: clip still has File A?: True
S4 After _on_select_all_boxes(), -1 in _selected_boxes?: False
```
(A separate probe confirmed `safe_clipboard_set` succeeds when `app` is withdrawn as long as focus/Box 0 wasn't stale: `Withdrawn clip: 'NEW_TEXT_WHILE_WITHDRAWN'`.)

### Recommended Minimal Fix Direction (`T-15`)
1. In `open_file()` (and `_update_views()` when `not self.is_box0_active`): clear `self._selected_boxes` (or store/restore per-document in `open_documents`), reset `var_box0_title`/`var_box0_subtitle`/`txt_box0_summary` when hiding `panel_box0_metadata`, and move focus out of unpacked Box 0 widgets (e.g., to `txt_dialogue` or `self`).
2. Guard `_get_active_text_widget()`, `_commit_widget_edit()`, and `_on_box0_metadata_edited()` (plus Box 0 `<KeyRelease>` bindings) so hidden/unmapped Box 0 widgets (`not self.is_box0_active` or `not w.winfo_ismapped()`) can never commit into the wrong document.
3. Have `safe_clipboard_set()` return `bool` so `on_copy_script()` / `on_box_copy()` surface a clear error/toast instead of falsely reporting success when OS clipboard lock fails, and have `on_box_copy()` handle `_selected_boxes == {-1}` explicitly (copy metadata or warn instead of silent `return`).
4. Ask Project Lead to confirm which Copy command (`Ctrl+Shift+C` vs `Ctrl+Alt+C` vs toolbar) was used and whether a Paste (`Ctrl+V` / `Ctrl+Alt+V` / `Ctrl+Shift+V`) was triggered in File B.

---

## 3. Investigation B — `T-16` (P2): Spurious XUAT Low-Character-Count Info Popup on Save

### Verdict
- **`NOT-FOUND`** in `D:\Misora-Editor` at `c15b2b65` (`v1.4.15.17`) and at `fd1d34d` (`v1.4.15.11`).

### Audit Evidence across Save, XUAT, and All Dialog Call Sites
- **Save & XUAT Sync Path (`misora.py:15135–15347` `on_save`, `15405–15536` `_save_document_entry`, `14515–14588` `_build_xuat_batch_targets`, `14612–14700` `_sync_modified_boxes_to_xuat`, `core/xunity_sync.py:433–754` `XUnitySyncManager.batch_sync`):**
  - Zero character-count or minimum-length checks exist anywhere on the Save or XUAT sync paths.
  - The **only** XUAT-related popup during Save is `messagebox.askyesno("XUAT Translation Conflict", prompt_msg)` at `misora.py:14660`, triggered only when `batch_sync` (`core/xunity_sync.py:631–664`) detects multiple differing existing `old_value` translations across matched XUAT files (C1 conflict).
  - The only other XUAT feedback in `on_save()` is status-bar text at `misora.py:15320–15322`: `"(XUAT skipped {ineligible_count} box(es) without JP key)"`.
- **Exhaustive `messagebox` / `tk.Toplevel` / `show_toast` / `core/` grep:**
  - Every `messagebox.*`, `tk.Toplevel`, and `show_toast` call across `misora.py`, `core/*.py`, and `assets/*.py` was inspected; none emits a `"too few characters"` or low-character-count XUAT popup.
  - The sole low-character-count check in the repository is `MIN_UNIQUE_RIGHT_SIDE_CHARS = 6` (`core/xuat_cleanup.py:52`) inside `classify_cleanup_candidates()` (`core/xuat_cleanup.py:661–662`), which formats `f"short ({ns_len} < {MIN_UNIQUE_RIGHT_SIDE_CHARS} chars)"` as a `"Classification Reason"` table cell (`"Uncertain (short (N < 6 chars))"`) inside `XuatCleanupDialog` (`misora.py:24189–24760`), never a `messagebox` popup and never invoked by `on_save()`.

### Recommended Minimal Fix / Next Action (`T-16`)
- No code change warranted in `on_save()` / `xunity_sync.py`. Request a screenshot, exact verbatim popup title/body, or `misora_debug.log` excerpt from the Project Lead if observed again (to rule out an external tool/plugin popup or a misremembered dialog such as `"XUAT Translation Conflict"` or `XuatCleanupDialog`).

---

## 4. Exact Code Anchors for Next UX Items (`T-17`, `T-18`, `T-19`)

- **`T-19` (Select All includes Box 0 by default):** `_on_select_all_boxes` (`misora.py:11146–11157`), `btn_select_all_boxes` (`5841–5860`), `_update_select_all_boxes_ui` (`11120–11144`), and `on_select_whole_story` (`11237–11256`). Note `on_box_copy` (`11605`) already supports `-1 in self._selected_boxes`, while `on_box_paste` (`11997`) and `apply_auto_word_wrap` (`21558`) exclude/reject `-1`.
- **`T-17` & `T-18` (Pre-scan warning & 4-scope selector before Replace All):** `_build_search_bar` (`misora.py:5465–5480`, `self.scope_var` with `"project"`, `"folder"`, `"current"` radio buttons) and `on_replace_all` (`16584–17216`), where `"current"` operates only on `self.current_file_path` (`16612–16767`) while `"project"` / `"folder"` synchronously scan all `candidate_files` (`16822–16889`) before showing `Confirm Multi-File Replace All` (`16941`). Compare `on_start_search` (`15576–15584`), where `"current"` scans all `open_documents`.
