# STAB-W2-04 Implementation Plan (`v1.4.15.18` — Urgent P1 Fix for `T-15` & `T-16` Audit Record)

**Status:** `/plan` ONLY — ZERO edits made to `D:\Misora-Editor`  
**Target Internal Version:** `1.4.15.18` (4-part stabilization sequence on top of public release `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`)  
**Target Baseline:** `main` @ `c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b` (`v1.4.15.17` code @ `84da761c`)

---

## 1. Mandatory Read-Only Preflight (Verified Live)

- **Branch / HEAD:** `main` @ `c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b`
- **Working tree:** clean (`git status --short --untracked-files=all` = `''`)
- **`CREATE ONLY` check:** `Test-Path D:\Misora-Editor\tests\test_stab_w2_04_t15_cross_file_clipboard_meta.py -PathType Leaf` = `False`
- **`pre_pyc_count`:** `125`
- **Symbol index baseline:** `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check` → `0 CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **Unittest discovery count:** `638` (`unittest.TestLoader().discover('D:/Misora-Editor/tests').countTestCases()`)

### Commit-1 Existing Files Baseline (Byte Size, BOM, EOL Profile, SHA-256)

| File | Bytes | BOM | CRLF | LF-only | Bare CR | SHA-256 |
|---|---:|---|---:|---:|---:|---|
| `__init__.py` | `56` | `False` | `2` | `0` | `0` | `e262369d4afbeeccb91c27b51ce7b4113b14bae8865a105db4c08b7c69de9dc6` |
| `misora.py` | `1226260` | `False` | `26398` | `0` | `0` | `30d1c07530fadebafeb17c800e043d61e4e4c45225838625a73de23feb00ed1e` |
| `PROJECT_STATE.md` | `2060` | `False` | `23` | `0` | `0` | `c0c95693d642faa371c45aeaf71a26f583124b009e395c053efea7e3453b0e21` |
| `docs/project/ISSUES.md` | `10594` | `False` | `74` | `0` | `0` | `be52860548e20b674fa0b08327dc06e16d2b683a3e557ac1600f30f257877a52` |
| `CHANGELOG.md` | `190039` | `False` | `997` | `0` | `0` | `a5825d475b89c33c07b4d453259cd1bd2ef3341e5dce3bd3289b6e0e959fbe56` |

### Targeted Existing-Test Grep (`tests/*.py`)
Grepped `tests/` for `safe_clipboard_set|on_box_copy|on_copy_script|_selected_boxes|_on_box0_metadata_edited|txt_box0_summary|panel_box0_metadata|_get_active_text_widget` (`25` matched files):
- **Critical mock compatibility finding:** `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py:147` mocks `app.safe_clipboard_set = lambda text: setattr(app, "_clipboard_text", text)`, which returns `None` (falsy, NOT `False`). Therefore all callers of `safe_clipboard_set(...)` MUST check `if self.safe_clipboard_set(...) is False:` rather than `if not self.safe_clipboard_set(...):`.
- **Withdrawn-root Box 0 contract:** `tests/test_v15_s11d_import_ux_productivity.py:513-516` and `tests/test_p3_s08_search_roots_focus.py:364-370` set `app.is_box0_active = True`, call `app._update_views()`, and call `app._on_box0_metadata_edited()` under a withdrawn root where `panel_box0_metadata` is packed (`_is_widget_packed(...) == True`) even though `winfo_ismapped() == False`. Defensive guards MUST check `self._is_widget_packed(self.panel_box0_metadata)`, NOT `winfo_ismapped()`.
- **Selection contract:** `tests/test_p3_s15_selection_drawer_open.py`, `tests/test_v15_s09_core_fixes_54d.py`, `tests/test_v15_s11d_import_ux_productivity.py`, `tests/test_v15_s11e_polish_splash_menu_tooltips.py`, and `tests/test_stab_w2_01_t03_all_script_highlight.py` test `_selected_boxes` within a single active document; none expect `_selected_boxes` to leak across `open_file()`.

---

## 2. Scope Lock & Out-of-Scope Boundaries

- **Commit 1 Allowlist (EXACTLY 6 files):**
  1. `__init__.py` (`__version__ = "1.4.15.18"`)
  2. `misora.py` (`T-15` fixes only; preserve pure `CRLF`, `bare_CR == 0`)
  3. `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py` (`CREATE ONLY`, pure `CRLF`, 1 shared `MisoraApp(restore_session=False, show_splash=False)` root, `7` isolated tests)
  4. `PROJECT_STATE.md` (snapshot `v1.4.15.18`, base `c15b2b65`, `T-15` `CODE-FIXED / MANUAL-PENDING`, verification tally; `<= 15,360` bytes, pure `CRLF`)
  5. `docs/project/ISSUES.md` (`T-15` -> `CONFIRMED -> CODE-FIXED / MANUAL-PENDING (STAB-W2-04)` + `M-1..M-5`; `T-16` -> `NOT-FOUND` source-audit note keeping `NEEDS-REPRO`; pure `CRLF`)
  6. `CHANGELOG.md` (`[1.4.15.18]` entry; pure `CRLF`)
- **Step 2 (Post-Commit N-4, NO version bump):** `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py` + `--check`, committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
- **Strictly Out of Scope (Feature Freeze Lock):** `T-19` (Select All Box 0 default), `T-17`/`T-18` (Replace All scope/pre-scan), `T-08` (ribbon redesign), `T-16` speculative code changes, `DEF-10`, `Wave 3`, `AGENTS.md` (`DEC-01A` / `DEC-22`), `core/**`, `assets/**`, `tools/**`, and existing `tests/*.py`.

---

## 3. Technical Design (`T-15` Surgical Fix & `T-16` Disposition)

1. **Box 0 Widget & Focus Hygiene (`_clear_hidden_box0_widgets`, `open_file`, `_update_views`, `_reset_editor_to_empty_state`):**
   - Add `MisoraApp._clear_hidden_box0_widgets()` to clear `var_box0_title`, `var_box0_subtitle`, and `txt_box0_summary` (updating `_update_box0_char_counter()`), and if `self.focus_get()` is on `entry_box0_title`, `entry_box0_subtitle`, or `txt_box0_summary`, move focus safely to `txt_dialogue` (if editable and not All Script) or `self`.
   - Call `_clear_hidden_box0_widgets()` in `open_file()` when `not self.is_box0_active`, in `_update_views()` whenever hiding `panel_box0_metadata` (including `not self.current_doc`, `not self.current_doc.boxes`, and the Box 0 hide branch), and in `_reset_editor_to_empty_state()`.
   - Because `var_box0_title` and `var_box0_subtitle` have zero variable traces and `txt_box0_summary` only binds `<KeyRelease>`, clearing them produces zero re-entrant edit callbacks.
2. **Defensive Guards Against Inactive/Unpacked Box 0 Commits (`_get_active_text_widget`, `_commit_widget_edit`, `_on_box0_metadata_edited`, Box 0 `<KeyRelease>`):**
   - `_get_active_text_widget()`: compute `box0_visible = is_box0_active and not var_continuous_view.get() and (not hasattr(self, "panel_box0_metadata") or _is_widget_packed(self.panel_box0_metadata))`; never return `txt_box0_summary` when `not box0_visible`.
   - `_on_box0_metadata_edited()`, `_commit_widget_edit()` Box 0 branch, and `<KeyRelease>` bindings on `entry_box0_title` / `entry_box0_subtitle` / `txt_box0_summary`: immediately return `False` / no-op when `not is_box0_active`, `var_continuous_view.get()`, or `not _is_widget_packed(self.panel_box0_metadata)`.
3. **Per-Document `_selected_boxes` Persistence / Isolation (`_save_active_document_state`, `open_file`):**
   - Save `entry["selected_boxes"] = set(getattr(self, "_selected_boxes", set()))` in `_save_active_document_state()`.
   - In `open_file()`: on cache hit, restore `selected_boxes` clamped to `((i == -1 and has_meta) or (0 <= i < len(doc.boxes)))`; on fresh load, reset `self._selected_boxes = set()` and `staged_cache["selected_boxes"] = set()`. (`close_file()` switches to an open tab via `open_file()` or calls `_reset_editor_to_empty_state()` which already clears `_selected_boxes`.)
4. **Honest `safe_clipboard_set` Failure Reporting & `on_box_copy` `{-1}` Handling (`safe_clipboard_set`, `on_copy_script`, `on_box_copy`, `_on_mtl_globe_open`, `on_copy_ai_prompt`):**
   - `safe_clipboard_set(text: str) -> bool`: return `True` on success; log a `"Clipboard"` warning and return `False` after retry exhaustion.
   - All callers check `if self.safe_clipboard_set(...) is False:` (preserving `None`-returning mock compatibility in `test_stab_w1_09`). On `False`, `on_copy_script()`, `on_box_copy()`, and `on_copy_ai_prompt()` show an error toast/status and return without mutating `_box_clipboard` or claiming copy success.
   - `on_box_copy()`: when `targets` is empty and `-1 in sel_set and self.current_doc.has_metadata()`, serialize Box 0 metadata (`serialize(self.current_doc, scope="metadata", include_metadata=True)`), write via `safe_clipboard_set`, clear `self._box_clipboard = []` / `_box_clipboard_jp_keys = None`, and notify `"📋📦 Copied Box 0 metadata (CSIF)"` rather than silently returning with File A left on the OS clipboard. Otherwise show `"No dialogue boxes selected to copy"`.
5. **`T-16` Disposition:** ZERO code edits; document `NOT-FOUND` audit evidence in `docs/project/ISSUES.md` awaiting screenshot/log if observed again.

---

## 4. Explicit Unified Diffs & New Test Suite (Pre-Validated in `%TEMP%` Sandbox)

### 4.1 Code & Version Diff (`__init__.py` & `misora.py`)

```diff
diff --git a/__init__.py b/__init__.py
index b57b413..d157156 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.17"
+__version__ = "1.4.15.18"
diff --git a/misora.py b/misora.py
index 7fc8328..ae75124 100644
--- a/misora.py
+++ b/misora.py
@@ -2672,18 +2672,24 @@ class MisoraApp(tk.Tk):
                 break
         return ""
 
-    def safe_clipboard_set(self, text: str) -> None:
-        """Write text to clipboard with retry on TclError (AGENTS.md Rule 14)."""
+    def safe_clipboard_set(self, text: str) -> bool:
+        """Write text to clipboard with retry on TclError; return True on success, False on failure."""
+        last_exc: Optional[BaseException] = None
         for _ in range(5):
             try:
                 self.clipboard_clear()
                 self.clipboard_append(text)
                 self.update_idletasks()
-                return
-            except tk.TclError:
+                return True
+            except tk.TclError as exc:
+                last_exc = exc
                 time.sleep(0.05)
-            except Exception:
+            except Exception as exc:
+                last_exc = exc
                 break
+        if getattr(self, "logger", None):
+            self.logger.warning("Clipboard", f"safe_clipboard_set failed after retries: {last_exc}")
+        return False
 
     # -------------------------------------------------------------------------
     # Global Exception Hooks & Exit Lifecycle
@@ -6659,7 +6665,10 @@ class MisoraApp(tk.Tk):
             "entry_editor"
         )
         self.entry_box0_title.pack(side="left", fill="x", expand=True)
-        self.entry_box0_title.bind("<KeyRelease>", lambda e: self._on_box0_metadata_edited())
+        self.entry_box0_title.bind(
+            "<KeyRelease>",
+            lambda e: self._on_box0_metadata_edited() if getattr(self, "is_box0_active", False) else False,
+        )
 
         row_sub = self._tag_role(tk.Frame(self.panel_box0_metadata, bg=t["bg_panel"]), "panel")
         row_sub.pack(fill="x", padx=4, pady=3)
@@ -6690,7 +6699,10 @@ class MisoraApp(tk.Tk):
             "entry_editor"
         )
         self.entry_box0_subtitle.pack(side="left", fill="x", expand=True)
-        self.entry_box0_subtitle.bind("<KeyRelease>", lambda e: self._on_box0_metadata_edited())
+        self.entry_box0_subtitle.bind(
+            "<KeyRelease>",
+            lambda e: self._on_box0_metadata_edited() if getattr(self, "is_box0_active", False) else False,
+        )
 
         row_sum_hdr = self._tag_role(tk.Frame(self.panel_box0_metadata, bg=t["bg_panel"]), "panel")
         row_sum_hdr.pack(fill="x", padx=4, pady=(6, 2))
@@ -6737,7 +6749,10 @@ class MisoraApp(tk.Tk):
         )
         self.txt_box0_summary.pack(fill="both", expand=True, padx=4, pady=(0, 4))
         self._configure_editor_rich_tags(self.txt_box0_summary, d_fam, d_sz)
-        self.txt_box0_summary.bind("<KeyRelease>", lambda e: self._on_box0_metadata_edited())
+        self.txt_box0_summary.bind(
+            "<KeyRelease>",
+            lambda e: self._on_box0_metadata_edited() if getattr(self, "is_box0_active", False) else False,
+        )
         self.txt_box0_summary.bind("<Control-z>", lambda e: self._shortcut_undo())
         self.txt_box0_summary.bind("<Control-y>", lambda e: self._shortcut_redo())
         self.txt_box0_summary.bind("<Control-Shift-Z>", lambda e: self._shortcut_redo())
@@ -9323,9 +9338,18 @@ class MisoraApp(tk.Tk):
 
     def _get_active_text_widget(self) -> Optional[tk.Text]:
         """Resolve the currently active or focused Text widget safely without aliasing (Rule 3)."""
+        box0_summary = getattr(self, "txt_box0_summary", None)
+        box0_visible = bool(
+            getattr(self, "is_box0_active", False)
+            and (not getattr(self, "var_continuous_view", None) or not self.var_continuous_view.get())
+            and (not hasattr(self, "panel_box0_metadata") or self._is_widget_packed(self.panel_box0_metadata))
+        )
         focused = self.focus_get()
         if isinstance(focused, tk.Text):
-            return focused
+            if focused == box0_summary and not box0_visible:
+                focused = None
+            else:
+                return focused
         if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
             if getattr(self, "is_box0_active", False) and hasattr(self, "_card_widgets") and -1 in self._card_widgets:
                 card_txt = self._card_widgets[-1].get("txt")
@@ -9736,6 +9760,59 @@ class MisoraApp(tk.Tk):
     # -------------------------------------------------------------------------
     # Document Loading & Box Display (Page Mode + Continuous Stream Mode)
     # -------------------------------------------------------------------------
+    def _clear_hidden_box0_widgets(self) -> None:
+        """Clear stale Box 0 widgets and move focus off them when Box 0 is hidden/inactive (T-15)."""
+        if hasattr(self, "var_box0_title"):
+            try:
+                self.var_box0_title.set("")
+            except Exception:
+                pass
+        if hasattr(self, "var_box0_subtitle"):
+            try:
+                self.var_box0_subtitle.set("")
+            except Exception:
+                pass
+        txt_sum = getattr(self, "txt_box0_summary", None)
+        if txt_sum is not None:
+            try:
+                if txt_sum.winfo_exists():
+                    txt_sum.delete("1.0", tk.END)
+            except Exception:
+                pass
+        try:
+            self._update_box0_char_counter()
+        except Exception:
+            pass
+        box0_widgets = tuple(
+            w for w in (
+                getattr(self, "entry_box0_title", None),
+                getattr(self, "entry_box0_subtitle", None),
+                txt_sum,
+            )
+            if w is not None
+        )
+        if box0_widgets:
+            try:
+                focused = self.focus_get()
+            except Exception:
+                focused = None
+            if focused in box0_widgets:
+                target_w = None
+                if not (getattr(self, "var_continuous_view", None) and self.var_continuous_view.get()):
+                    dlg_w = getattr(self, "txt_dialogue", None)
+                    try:
+                        if dlg_w is not None and dlg_w.winfo_exists() and str(dlg_w.cget("state")) != "disabled":
+                            target_w = dlg_w
+                    except Exception:
+                        target_w = None
+                try:
+                    if target_w is not None:
+                        target_w.focus_set()
+                    else:
+                        self.focus_set()
+                except Exception:
+                    pass
+
     def _flush_active_widget(self) -> bool:
         """Explicitly resolve the active editor widget and commit any pending edits (S1/S3).
 
@@ -9982,6 +10059,16 @@ class MisoraApp(tk.Tk):
             self.is_dirty = bool(entry.get("dirty", False))
             self.current_box_idx = int(entry.get("current_box_idx", 0))
             self.is_box0_active = bool(entry.get("is_box0_active", False))
+            raw_sel = entry.get("selected_boxes", set())
+            if isinstance(raw_sel, (set, list, tuple)):
+                doc_len = len(doc.boxes) if (doc is not None and getattr(doc, "boxes", None)) else 0
+                has_meta = bool(doc is not None and callable(getattr(doc, "has_metadata", None)) and doc.has_metadata())
+                self._selected_boxes = {
+                    int(i) for i in raw_sel
+                    if isinstance(i, int) and ((i == -1 and has_meta) or (0 <= i < doc_len))
+                }
+            else:
+                self._selected_boxes = set()
             self._locked_box_uids = set(entry.get("locked_box_uids", set()))
             self._modified_box_uids = set(entry.get("modified_box_uids", set()))
             self._original_jp_by_uid = dict(entry.get("original_jp_by_uid", {}))
@@ -9993,6 +10080,7 @@ class MisoraApp(tk.Tk):
         else:
             self.current_box_idx = 0
             self.is_box0_active = False
+            self._selected_boxes = set()
             self.is_dirty = staged["dirty"]
             self._locked_box_uids = set()
             self._modified_box_uids = set()
@@ -10005,9 +10093,12 @@ class MisoraApp(tk.Tk):
             if staged_cache is not None:
                 staged_cache["current_box_idx"] = 0
                 staged_cache["is_box0_active"] = False
+                staged_cache["selected_boxes"] = set()
                 staged_cache["locked_box_uids"] = set()
                 staged_cache["modified_box_uids"] = set()
                 staged_cache["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+        if not self.is_box0_active and hasattr(self, "_clear_hidden_box0_widgets"):
+            self._clear_hidden_box0_widgets()
 
         if staged["kind"] != "cache":
             # Dispose prior UnityPy environment and prune prior caches BEFORE registering new JP keys (MAP-028 / MAP-029)
@@ -10140,6 +10231,9 @@ class MisoraApp(tk.Tk):
         compiled = self.var_preview_compiled.get()
 
         if not self.current_doc:
+            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
+                self.panel_box0_metadata.pack_forget()
+            self._clear_hidden_box0_widgets()
             self._hide_dialogue_preview_and_restore_editor()
             self._clear_card_registry()  # S4: prune stale card refs on plain-text / empty state
             self.speaker_var.set("")
@@ -10180,6 +10274,9 @@ class MisoraApp(tk.Tk):
             return
 
         if not self.current_doc.boxes:
+            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
+                self.panel_box0_metadata.pack_forget()
+            self._clear_hidden_box0_widgets()
             self._hide_dialogue_preview_and_restore_editor()
             self.speaker_var.set("")
             self.lbl_voice_cue.config(text="")
@@ -10247,6 +10344,7 @@ class MisoraApp(tk.Tk):
 
         if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
             self.panel_box0_metadata.pack_forget()
+        self._clear_hidden_box0_widgets()
         if compiled and not self.var_continuous_view.get():
             if hasattr(self, "clean_editor_row") and self._is_widget_packed(self.clean_editor_row):
                 self.clean_editor_row.pack_forget()
@@ -11076,7 +11174,10 @@ class MisoraApp(tk.Tk):
 
         self._commit_widget_edit()
         csif_text = serialize(self.current_doc, scope="all", include_metadata="auto")
-        self.safe_clipboard_set(csif_text)
+        if self.safe_clipboard_set(csif_text) is False:
+            self.show_toast("Failed to copy script to clipboard", is_error=True)
+            self.set_status("Failed to copy script to clipboard (OS clipboard busy).", is_error=True)
+            return
         box_count = len(self.current_doc.boxes)
         self.show_toast(f"📋 Copied {box_count} boxes (CSIF format)")
         self.lbl_status.config(text=f"Copied script ({box_count} boxes in CSIF format) to clipboard")
@@ -11596,13 +11697,28 @@ class MisoraApp(tk.Tk):
             self.show_toast("No story document loaded")
             return
         self._commit_widget_edit()
-        targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
+        sel_set = set(getattr(self, "_selected_boxes", set()) or ())
+        targets = sorted(sel_set) if sel_set else [self.current_box_idx]
         targets = [idx for idx in targets if 0 <= idx < len(self.current_doc.boxes)]
         if not targets:
+            if -1 in sel_set and self.current_doc.has_metadata():
+                meta_csif = serialize(self.current_doc, scope="metadata", include_metadata=True)
+                if meta_csif:
+                    if self.safe_clipboard_set(meta_csif) is False:
+                        self.show_toast("Failed to copy Box 0 metadata to clipboard", is_error=True)
+                        self.set_status("Failed to copy Box 0 metadata (OS clipboard busy).", is_error=True)
+                        return
+                    self._box_clipboard = []
+                    self._box_clipboard_jp_keys = None
+                    self._box_clipboard_text = meta_csif
+                    self.show_toast("📋📦 Copied Box 0 metadata (CSIF)")
+                    self.lbl_status.config(text="Copied Box 0 metadata in CSIF format to clipboard")
+                    return
+            self.show_toast("No dialogue boxes selected to copy")
             return
 
         include_meta = "auto"
-        if getattr(self, "is_box0_active", False) or (-1 in getattr(self, "_selected_boxes", set())):
+        if getattr(self, "is_box0_active", False) or (-1 in sel_set):
             include_meta = True
 
         csif_str = serialize(
@@ -11612,6 +11728,11 @@ class MisoraApp(tk.Tk):
             include_metadata=include_meta
         )
 
+        if self.safe_clipboard_set(csif_str) is False:
+            self.show_toast("Failed to copy box(es) to clipboard", is_error=True)
+            self.set_status("Failed to copy box(es) to clipboard (OS clipboard busy).", is_error=True)
+            return
+
         self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
         orig_jp_map = getattr(self, "_original_jp_by_uid", {}) or {}
         self._box_clipboard_jp_keys = [
@@ -11619,7 +11740,6 @@ class MisoraApp(tk.Tk):
             for idx in targets
         ]
         self._box_clipboard_text = csif_str
-        self.safe_clipboard_set(csif_str)
         self.show_toast(f"📋📦 Copied {len(targets)} box(es) (CSIF)")
         self.lbl_status.config(text=f"Copied {len(targets)} box(es) in CSIF format to clipboard")
 
@@ -13872,9 +13992,14 @@ class MisoraApp(tk.Tk):
             )
         )
         if is_box0:
-            if self._on_box0_metadata_edited():
-                self._dirty_state_changed()
-            self._update_box0_char_counter()
+            if (
+                getattr(self, "is_box0_active", False)
+                and (not getattr(self, "var_continuous_view", None) or not self.var_continuous_view.get())
+                and (not hasattr(self, "panel_box0_metadata") or self._is_widget_packed(self.panel_box0_metadata))
+            ):
+                if self._on_box0_metadata_edited():
+                    self._dirty_state_changed()
+                self._update_box0_char_counter()
             return
 
         # 2. Speaker Entry
@@ -14019,6 +14144,12 @@ class MisoraApp(tk.Tk):
         """Triggered on keystroke when editing Episode Title, Subtitle, or Synopsis in Box 0. Returns True if mutated (BUG-30)."""
         if not self.current_doc or not self.current_doc.has_metadata():
             return False
+        if not getattr(self, "is_box0_active", False):
+            return False
+        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
+            return False
+        if hasattr(self, "panel_box0_metadata") and not self._is_widget_packed(self.panel_box0_metadata):
+            return False
         self._flush_quick_edit_session()
         meta = self.current_doc.get_metadata()
         old_title = meta.get("title", "")
@@ -15374,6 +15505,7 @@ class MisoraApp(tk.Tk):
         entry = self.open_documents[cur_p]
         entry["current_box_idx"] = getattr(self, "current_box_idx", 0)
         entry["is_box0_active"] = getattr(self, "is_box0_active", False)
+        entry["selected_boxes"] = set(getattr(self, "_selected_boxes", set()))
         entry["locked_box_uids"] = set(getattr(self, "_locked_box_uids", set()))
         entry["modified_box_uids"] = set(getattr(self, "_modified_box_uids", set()))
         if hasattr(self, "_original_jp_by_uid"):
@@ -18164,6 +18296,8 @@ class MisoraApp(tk.Tk):
         self._original_jp_by_uid = {}
         if hasattr(self, "_selected_boxes") and isinstance(self._selected_boxes, set):
             self._selected_boxes.clear()
+        if hasattr(self, "_clear_hidden_box0_widgets"):
+            self._clear_hidden_box0_widgets()
         if hasattr(self, "_reset_speaker_pin"):
             self._reset_speaker_pin(notify=False)
         self._as_highlighted_idx = None
@@ -19625,8 +19759,10 @@ class MisoraApp(tk.Tk):
             _, box = active
             text = box.clean_text or ""
         if text:
-            self.safe_clipboard_set(text)
-            self.show_toast(f"Copied active box text to clipboard — opened {engine_name}")
+            if self.safe_clipboard_set(text) is False:
+                self.show_toast(f"Clipboard busy — opened {engine_name}", is_error=True)
+            else:
+                self.show_toast(f"Copied active box text to clipboard — opened {engine_name}")
         else:
             self.show_toast(f"No active box text — opened {engine_name}")
         try:
@@ -20786,7 +20922,10 @@ class MisoraApp(tk.Tk):
         lines.append(csif_body)
 
         full_prompt = "\n".join(lines)
-        self.safe_clipboard_set(full_prompt)
+        if self.safe_clipboard_set(full_prompt) is False:
+            self.show_toast("Failed to copy AI prompt to clipboard", is_error=True)
+            self.set_status("Failed to copy AI prompt to clipboard (OS clipboard busy).", is_error=True)
+            return
         box_count = len(self.current_doc.boxes)
         self.show_toast(f"📋 Copied AI prompt for {box_count} boxes (CSIF)")
         self.lbl_status.config(text=f"Copied AI prompt ({box_count} boxes in CSIF) to clipboard")
```

### 4.2 Docs Diff (`CHANGELOG.md`, `PROJECT_STATE.md`, `docs/project/ISSUES.md`)

```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 3cb4b2a..6982e7c 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -12,6 +12,27 @@ This project uses a **project-specific four-part stabilization versioning** sche
 - Split AI-maintainer context into technical specification, active issues/QA, test debt, deferrals, roadmap, milestones, research findings, and closed-issue history.
 - Reduced `OPEN_ISSUES.md` to a routing index; kept Layer 0 compact and historical snapshots immutable.
 
+## [1.4.15.18] — 2026-12-03 (STAB-W2-04 — Internal Stabilization Patch, NOT a Public Release)
+
+> **Release authority note:** Project-specific 4-part internal stabilization increment (`T-15` cross-file Box 0 metadata overwrite, `_selected_boxes` leak, and clipboard failure reporting), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
+
+### Fixed
+- **Cross-File Box 0 Metadata Overwrite & Hidden-Widget Focus Hygiene (`T-15`):**
+  - Added `MisoraApp._clear_hidden_box0_widgets()` in `misora.py` and invoked it whenever `panel_box0_metadata` is hidden (`_update_views()`, `open_file()` when `not is_box0_active`, and `_reset_editor_to_empty_state()`), clearing `var_box0_title`, `var_box0_subtitle`, and `txt_box0_summary` and moving focus safely off unpacked Box 0 widgets.
+  - Added inactive/unpacked Box 0 defensive guards to `_get_active_text_widget()`, `_commit_widget_edit()`, `_on_box0_metadata_edited()`, and the `<KeyRelease>` bindings on `entry_box0_title`, `entry_box0_subtitle`, and `txt_box0_summary` so stale hidden widgets can never overwrite another document's metadata.
+- **Per-Document `_selected_boxes` Isolation (`T-15`):**
+  - Saved `entry["selected_boxes"]` in `_save_active_document_state()` and restored/clamped (or cleared on fresh open) `self._selected_boxes` in `open_file()`, preventing File A's multi-box selection indices from leaking into File B.
+- **Honest Clipboard Failure Reporting & Box 0-Only Copy (`T-15`):**
+  - Updated `safe_clipboard_set()` to return `bool` (`True` on success, `False` after retry exhaustion with logger warning) and checked `is False` in `on_copy_script()`, `on_box_copy()`, `_on_mtl_globe_open()`, and `on_copy_ai_prompt()` so OS clipboard failures surface an error toast/status instead of false success or stale `_box_clipboard` retention (preserving `None`-returning mock compatibility).
+  - Updated `on_box_copy()` to serialize Box 0 metadata (`scope="metadata"`) when `_selected_boxes == {-1}` instead of silently returning early while File A stays on the clipboard.
+- **Triage Record (`T-16`):**
+  - Recorded `T-16` (`NOT-FOUND` across `v1.4.15.11` & `v1.4.15.17` Save/XUAT paths) in `docs/project/ISSUES.md` without speculative code edits.
+- **Regression Coverage (`tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`):**
+  - Added 7 shared-root regression tests covering the live `T-15` File A Box 0 -> `open_file(B)` -> copy repro, hidden Box 0 no-op guards, per-document `_selected_boxes` isolation, `{-1}` Box 0-only copy, `safe_clipboard_set` `bool` failure handling, genuine Box 0 edit regression guard, and `None`-mock backward compatibility.
+
+### Verification
+- Targeted 12-suite gate: `121 PASS / 13 SKIP / 0 FAIL / 0 ERROR` (sandbox pre-check; re-run on live repo + `%TEMP%`-redirected monolithic `unittest discover -s tests -v` at execution). `T-15` remains `CODE-FIXED / MANUAL-PENDING` awaiting Windows QA `M-1..M-5`.
+
 ## [1.4.15.17] — 2026-12-02 (STAB-W2-03 — Internal Stabilization Patch, NOT a Public Release)
 
 > **Release authority note:** Project-specific 4-part internal stabilization increment (`Wave 2 Slice 3 — Final`: `T-08b-1` / `MAP-043`, `MAP-045`, `MAP-046`), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index 6ed1c87..f5cd953 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,7 +1,7 @@
 # Misora — Project State
 
-**Snapshot:** `main@84da761cd5133a89e82fb72224a1e01f6ea15b60` (`v1.4.15.17` code) · 2026-12-03 Wave 2 QA closeout & issue triage.
-**Version authority:** root `__init__.py`. Latest public release: `1.4.15`; internal stabilization: `1.4.15.17`.
+**Snapshot:** `v1.4.15.18` (`STAB-W2-04`, base `main@c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b`) · 2026-12-03 `T-15` P1 fix + `T-16` audit.
+**Version authority:** root `__init__.py`. Latest public release: `1.4.15`; internal stabilization: `1.4.15.18`.
 **Release:** `v1.5.0` campaign `CANCELLED`; `NOT RELEASED`; promotion `NOT AUTHORIZED`.
 
 ## Current engineering state
@@ -9,14 +9,14 @@
 - Stabilization Wave 2 (`STAB-W2-01..03`):
   - `T-03` (`MAP-040/041`) and `T-08a` (`MAP-042/044`): `QA-VERIFIED / CLOSED` on Windows 11 (`v1.4.15.17` @ `84da761c`, 2 monitors, 100% & 125% DPI; archived in [ISSUE_HISTORY.md](docs/archive/ISSUE_HISTORY.md)).
   - `T-08b` (`MAP-043`): remains `ACTIVE` (`M-3..M-5 PASS`; `M-1/M-2 NOT PASS`, tied to post-freeze `T-08` ribbon redesign). `MAP-045` resolved; `MAP-046` dispositioned.
-- New reports & UX proposals logged in [ISSUES.md](docs/project/ISSUES.md) (`T-15..T-22`): urgent repro `T-15` (P1 external copy/paste & file-switch metadata corruption) and `T-16` (P2 spurious XUAT popup on Save), plus prioritized UX/terminology proposals `T-17..T-22`.
+- Stabilization Wave 2 Slice 4 (`STAB-W2-04`, `v1.4.15.18`): `T-15` (P1 cross-file Box 0 metadata overwrite, `_selected_boxes` leak, silent `on_box_copy` `{-1}` no-op & `safe_clipboard_set` failure) is `CODE-FIXED / MANUAL-PENDING` (`M-1..M-5`); `T-16` audited as `NOT-FOUND` (`NEEDS-REPRO` awaiting screenshot/log). Prioritized UX/terminology proposals `T-17..T-22` remain logged in [ISSUES.md](docs/project/ISSUES.md).
 - Feature Freeze remains active. `T-08` ribbon redesign requires mockup/usability sign-off.
 - `DEF-10` decomposition remains deferred/unscheduled; Wave 3 (`MAP-050..056`, `STAB-EXTRA-03`) remains verification-only under `DEC-20`.
 
-## Verification snapshot (STAB-W2-03)
-- Discovered: `638` test cases; this is not a pass count.
-- Targeted 12-suite gate: `88 PASS / 0 SKIP / 0 FAIL / 0 ERROR`.
-- Monolithic discovery: `592 PASS / 35 SKIP / 3 FAIL / 2 ERROR`; fixture debt: missing proprietary `storydata_1001005.unity3d`; trailing UI suite hit Windows GDI bitmap allocation ceiling. Standalone `test_v15_s11e`: `9/9 PASS`.
+## Verification snapshot (STAB-W2-04)
+- Discovered: `645` test cases (`+7` in `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`); this is not a pass count.
+- Targeted 12-suite gate: `121 PASS / 13 SKIP / 0 FAIL / 0 ERROR` (skips are missing proprietary `storydata_1001005.unity3d` in `test_misora_ui_integration`).
+- Prior monolithic baseline (`STAB-W2-03`): `592 PASS / 35 SKIP / 3 FAIL / 2 ERROR`; re-run `%TEMP%`-redirected monolithic discovery during execution and record exact post-edit counts.
 - Re-run on the target Windows/Python 3.12 environment before treating this snapshot as current.
 
 ## Context loading
diff --git a/docs/project/ISSUES.md b/docs/project/ISSUES.md
index fd6814f..0cdfbbb 100644
--- a/docs/project/ISSUES.md
+++ b/docs/project/ISSUES.md
@@ -1,6 +1,6 @@
 # Current Issue Ledger
 
-**Snapshot:** `v1.4.15.17` (`main@84da761cd5133a89e82fb72224a1e01f6ea15b60` code) · 2026-12-03 Wave 2 QA closeout & backlog triage.
+**Snapshot:** `v1.4.15.18` (`STAB-W2-04`, base `main@c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b`) · 2026-12-03 `T-15` code-fix + `T-16` source audit.
 **Owner:** Canonical record for active bugs, prioritized proposals, and pending manual QA. Closed bugs (`T-01..T-04`, `T-08a`), research findings, test debt, deferrals, and milestones live in separate ledgers.
 
 ## Evidence and lifecycle
@@ -12,8 +12,8 @@
 
 | ID | Priority | Legacy / Note ref | Evidence | Lifecycle | Description / closure criteria |
 |---|---|---|---|---|---|
-| **T-15** | **P1** | `ITEM-02` (reported on `v1.4.15.11`) | `REPORTED` + `NEEDS-REPRO` | `ACTIVE` | **External Copy/Paste & file switch corrupts metadata / copies boxes from previous file into active file.** Repro steps reported by Project Lead: (1) open file/project A, Copy All Box including Box 0 (metadata); (2) paste into website/Notepad outside Misora; (3) switch to file/project B, Copy All Box including Box 0; (4) paste into website/Notepad while Misora window is inactive -> boxes from previous project A end up copied into current project B and corrupt metadata. **Action:** reproduce on live `v1.4.15.17` and trace clipboard/focus/active-doc handlers before patching. |
-| **T-16** | **P2** | `ITEM-05` (reported on `v1.4.15.11`) | `REPORTED` + `NEEDS-REPRO` | `ACTIVE` | **Spurious XUAT low-character-count info popup on Save (intermittent).** When saving, an unrelated popup occasionally reports that a XUAT translation has too few characters. **Action:** audit all popup/warning call sites on `on_save` / XUAT sync paths and reproduce on `v1.4.15.17`. |
+| **T-15** | **P1** | `ITEM-02` (reported on `v1.4.15.11`) | `CONFIRMED` -> `CODE-FIXED / MANUAL-PENDING` (`STAB-W2-04`) | `ACTIVE` | **External Copy/Paste & file switch corrupts metadata / copies boxes from previous file into active file.** Live `v1.4.15.17` probe confirmed: (a) `open_file()` / `_update_views()` left `txt_box0_summary` focused & populated with File A metadata when hiding Box 0, causing `_get_active_text_widget()` -> `_commit_widget_edit()` -> `_on_box0_metadata_edited()` on Copy to overwrite File B metadata; (b) `_selected_boxes` leaked across `open_file()`; (c) `on_box_copy()` silently returned on `{-1}` and `safe_clipboard_set()` swallowed `TclError`. Fixed in `STAB-W2-04` (`v1.4.15.18`); pending Windows Manual QA `M-1..M-5`. |
+| **T-16** | **P2** | `ITEM-05` (reported on `v1.4.15.11`) | `REPORTED` + `NEEDS-REPRO` (`NOT-FOUND` in `v1.4.15.11` & `v1.4.15.17`) | `ACTIVE` | **Spurious XUAT low-character-count info popup on Save (intermittent).** Exhaustive read-only audit on `v1.4.15.17` (`c15b2b65`) & `v1.4.15.11` (`fd1d34d`) found zero low-char popups on `on_save()`, `_save_document_entry()`, `_sync_modified_boxes_to_xuat()`, or `core/xunity_sync.py` (only `XUAT Translation Conflict` askyesno on C1 conflict; `MIN_UNIQUE_RIGHT_SIDE_CHARS = 6` in `core/xuat_cleanup.py` only populates the `XuatCleanupDialog` Treeview `Classification Reason` cell). Zero code changes made; awaiting Project Lead screenshot, verbatim popup text, or log excerpt. |
 | **T-08b** | **P2** | split from `T-08` (`MAP-043`) | `CONFIRMED` + `PARTIAL-QA` (`STAB-W2-03`) | `ACTIVE` | **Snapped half-screen layout (`~960px` / `768px` @ 125% DPI).** `STAB-W2-03` (`v1.4.15.17`) lowered `minsize(720, 620)` and prioritized `action_bar` packing (`7/7` TDD, `88/88` targeted). **Windows Manual QA (`v1.4.15.17` @ `84da761c`, Windows 11, 2 monitors, 100% & 125% DPI, Project Lead):** `M-3=PASS`, `M-4=PASS`, `M-5=PASS` (status bar truncation, Dialogue/All Script switching, unsnap restore verified); `M-1=NOT PASS` and `M-2=NOT PASS` (top header/ribbon layout still overflows and requires post-freeze `T-08` ribbon redesign). Remains `ACTIVE` until `T-08` ships and `M-1..M-2` pass. |
 
 ## Active UX & feature proposals (ordered by priority)
@@ -51,7 +51,8 @@
 - **Q-04.1.2 / Q-04.1.3:** `NEEDS-REPRO`; Project Lead reproduction confirmation needed if still applicable.
 
 ### D.2 MANUAL-PENDING
-- `T-15` (P1) & `T-16` (P2): fresh reproduction on `v1.4.15.17` before authoring fix plans.
+- `T-15` (`STAB-W2-04` `v1.4.15.18` Windows Manual QA `M-1..M-5`): (M-1) File A Box 0 focus/edit -> Copy All (incl. Box 0) -> paste to Notepad; (M-2) switch to File B -> Copy All (incl. Box 0) -> paste to Notepad while Misora loses focus (verify File B metadata intact & Notepad gets File B); (M-3) select boxes in File A -> switch to File B (verify clean selection) -> switch back to File A (selection intact); (M-4) select only Box 0 -> Copy Box (verify OS clipboard never retains stale File A); (M-5) intentional Box 0 edit on File B -> Next Box -> Save (`Ctrl+Shift+S`).
+- `T-16` (P2): `NOT-FOUND` on source audit (`v1.4.15.11` & `v1.4.15.17`); awaiting Project Lead screenshot / verbatim popup text / `misora_debug.log` if observed again.
 - `T-08b` (`M-1..M-2` Win+Left/Right snap-half at 100% & 125% DPI): blocked on post-freeze `T-08` ribbon redesign (`M-3..M-5` already `PASS` on `v1.4.15.17` @ `84da761c`).
 - S11c: Ctrl+Z Undo after Import from XUAT following a Quick Edit change.
 - S11d Q-08: post-import Synopsis Undo/Redo.
```

### 4.3 New Test Suite (`CREATE ONLY`: `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`)
- Pure `CRLF` (`315` lines, `13640` bytes, expected `SHA-256 = 3303683106e60cc22eb34eb1d6a203867660bf14102b5951019ba28add1f840e`)
- `1` shared `MisoraApp(restore_session=False, show_splash=False)` root in `setUpClass` / `tearDownClass` with explicit `after` cancellation, `destroy()`, `tk._default_root = None`, `gc.collect()`
- `7` isolated tests:
  1. `test_01_file_switch_from_focused_box0_does_not_corrupt_target_metadata_on_copy` (exact `T-15` `S1` repro)
  2. `test_02_hidden_box0_widgets_and_stray_commits_are_strict_noops`
  3. `test_03_per_document_selected_boxes_isolation_across_open_file`
  4. `test_04_on_box_copy_with_only_box0_selected_updates_clipboard_honestly`
  5. `test_05_safe_clipboard_set_returns_bool_and_reports_failure_honestly`
  6. `test_06_genuine_box0_editing_when_active_still_commits_and_marks_dirty`
  7. `test_07_safe_clipboard_set_none_mock_backward_compatible`

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py
=========================================================
Regression suite for STAB-W2-04 (T-15 / P1):
  - Clearing & defocusing hidden Box 0 metadata widgets on file switch / hide
    so stale Box 0 values from File A never overwrite File B on Copy/Commit.
  - Defensive inactive/unpacked guards in _get_active_text_widget(),
    _commit_widget_edit(), and _on_box0_metadata_edited().
  - Per-document _selected_boxes isolation across open_file() switches.
  - Honest safe_clipboard_set() bool failure reporting & on_box_copy() handling
    for {-1} Box 0-only selection.
  - Round-trip regression guard for genuine Box 0 editing.
  - Uses ONE shared real MisoraApp(restore_session=False, show_splash=False)
    root in setUpClass/tearDownClass.
"""

from __future__ import annotations

import gc
import shutil
import sys
import tempfile
import tkinter as tk
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import misora  # noqa: E402
from core.story_ast import Record, StoryDocument  # noqa: E402


class TestStabW204T15CrossFileClipboardMeta(unittest.TestCase):
    """Shared-root regression tests for STAB-W2-04 (T-15)."""

    tmp_dir: Path
    config_path: Path
    orig_config_path: Path
    patches: list
    app: misora.MisoraApp

    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_w2_04_"))
        cls.config_path = cls.tmp_dir / "misora_config.json"
        cls.config_path.write_text("{}", encoding="utf-8")
        cls.orig_config_path = misora.CONFIG_PATH
        cls.patches = [
            patch.object(misora, "CONFIG_PATH", cls.config_path),
            patch.object(misora.messagebox, "askyesno", return_value=True),
            patch.object(misora.messagebox, "askyesnocancel", return_value=False),
            patch.object(misora.messagebox, "showinfo", return_value=None),
            patch.object(misora.messagebox, "showwarning", return_value=None),
            patch.object(misora.messagebox, "showerror", return_value=None),
        ]
        for p in cls.patches:
            p.start()
        try:
            cls.app = misora.MisoraApp(restore_session=False, show_splash=False)
            cls.app._test_bypass_dialogs = True
            cls.app.backup_folder = str(cls.tmp_dir / "backups")
            cls.app.geometry("1280x820+40+40")
            cls.app.update_idletasks()
            cls.app.update()
        except Exception:
            for p in reversed(cls.patches):
                try:
                    p.stop()
                except Exception:
                    pass
            misora.CONFIG_PATH = cls.orig_config_path
            shutil.rmtree(cls.tmp_dir, ignore_errors=True)
            raise

    @classmethod
    def tearDownClass(cls) -> None:
        app = getattr(cls, "app", None)
        if app is not None:
            try:
                if hasattr(app, "logger") and app.logger:
                    app.logger.close()
            except Exception:
                pass
            try:
                for job_id in app.tk.call("after", "info"):
                    try:
                        app.after_cancel(job_id)
                    except Exception:
                        pass
            except Exception:
                pass
            try:
                app.destroy()
            except Exception:
                pass
        tk._default_root = None
        for p in reversed(getattr(cls, "patches", [])):
            try:
                p.stop()
            except Exception:
                pass
        misora.CONFIG_PATH = cls.orig_config_path
        shutil.rmtree(cls.tmp_dir, ignore_errors=True)
        gc.collect()

    def setUp(self) -> None:
        self.app._close_all_documents_without_prompt()
        self.app.var_continuous_view.set(False)
        self.app.var_preview_compiled.set(False)
        self.app.var_select_box_mode.set(False)
        self.app._box_clipboard = []
        self.app._box_clipboard_jp_keys = None
        self.app._box_clipboard_text = None
        self.app.update()

    @staticmethod
    def _make_v2_file(path: Path, title: str, subtitle: str, summary: str, lines: list[tuple[str, str]]) -> Path:
        recs = [
            Record(cmd_id=0, cmd_name="fade", args=[title]),
            Record(cmd_id=32, cmd_name="cmd_32", args=[subtitle]),
            Record(cmd_id=1, cmd_name="log", args=[summary]),
        ]
        for sp, tx in lines:
            recs.append(Record(cmd_id=6, cmd_name="print", args=[sp, tx]))
            recs.append(Record(cmd_id=10, cmd_name="touch", args=[]))
        path.write_text(StoryDocument(recs).to_v2_text(), encoding="utf-8")
        return path

    def test_01_file_switch_from_focused_box0_does_not_corrupt_target_metadata_on_copy(self) -> None:
        """Exact T-15 S1 repro: File A Box 0 focus -> open_file(B) -> copy must keep File B metadata intact."""
        fa = self._make_v2_file(
            self.tmp_dir / "t01_a.txt", "Title A", "Sub A", "Summary A",
            [("Yuuki", "A box 1"), ("Pecorine", "A box 2")],
        )
        fb = self._make_v2_file(
            self.tmp_dir / "t01_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B box 1"), ("Karyl", "B box 2"), ("Karyl", "B box 3")],
        )

        self.assertTrue(self.app.open_file(fa))
        self.app.is_box0_active = True
        self.app._update_views()
        self.app.txt_box0_summary.focus_force()
        self.app.update()
        self.assertIs(self.app.focus_get(), self.app.txt_box0_summary)

        self.app.on_copy_script()
        self.assertIn("Title A", self.app.safe_clipboard_get())

        self.assertTrue(self.app.open_file(fb))
        self.app.update()
        self.assertFalse(self.app.is_box0_active)
        self.assertIsNot(self.app.focus_get(), self.app.txt_box0_summary)
        self.assertEqual(self.app.var_box0_title.get(), "")
        self.assertEqual(self.app.var_box0_subtitle.get(), "")
        self.assertEqual(self.app.txt_box0_summary.get("1.0", "end-1c"), "")

        self.app.on_copy_script()
        self.assertEqual(
            self.app.current_doc.get_metadata(),
            {"title": "Title B", "subtitle": "Sub B", "summary": "Summary B"},
        )
        self.assertFalse(self.app.is_dirty)
        clip_b = self.app.safe_clipboard_get()
        self.assertIn("Title B", clip_b)
        self.assertIn("B box 1", clip_b)
        self.assertNotIn("Title A", clip_b)

    def test_02_hidden_box0_widgets_and_stray_commits_are_strict_noops(self) -> None:
        """Hidden/unpacked Box 0 edits, _get_active_text_widget, and _commit_widget_edit must never mutate File B."""
        fb = self._make_v2_file(
            self.tmp_dir / "t02_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B box 1")],
        )
        self.assertTrue(self.app.open_file(fb))
        self.app.is_box0_active = False
        self.app._update_views()

        self.app.var_box0_title.set("Stale A Title")
        self.app.var_box0_subtitle.set("Stale A Sub")
        self.app.txt_box0_summary.delete("1.0", "end")
        self.app.txt_box0_summary.insert("1.0", "Stale A Summary")

        self.assertIsNot(self.app._get_active_text_widget(), self.app.txt_box0_summary)
        self.assertFalse(self.app._on_box0_metadata_edited())
        self.app._commit_widget_edit(self.app.txt_box0_summary)
        self.app._commit_widget_edit(self.app.entry_box0_title)
        self.app._commit_widget_edit(self.app.entry_box0_subtitle)

        self.assertEqual(
            self.app.current_doc.get_metadata(),
            {"title": "Title B", "subtitle": "Sub B", "summary": "Summary B"},
        )
        self.assertFalse(self.app.is_dirty)

    def test_03_per_document_selected_boxes_isolation_across_open_file(self) -> None:
        """_selected_boxes must not leak from File A to File B and must restore cleanly on switch back."""
        fa = self._make_v2_file(
            self.tmp_dir / "t03_a.txt", "Title A", "Sub A", "Summary A",
            [("Yuuki", "A1"), ("Pecorine", "A2")],
        )
        fb = self._make_v2_file(
            self.tmp_dir / "t03_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B1"), ("Karyl", "B2"), ("Karyl", "B3")],
        )

        self.assertTrue(self.app.open_file(fa))
        self.app._on_select_all_boxes()
        self.app._selected_boxes.add(-1)
        self.assertEqual(self.app._selected_boxes, {-1, 0, 1})

        self.assertTrue(self.app.open_file(fb))
        self.assertEqual(self.app._selected_boxes, set())

        self.app.on_box_copy()
        clip_b = self.app.safe_clipboard_get()
        self.assertIn("B1", clip_b)
        self.assertNotIn("A1", clip_b)

        self.assertTrue(self.app.open_file(fa))
        self.assertEqual(self.app._selected_boxes, {-1, 0, 1})

    def test_04_on_box_copy_with_only_box0_selected_updates_clipboard_honestly(self) -> None:
        """on_box_copy() with _selected_boxes == {-1} must copy Box 0 metadata instead of retaining File A."""
        fa = self._make_v2_file(
            self.tmp_dir / "t04_a.txt", "Title A", "Sub A", "Summary A",
            [("Yuuki", "A1")],
        )
        fb = self._make_v2_file(
            self.tmp_dir / "t04_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B1")],
        )

        self.assertTrue(self.app.open_file(fa))
        self.app.on_copy_script()
        self.assertIn("Title A", self.app.safe_clipboard_get())

        self.assertTrue(self.app.open_file(fb))
        self.app._selected_boxes = {-1}
        self.app.on_box_copy()

        clip_now = self.app.safe_clipboard_get()
        self.assertIn("Title B", clip_now)
        self.assertIn("Summary B", clip_now)
        self.assertNotIn("Title A", clip_now)
        self.assertEqual(self.app._box_clipboard, [])

    def test_05_safe_clipboard_set_returns_bool_and_reports_failure_honestly(self) -> None:
        """safe_clipboard_set() returns True on success, False on TclError; callers do not report false success."""
        fb = self._make_v2_file(
            self.tmp_dir / "t05_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B1")],
        )
        self.assertTrue(self.app.open_file(fb))
        self.assertTrue(self.app.safe_clipboard_set("OK_CLIP"))
        self.assertEqual(self.app.safe_clipboard_get(), "OK_CLIP")

        with patch.object(self.app, "clipboard_clear", side_effect=tk.TclError("clipboard locked")), \
             patch("misora.time.sleep", return_value=None), \
             patch.object(self.app, "show_toast") as mock_toast:
            self.assertFalse(self.app.safe_clipboard_set("SHOULD_FAIL"))
            self.app.on_copy_script()
            self.assertTrue(any(c.kwargs.get("is_error") for c in mock_toast.call_args_list))
            self.assertFalse(any("Copied" in str(c.args[0]) for c in mock_toast.call_args_list))

            mock_toast.reset_mock()
            self.app._box_clipboard = ["SENTINEL"]
            self.app.on_box_copy()
            self.assertTrue(any(c.kwargs.get("is_error") for c in mock_toast.call_args_list))
            self.assertEqual(self.app._box_clipboard, ["SENTINEL"])

        self.assertEqual(self.app.safe_clipboard_get(), "OK_CLIP")

    def test_06_genuine_box0_editing_when_active_still_commits_and_marks_dirty(self) -> None:
        """Regression guard: legitimate Box 0 editing while active still updates model and dirty state."""
        fb = self._make_v2_file(
            self.tmp_dir / "t06_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B1")],
        )
        self.assertTrue(self.app.open_file(fb))
        self.app.on_prev_box()
        self.assertTrue(self.app.is_box0_active)
        self.assertTrue(self.app._is_widget_packed(self.app.panel_box0_metadata))

        self.app.var_box0_title.set("Edited Title B")
        self.app.var_box0_subtitle.set("Edited Sub B")
        self.app.txt_box0_summary.delete("1.0", "end")
        self.app.txt_box0_summary.insert("1.0", "Edited Summary B")
        self.assertTrue(self.app._on_box0_metadata_edited())

        self.assertEqual(
            self.app.current_doc.get_metadata(),
            {"title": "Edited Title B", "subtitle": "Edited Sub B", "summary": "Edited Summary B"},
        )
        self.assertTrue(self.app.is_dirty)

    def test_07_safe_clipboard_set_none_mock_backward_compatible(self) -> None:
        """Callers checking `is False` preserve compatibility with mocks returning None (e.g. STAB-W1-09)."""
        fb = self._make_v2_file(
            self.tmp_dir / "t07_b.txt", "Title B", "Sub B", "Summary B",
            [("Kokkoro", "B1")],
        )
        self.assertTrue(self.app.open_file(fb))
        captured = {}
        with patch.object(self.app, "safe_clipboard_set", side_effect=lambda t: captured.setdefault("txt", t) and None):
            self.app.on_box_copy()
        self.assertIn("B1", captured.get("txt", ""))
        self.assertEqual(len(self.app._box_clipboard), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

### Sandbox Pre-Validation Results (`%TEMP%` `git clone --shared`, cleaned up afterward)
- `git apply --check` (both code diff and docs diff): exit `0`
- Post-apply native EOL: `__init__.py` (`crlf=2`, `lf_only=0`, `bare_cr=0`), `misora.py` (`crlf=26537`, `lf_only=0`, `bare_cr=0`), `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py` (`crlf=315`, `lf_only=0`, `bare_cr=0`), `PROJECT_STATE.md` (`2336` bytes `<= 15360`, `crlf=23`, `lf_only=0`, `bare_cr=0`), `docs/project/ISSUES.md` (`crlf=75`, `lf_only=0`, `bare_cr=0`), `CHANGELOG.md` (`crlf=1018`, `lf_only=0`, `bare_cr=0`).
- BOM-safe `compile(..., encoding='utf-8-sig')` with `-W error::SyntaxWarning`: `COMPILE_PASS`
- Targeted 12-suite gate in sandbox: `Ran 121 tests in 171.347s — OK (skipped=13)` (`13` skips are missing `storydata_1001005.unity3d` in `test_misora_ui_integration`).
- Post-Commit-1 `tools/generate_symbol_index.py` + `--check` in sandbox: `WROTE: docs/architecture/MISORA_SYMBOL_INDEX.md`, `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` (exit `0`).

---

## 5. Execution Verification Plan & Windows Manual QA Checklist (`M-1..M-5`)

### Automated Verification Commands (At Execution Time)
1. **Commit 1 EOL, byte-cap (`<= 15,360` for `PROJECT_STATE.md`), BOM-safe `compile()` (`-W error::SyntaxWarning`), and discovery count (`645`):**
   ```powershell
   py -3.12 -B -W error::SyntaxWarning -c "
   import pathlib
   files = ['__init__.py', 'misora.py', 'tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py']
   for f in files:
       p = pathlib.Path(r'D:\Misora-Editor') / f
       compile(p.read_text(encoding='utf-8-sig'), str(p), 'exec')
   "
   ```
2. **Targeted 12-Suite Regression Gate (`0` failures / `0` errors):**
   ```powershell
   py -3.12 -B -m unittest -v `
     tests.test_stab_w2_04_t15_cross_file_clipboard_meta `
     tests.test_misora_ui_integration `
     tests.test_p3_s08_search_roots_focus `
     tests.test_p3_s15_selection_drawer_open `
     tests.test_v15_s03_all_script_preview_paste `
     tests.test_stab_w1_03_speaker_paste_undo `
     tests.test_stab_w1_09_jpkey_provenance_xuat_clear `
     tests.test_s1_open_file_safety `
     tests.test_s2_dirty_contract `
     tests.test_s3_document_close `
     tests.test_v15_s09_core_fixes_54d `
     tests.test_v15_s11d_import_ux_productivity
   ```
3. **`1x` `%TEMP%`-redirected Monolithic Full Discovery (plus standalone `test_v15_s11e_polish_splash_menu_tooltips` if GDI bitmap ceiling hits):**
   ```powershell
   py -3.12 -B -m unittest discover -s tests -v
   ```
4. **Commit 1 (`__init__.py`, `misora.py`, `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`, `PROJECT_STATE.md`, `docs/project/ISSUES.md`, `CHANGELOG.md`), then Step 2 Post-Commit N-4 (NO version bump):**
   ```powershell
   py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py
   py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check
   ```
   Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md` in Commit 2.

### Windows Manual QA Checklist (`T-15` — Marked `MANUAL-PENDING`)
- **M-1:** Open File/Project A, focus/edit Box 0 (`Title`/`Subtitle`/`Synopsis`), Copy All Box incl. Box 0 (`Ctrl+Shift+C` and/or `Select Box` + `All` + Box 0 + `Copy Box`), paste into Notepad.
- **M-2:** Switch to File/Project B (`Ctrl+O` / `Opened Files`), Copy All Box incl. Box 0, click outside Misora into Notepad (while Misora window loses focus) and paste → verify File B's Box 0 metadata inside Misora stays intact (not overwritten by File A, not marked dirty) and Notepad receives File B's metadata & boxes.
- **M-3:** Enable `Select Box`, select several boxes (and Box 0) in File A, switch to File B → verify File B starts with zero leaked selections; switch back to File A → verify File A's selections are restored cleanly.
- **M-4:** Select ONLY Box 0 (`-1`) in File B and click `Copy Box` (`Ctrl+Alt+C`) → verify OS clipboard updates with File B's Box 0 metadata (never silently retaining File A).
- **M-5:** Intentionally edit Box 0 (`Title`/`Subtitle`/`Synopsis`) on File B while `is_box0_active = True`, click `Next` to Box 1, and save (`Ctrl+Shift+S`) → verify genuine Box 0 editing commits and persists normally.

---

## 6. Hash-Verified File-Scoped Rollback Plan (Pinned to `c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b`)

```powershell
# Hash-verified, file-scoped rollback to exact pre-STAB-W2-04 baseline (NO HEAD, NO git reset --hard)
$BASE_SHA = "c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b"
$CREATED_BY_STAB_W2_04 = "D:\Misora-Editor\tests\test_stab_w2_04_t15_cross_file_clipboard_meta.py"
$EXPECTED_NEW_TEST_SHA256 = "3303683106E60CC22EB34EB1D6A203867660BF14102B5951019BA28ADD1F840E"

if (Test-Path -LiteralPath $CREATED_BY_STAB_W2_04 -PathType Leaf) {
    $actualSha = (Get-FileHash -LiteralPath $CREATED_BY_STAB_W2_04 -Algorithm SHA256).Hash.ToUpperInvariant()
    if ($actualSha -ne $EXPECTED_NEW_TEST_SHA256) {
        throw "Rollback aborted: SHA-256 mismatch on $CREATED_BY_STAB_W2_04 ($actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
    Remove-Item -LiteralPath $CREATED_BY_STAB_W2_04 -Force
}

git -C D:\Misora-Editor restore --source=$BASE_SHA --worktree --staged -- `
  __init__.py `
  misora.py `
  PROJECT_STATE.md `
  docs/project/ISSUES.md `
  CHANGELOG.md `
  docs/architecture/MISORA_SYMBOL_INDEX.md
```
