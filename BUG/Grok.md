Audited `main` at `586e77ab4c27823f79f2208566128ad644483f4d` (v1.4.15.32). Findings below are only defects I could trace in that tree.

## 1. Files inspected and coverage limits

Read in full at that SHA:

- [ui/legacy_seam.py](ui/legacy_seam.py)
- [ui/mixins/__init__.py](ui/mixins/__init__.py)
- [ui/mixins/search_replace.py](ui/mixins/search_replace.py)
- [core/security.py](core/security.py)

Read in large part (the methods cited below, not every line):

- [misora.py](misora.py) — `open_file`, save/close, `on_replace_next`, `on_replace_all`, undo/redo, `_apply_delta`, `_sync_open_text_after_disk_restore`, MTL apply/poll, teardown
- [ui/mixins/shell_integration.py](ui/mixins/shell_integration.py), [ui/mixins/mtl_drawer.py](ui/mixins/mtl_drawer.py), [ui/mixins/all_script_view.py](ui/mixins/all_script_view.py), [ui/mixins/speaker_autocomplete.py](ui/mixins/speaker_autocomplete.py)
- [core/story_ast.py](core/story_ast.py) (`inject_box`, box grouping), [core/search_engine.py](core/search_engine.py), [core/undo_journal.py](core/undo_journal.py), [core/text_encoding.py](core/text_encoding.py), [core/bundle_io.py](core/bundle_io.py) (load/fingerprint), [core/mtl_engine.py](core/mtl_engine.py) (`translate_async`), [core/logger.py](core/logger.py), [ui/widgets.py](ui/widgets.py) (`_ProgressTaskManager`)

Not inspected deeply enough to clear: [ui/mixins/chrome.py](ui/mixins/chrome.py), [ui/mixins/panels.py](ui/mixins/panels.py), [ui/mixins/side_drawer.py](ui/mixins/side_drawer.py), most of [ui/dialogs/mtl.py](ui/dialogs/mtl.py), [ui/dialogs/xuat.py](ui/dialogs/xuat.py), [ui/dialogs/common.py](ui/dialogs/common.py), [core/xunity_sync.py](core/xunity_sync.py), [core/xuat_cleanup.py](core/xuat_cleanup.py), [core/xuat_index.py](core/xuat_index.py), [core/script_codec.py](core/script_codec.py), [core/workspace.py](core/workspace.py). No Windows Tk run, so Win32 WNDPROC behavior is not runtime-proven.

## 2. Summary

| ID | Severity | Category | Evidence Tag | File:Line & Symbol | One-Line Root Cause |
|---|---|---|---|---|---|
| R01 | Critical | Data safety / replace | SOURCE-OBSERVED + CONCRETE-REPRO-PATH | `misora.py:9695-9832` `MisoraApp.on_replace_all` | Open v2 `.txt` is rewritten on disk as raw text, then the cache refresh never reparses `entry["doc"]` and clears dirty. |
| R02 | High | Data safety / replace scope | SOURCE-OBSERVED + CONCRETE-REPRO-PATH | `misora.py:9433-9469` `on_replace_all` vs `ui/mixins/search_replace.py:45-80` | Project Replace All does not use `_resolve_project_search_roots`, so it can skip RedirectedResources or walk the whole project tree. |
| R03 | High | AST / replace | SOURCE-OBSERVED + CONCRETE-REPRO-PATH | `misora.py:9163-9167` `on_replace_next` + `core/story_ast.py:704-718` `inject_box` | Replace Next writes the flat string with `seg_texts=None`, collapsing every extra segment. |
| R04 | High | Security | SOURCE-OBSERVED + EDGE-CASE | `core/security.py:46-66` and `:93-114` `protect_secret` / `unprotect_secret` | DPAPI input buffer is a temporary; the pointer can dangle before `CryptProtectData` / `CryptUnprotectData`. |
| R05 | Medium | Undo | SOURCE-OBSERVED + CONCRETE-REPRO-PATH | `misora.py:9912-9928` `on_undo` | A mid-batch `_apply_delta` `False` leaves earlier reverses applied and does not put the op back. |
| R06 | Medium | Search navigation | SOURCE-OBSERVED + EDGE-CASE | `ui/mixins/search_replace.py:696-723` `_select_result_index` | Failed `open_file` is ignored, then the other file's box index is applied to the still-active document. |

## 3. Finding cards

### R01 — Open v2 script Replace All desyncs the editor and the next save clobbers disk

**Exact location:** `misora.py:9612-9716` and `misora.py:9722-9832` (`MisoraApp.on_replace_all`), contrasted with `misora.py:10148-10214` (`_sync_open_text_after_disk_restore`).

**Code evidence:**

```9695:9715:misora.py
                    else:
                        decoded = read_text_file_strictly(fpath)
                        old_txt = decoded.text
                        if matcher(old_txt):
                            new_txt, _ = self._apply_compiled_replacement(...)
                            ...
                            write_atomic_utf8(fpath, new_txt, encoding=decoded.encoding)
                            per_file_deltas.append((str(fpath), old_txt, new_txt))
```

```9824:9832:misora.py
                    else:
                        new_txt = item[2]
                        entry["plain_text"] = new_txt
                        entry["dirty"] = False
                        entry["stale_disk_diverged"] = False
                        self._record_saved_checkpoint(open_k, None, plain_text=new_txt)
                        if open_k == active_k:
                            self._plain_text_content = new_txt
                            self.is_dirty = False
```

Bundle hits reload `entry["doc"]`. Plain hits do not. Undo already knows v2 must be reparsed:

```10154:10156:misora.py
        if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
            try:
                v2_doc = StoryDocument.from_v2_text(text_to_set)
```

**Concrete trigger:**

1. Open a `#!priconne-story` `.txt` (cache has `doc`, not a plain buffer).
2. Scope = Folder or Project, Replace All a string that exists on disk.
3. The file is not `.unity3d`/`.asset`, so the raw-text branch runs and the disk file is updated.
4. Refresh only assigns `plain_text` and sets `dirty = False`. `entry["doc"]` and `current_doc` stay the pre-replace AST.
5. `_update_views` paints `current_doc`, so the editor still shows the old lines while status says the replace worked.
6. Any later `on_save` takes the v2 branch and writes `current_doc.to_v2_text()` over the replaced file. Close prunes that file's undo (`close_file` → `prune_file`), so the replace is gone.

Search makes this worse: with **Include Bundles** defaulting on (`ui/mixins/chrome.py:738`), an open v2 doc is snapshotted as a `StoryDocument` and searched as clean box text (`core/search_engine.py:302-303`). Replace All still matches the raw file, not that snapshot.

**Real impact:** Silent editor/disk split. Next save deletes the replace. If the tab was dirty and the user confirmed "overwrite unsaved changes", the in-memory AST is still what gets saved. Undo can repair it only until the tab is closed.

**Minimal fix direction:** For any open text entry whose `doc` is a v2 script, do not assign `plain_text` and clear dirty. Call the same path as `_sync_open_text_after_disk_restore` (reparse, remap locks/JP keys, swap `current_doc` if active). If reparse fails, set `stale_disk_diverged` and leave dirty set.

### R02 — Project Replace All walks a different tree than Project Search

**Exact location:** `ui/mixins/search_replace.py:45-80` (`_resolve_project_search_roots`) and `ui/mixins/search_replace.py:252-257`; `misora.py:9433-9469` (`on_replace_all`).

**Code evidence:**

```61:71:ui/mixins/search_replace.py
        for base in sub_bases:
            if base.is_dir():
                t_dir = base / "Text"
                r_dir = base / "RedirectedResources"
                roots = []
                if t_dir.is_dir():
                    roots.append(t_dir)
                if r_dir.is_dir():
                    roots.append(r_dir)
                if roots:
                    return roots
```

```9433:9469:misora.py
            else:
                target_roots = list(self.xuat_search_roots)
                active_proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
                if active_proj and active_proj.exists():
                    text_dir = active_proj / "Text"
                    root = text_dir if text_dir.exists() else active_proj
                    if root not in target_roots:
                        target_roots.insert(0, root)
            ...
                    if inc_bdl:
                        for pat in ("*.unity3d", "*.asset"):
                            for f in root_p.rglob(pat):
                    if inc_txt:
                        for f in root_p.rglob("*.txt"):
```

`_set_project_folder` (`misora.py:2147-2153`) points `xuat_search_roots` only at a Text directory.

**Concrete trigger:**

- Project folder = `.../BepInEx/Translation/en` (both `Text` and `RedirectedResources` exist). Find in Files searches both. Replace All only sees `xuat_search_roots` plus `en/Text`. RedirectedResources hits are never written.
- Project folder = a game root that has `BepInEx/Translation/en/Text` but no `<root>/Text`. Search stays under `en/Text` and `en/RedirectedResources`. Replace All inserts the whole project root because `active_proj/Text` is missing, then `rglob`s every `*.txt` / `*.unity3d` / `*.asset` under that root.

**Real impact:** Either a silent partial replace, or writes outside the translation tree (other bundles and text files under the game folder).

**Minimal fix direction:** Build Replace All's project roots with `_resolve_project_search_roots` only. Do not fall back to `rglob(active_proj)` when a Text directory exists deeper in the tree.

### R03 — Replace Next flattens multi-segment boxes

**Exact location:** `misora.py:9151-9199` (`on_replace_next`); collapse implementation `core/story_ast.py:704-718` (`StoryDocument.inject_box`). Replace All already avoids this via `_replace_box_preserving_segments` (`misora.py:9011-9078`, called at `9293`).

**Code evidence:**

```9163:9167:misora.py
                    new_tx, _ = self._apply_compiled_replacement(
                        box.clean_text, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=1
                    )
                    try:
                        self.current_doc.inject_box(self.current_box_idx, None, new_tx)
```

```704:712:core/story_ast.py
        else:
            core = converted_text.rstrip("\r\n\v\f\x85\u2028\u2029")
            ...
            target_idx = next((k for k, s in enumerate(segs) if s.raw.strip()), 0)
            for k, seg in enumerate(segs):
                rec = seg.record
                seg_text = (core if k == target_idx else fill) + (tail if k == len(segs) - 1 else "")
```

`fill` defaults to `""`. Consecutive same-speaker `print` records are one box with `len(segs) > 1` (`core/story_ast.py:382-393`).

**Concrete trigger:**

1. Open a bundle whose current box has two or more segments.
2. Page view, Replace (not Replace All) on a hit in `clean_text`.
3. `inject_box` without `seg_texts` copies the whole flat string into the first non-empty segment and blanks the others.
4. Save writes that flattened command list.

Undo can still restore `old_seg_texts` captured before the inject (`9162`, `9189-9190`) until the user saves or closes. Redo stores the already-flattened `new_seg_texts`.

**Real impact:** Pause/line segmentation is destroyed on the common Replace key. Replace All was fixed not to do this; Replace Next was not.

**Minimal fix direction:** Call `_replace_box_preserving_segments` for the current box (count 1 if you add a limit). Record `old_seg_texts` / `new_seg_texts` as `game_to_xuat(...)`, matching Replace All, so undo does not pass raw game text back through `xuat_to_game`.

### R04 — DPAPI blobs point at a buffer that nothing owns

**Exact location:** `core/security.py:46-66` `protect_secret`; same pattern `core/security.py:96-109` `unprotect_secret`.

**Code evidence:**

```46:66:core/security.py
        raw_bytes = plaintext.encode("utf-8")
        in_blob = _DATA_BLOB(
            len(raw_bytes),
            ctypes.cast(ctypes.create_string_buffer(raw_bytes), ctypes.POINTER(ctypes.c_byte))
        )
        out_blob = _DATA_BLOB()
        ok = ctypes.windll.crypt32.CryptProtectData(
            ctypes.byref(in_blob),
            ...
        )
```

The `create_string_buffer` result is not stored. After that statement, only the raw pointer inside `_DATA_BLOB` remains. `CryptProtectData` runs on the next line.

**Concrete trigger:** Save or load an MTL API key on Windows while that temporary is collected before the crypt call (more likely under memory pressure). `CryptProtectData` then reads freed bytes. Failure raises `DPAPISecurityError` and refuses the save. Success can persist garbage that `CryptUnprotectData` cannot decrypt; `unprotect_secret` then keeps the ciphertext and the key looks wiped (`core/security.py:115-128`).

**Real impact:** Intermittent key-save failure or a config entry that will not decrypt. Not a logic error on every call; CPython usually keeps the temp alive long enough.

**Minimal fix direction:** Bind the buffer to a local that stays alive until `CryptProtectData` / `CryptUnprotectData` returns, then `LocalFree` the output blob as you already do.

### R05 — Failed undo in the middle of a batch is not atomic

**Exact location:** `misora.py:9912-9928` `on_undo` (redo mirror `9973-9989`).

**Code evidence:**

```9912:9928:misora.py
        applied_count = 0
        try:
            for delta in reversed(op.deltas):
                if self._apply_delta(delta, reverse=True, refresh_ui=False) is False:
                    if applied_count == 0:
                        self._restore_failed_undo_op(cur_fp, op, was_undo=True)
                    ...
                    return
                applied_count += 1
```

`_apply_delta` returns `False` for a bad box index, a segment-count mismatch, or `_ensure_delta_target_active` failing (`misora.py:10240-10266`, `10043-10061`). `pop_undo` has already moved the op onto the redo stack (`core/undo_journal.py:304-312`).

**Concrete trigger:**

1. One undo op contains several `BoxEditDelta`s (Replace All in the current file, MTL Apply All).
2. The first reverse `inject_box` succeeds.
3. A later delta returns `False` (segment count changed, target file will not activate).
4. `applied_count > 0`, so `_restore_failed_undo_op` is skipped. Earlier boxes stay reverted; later boxes stay new. The whole op sits on the redo stack.

**Real impact:** Split document. Redo reapplies every delta in the op, including boxes the user has touched since the partial undo, until a newer `record()` clears the redo stack.

**Minimal fix direction:** On `False` or exception after `applied_count > 0`, replay the deltas already reversed back to their forward state, then always `_restore_failed_undo_op`. Do not leave a half-applied op on the redo stack.

### R06 — Search jump applies another file's box index if open fails

**Exact location:** `ui/mixins/search_replace.py:696-723` `SearchReplaceMixin._select_result_index`. `open_file` returns `False` at `misora.py:4084-4086` and `4142-4145`.

**Code evidence:**

```696:723:ui/mixins/search_replace.py
        if not self.current_file_path or self.current_file_path != res.file_path:
            self.open_file(res.file_path)
        ...
        if res.box_index is not None and self.current_doc:
            self.current_box_idx = res.box_index
            ...
                self._update_views()
```

The return value is ignored. Comparison is raw `Path` equality, not `_find_open_doc_key` / `_norm_meta_path_key`. Directory search stores the walk path (`core/search_engine.py:469-487`), while `current_file_path` is resolved (`misora.py:4083`).

**Concrete trigger:**

1. Search a folder, stay on file A.
2. Click a hit in file B whose `open_file` fails (deleted, unreadable bundle, or flush error).
3. The error dialog closes and `current_box_idx` becomes B's index inside A. `_update_views` clamps (`misora.py:4504-4506`), so this is the wrong box, not an `IndexError`.

A same-file hit whose `Path` is not equal to `current_file_path` also calls `open_file` (cache hit, extra flush) before the jump.

**Real impact:** Wrong box selected after a failed open. No write, but easy to edit the wrong line afterward.

**Minimal fix direction:** Compare with `_norm_meta_path_key`. If `open_file` returns `False`, return before touching `current_box_idx`.

## 4. Checked and found clean

- **Search worker vs Tk:** `_run_background_search` uses `post_progress` (`ui/widgets.py:870-882`), which only stores under a lock. UI updates stay on `_process_search_queue` via `after`.
- **Bounded search queue:** `search_queue` maxsize 2048 (`misora.py:646`). `_put_queue_cancellable` in the mixin matches `misora.py:216-235` and returns on cancel instead of blocking forever. Stale `search_seq` batches are dropped (`search_replace.py:477-478`).
- **Bundle Replace All refresh and v2 undo:** Bundle rows reload `entry["doc"]` and dispose the old Unity env (`misora.py:9730-9816`). Undo/redo text restore does reparse `#!priconne-story` (`_sync_open_text_after_disk_restore`). The hole is only the forward text refresh in R01.
- **Mixin MRO:** No `MisoraApp` method name collides with a mixin method. `python misora.py` is `__main__`; `ui/legacy_seam.py` does resolve that. Dialog copies that only look at `sys.modules["misora"]` still have matching local fallbacks for `_get_box_uid` / hash / backup paths, so that seam is not currently a behavior split.
- **MTL result identity:** `_poll_mtl_drawer_queue` and `_poll_mtl_queue` drop results unless doc id, path, box uid, source hash, and request seq still match (`misora.py:11699-11735`, `mtl_drawer.py:788-842`). `translate_async` only queues; it does not touch widgets (`core/mtl_engine.py:377-407`).