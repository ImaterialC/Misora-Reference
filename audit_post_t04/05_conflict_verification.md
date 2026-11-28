# MISORA POST-T-04 — CONFLICT & P0/P1 VERIFICATION

- **Repo:** `D:\Misora-Editor` (100% READ-ONLY; `py -3.12 -B` only)
- **HEAD:** `8affb7c53b6af6047ace423c7e4d830a978eb644`

---

## 1. CONFLICT #1 (`MAP-005` — GeminiNeon P0 vs Qwen4Max S1)

### Verbatim `core/story_ast.py:450-488` (`_get_box_record_span`)

```python
450:                 self.records.append(Record(cmd_id=32, cmd_name="cmd_32", args=[subtitle]))
451: 
452:         # Rebase box projection so segment pointers remain strictly valid
453:         self._rebuild_boxes()
454: 
455:     def _get_box_record_span(self, box: Box) -> Tuple[int, int, Optional[Record]]:
456:         """
457:         Return (start_idx, end_idx, voice_record) in self.records for box.
458:         start_idx points to the attached preceding voice cue (if present) or first segment record.
459:         end_idx points to the last segment record (inclusive).
460:         """
461:         if not box.segs:
462:             return 0, 0, None
463:         first_seg_uid = box.segs[0].record.uid
464:         last_seg_uid = box.segs[-1].record.uid
465:         first_seg_idx = next((i for i, r in enumerate(self.records) if r.uid == first_seg_uid), 0)
466:         last_seg_idx = next((i for i, r in enumerate(self.records) if r.uid == last_seg_uid), first_seg_idx)
467: 
468:         start_idx = first_seg_idx
469:         voice_rec = None
470:         for i in range(first_seg_idx - 1, -1, -1):
471:             r = self.records[i]
472:             if r.uid in self.removed_records:
473:                 continue
474:             if (r.cmd_id == 12 and r.args and r.args[0].startswith("vo_")) or (r.cmd_name == "voice" and r.args):
475:                 start_idx = i
476:                 voice_rec = r
477:             break
478: 
479:         return start_idx, last_seg_idx, voice_rec
480: 
481:     def _collapse_duplicate_breakers(self) -> None:
482:         """Prune consecutive duplicate empty tap-breakers (cmd_id == 10 and not args)."""
483:         collapsed: List[Record] = []
484:         last_was_empty_tap = False
485:         for r in self.records:
486:             is_empty_tap = (r.cmd_id == 10 and not r.args)
487:             if is_empty_tap and last_was_empty_tap:
488:                 continue
```

### In-Memory Probe Output (`py -3.12 -B`)

```text
=== 1(a) ===
records: [(9, 'voice', ['vo_001']), (6, 'print', ['Peco', 'A']), (10, 'touch', []), (2, 'bg', ['town'])]
boxes: [('Peco', 'A', 'vo_001')]
=== 1(b) ===
records: [(12, 'touch', ['vo_A']), (2, 'face', ['smile']), (6, 'print', ['Sp', 'World'])]
boxes: [('Sp', 'World', 'vo_A')]
```

### Resolution
- **Case (a):** `delete_boxes([1])` removed only `Record(35, 'tag', ['Narration'])`; `Record(2, 'bg', ['town'])`, `Record(10, 'touch', [])`, and Box 0 `('Peco', 'A', 'vo_001')` all survived intact.
- **Case (b) — Qwen4Max S1 CONFIRMED:** Because `_get_box_record_span` breaks on the first non-removed record preceding `first_seg_idx` (`Record(2, 'face', ['smile'])`), `Record(12, 'touch', ['vo_A'])` is not included in Box 0's deletion span. Deleting Box 0 leaves `vo_A` in place, so the surviving Box `('Sp', 'World')` inherits `voice_cue='vo_A'`.

---

## 2. CONFLICT #2 (`MAP-007` — Mixed CRLF/LF XUAT)

### Verbatim `core/text_encoding.py:120-160`

```python
120:                     utf8_err.object,
121:                     utf8_err.start,
122:                     utf8_err.end,
123:                     f"Strict decoding failed for utf-8, utf-16, and cp932: {utf8_err.reason}"
124:                 ) from utf8_err
125: 
126:     # 4. Detect native newline
127:     if "\r\n" in text:
128:         newline = "\r\n"
129:     elif "\r" in text and "\n" not in text:
130:         newline = "\r"
131:     else:
132:         newline = "\n"
133: 
134:     return DecodedText(
135:         text=text,
136:         encoding=encoding,
137:         has_bom=has_bom,
138:         newline=newline,
139:         bom_bytes=bom_bytes,
140:     )
141: 
142: 
143: def encode_with_metadata(
144:     text: str,
145:     encoding: str = "utf-8",
146:     has_bom: bool = False,
147:     newline: Optional[str] = None,
148: ) -> bytes:
149:     """Encode text strictly, normalizing line endings and prepending BOM if requested."""
150:     if newline is not None:
151:         # Split on any newline variant and rejoin with the target newline
152:         lines = re.split(r"\r\n|\r|\n", text)
153:         text = newline.join(lines)
154: 
155:     norm_enc = encoding.lower().replace("_", "-")
156:     data = text.encode(encoding)
157: 
158:     if has_bom:
159:         if norm_enc in ("utf-8", "utf-8-sig"):
160:             return BOM_UTF8 + data
```

### Verbatim `core/xuat_cleanup.py:360-382`

```python
360: 
361: def is_xuat_file_meaningfully_empty(path_or_text: Union[str, Path]) -> bool:
362:     """Return True if an XUAT file contains no meaningful key=value entries.
363: 
364:     Blank lines, whitespace, comments (#, //, ;), and regex directives (r:, sr:)
365:     do NOT count as meaningful entries.
366:     """
367:     if isinstance(path_or_text, Path):
368:         raw_bytes = _to_long_path(path_or_text).read_bytes()
369:         decoded = detect_encoding_and_decode(raw_bytes)
370:         text = decoded.text
371:         nl = decoded.newline or "\n"
372:         lines = text.split(nl)
373:     else:
374:         lines = re.split(r"\r\n|\r|\n", str(path_or_text))
375: 
376:     for line in lines:
377:         pair = split_xuat_line(line)
378:         if pair and pair[0].strip():
379:             return False
380:     return True
381: 
382: 
```

### Verbatim `core/xunity_sync.py:295-322`

```python
295:                 except Exception:
296:                     continue
297: 
298:                 # Preserve native line endings
299:                 newline = decoded.newline or ("\r\n" if "\r\n" in text else "\n")
300:                 lines = text.split(newline)
301:                 file_modified = False
302:                 new_lines = []
303: 
304:                 for idx, line in enumerate(lines, 1):
305:                     pair = split_xuat_line(line)
306:                     if pair:
307:                         k_part, v_part = pair
308:                         if norm_search(k_part) == norm_target:
309:                             m = SyncMatch(
310:                                 file_path=tf,
311:                                 line_number=idx,
312:                                 raw_key=k_part,
313:                                 old_translation=v_part,
314:                                 new_translation=escaped_new_val,
315:                                 success=True
316:                             )
317:                             # Preserve exact key whitespace, escape value newlines
318:                             line = f"{k_part}={escaped_new_val}"
319:                             file_modified = True
320:                             matches.append(m)
321:                     new_lines.append(line)
322: 
```

### Probe Output (`py -3.12 -B`)

```text
dec1: utf-8 '\r\n' False '# comment\nJP=EN\r\n'
is_xuat_file_meaningfully_empty(Path): True
dec2: utf-8 '\r\n' split: ['a=1', 'b=2\nc=3', '']
```

### Resolution
- **CONFIRMED:** On mixed CRLF/LF input, `detect_encoding_and_decode` sets `newline = "\r\n"` whenever `"\r\n" in text`.
- Both `core/xuat_cleanup.py:372` (`lines = text.split(nl)`) and `core/xunity_sync.py:300` (`lines = text.split(newline)`) split strictly on `decoded.newline` instead of `re.split(r"\r\n|\r|\n", text)` (or `splitlines()`).
- Consequently, `is_xuat_file_meaningfully_empty(Path)` returns `True` (false positive) on `b"# comment\nJP=EN\r\n"` because `'# comment\nJP=EN'` is treated as one comment line, and `b"a=1\r\nb=2\nc=3\r\n"` splits into `['a=1', 'b=2\nc=3', '']`, leaving `b=2\nc=3` unsplit.

---

## 3. HIGH-IMPACT SINGLE-AI FINDINGS (GeminiNeon)

### `MAP-006` — `on_replace_all` `.unity3d` lock check
Verbatim `misora.py:15455-15485`:
```python
15455:                 f"Proceed with replacement?"
15456:             )
15457:             ans = messagebox.askyesno(
15458:                 "Confirm Multi-File Replace All",
15459:                 confirm_msg,
15460:                 default=messagebox.NO,
15461:                 icon=messagebox.WARNING
15462:             )
15463:             if not ans:
15464:                 return
15465: 
15466:             replaced_files_count = 0
15467:             per_file_deltas: List[Any] = []
15468: 
15469:             for fpath in matching_files:
15470:                 try:
15471:                     if fpath.suffix.lower() in (".unity3d", ".asset"):
15472:                         bundle_env = None
15473:                         try:
15474:                             doc, bundle_env, obj, _ = load_bundle_story(fpath)
15475:                             open_k = self._find_open_doc_key(fpath)
15476:                             locked_uids = set()
15477:                             if open_k and open_k in self.open_documents:
15478:                                 locked_uids = set(self.open_documents[open_k].get("locked_box_uids", set()))
15479:                             elif open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
15480:                                 locked_uids = set(getattr(self, "_locked_box_uids", set()))
15481: 
15482:                             modified = False
15483:                             for idx, box in enumerate(doc.boxes):
15484:                                 b_uid = _get_box_uid(box)
15485:                                 if b_uid is not None and b_uid in locked_uids:
```
- **CONFIRMED:** `load_bundle_story(fpath)` (`core/bundle_io.py:107-147`) calls `StoryDocument.from_binary(raw_bytes)`, which constructs fresh `Record` instances with new monotonic `uid`s from `_next_rec_uid = itertools.count(1)` (`core/story_ast.py:79`). `_get_box_uid(box)` (`misora.py:1539-1548`) returns `box.uid` or `box.segs[0].record.uid`, which will never match the previously recorded `locked_box_uids` in `self.open_documents[open_k]` or `self._locked_box_uids`.

### `MAP-008` — Empty-string dialogue roundtrip via `to_v2_text()` / `from_v2_text()`
Probe output (`py -3.12 -B`):
```text
2 [(6, 'print', ['Peco']), (0, 'Other', [])]
```
- **CONFIRMED:** `StoryDocument([Record(6, 'print', ['Peco', ''])])` round-tripped through `from_v2_text(doc.to_v2_text())` drops the empty text argument and produces a spurious `(0, 'Other', [])` record.

### `MAP-012` — `_commit_speaker_edit`
Verbatim `misora.py:12990-13020`:
```python
12990:         # Lock-Before-Unpin (U-02): only release Speaker Pin after lock check passes
12991:         pin_released = False
12992:         if getattr(self, "_is_speaker_pinned", False):
12993:             self._reset_speaker_pin(notify=False)
12994:             pin_released = True
12995: 
12996:         self.undo_journal.record(
12997:             BoxEditDelta(
12998:                 box_index=idx,
12999:                 old_speaker=old_sp,
13000:                 new_speaker=new_sp,
13001:                 old_text=box.clean_text,
13002:                 new_text=cur_tx,
13003:                 file_path=str(self.current_file_path or ""),
13004:                 box_uid=box.uid,
13005:                 source=source,
13006:             ),
13007:             label=f"Rename speaker #{idx + 1}"
13008:         )
13009: 
13010:         try:
13011:             self.current_doc.inject_box(idx, new_sp, cur_tx)
13012:         except Exception as ex:
13013:             self.logger.error("AST", f"Failed to inject speaker rename: {ex}")
13014:             return False
13015: 
13016:         updated_sp = self.current_doc.boxes[idx].speaker
13017:         if self.speaker_var.get() != updated_sp:
13018:             self.speaker_var.set(updated_sp)
13019: 
13020:         self._modified_boxes.add(idx)
```
- **CONFIRMED:** `BoxEditDelta` omits `old_seg_texts` / `new_seg_texts`, and `self.undo_journal.record(...)` (line 12996) executes **before** `self.current_doc.inject_box(idx, new_sp, cur_tx)` (line 13011), so if `inject_box` raises and returns `False`, the undo entry has already been recorded.

### `MAP-018` — `_get_monitor_work_area` ctypes signatures
Verbatim `misora.py:7132-7168`:
```python
7132:     def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:
7133:         """Return (work_left, work_top, work_right, work_bottom) for the monitor containing (x, y)."""
7134:         if sys.platform == "win32" and hasattr(ctypes, "windll"):
7135:             try:
7136:                 class _RECT(ctypes.Structure):
7137:                     _fields_ = [
7138:                         ("left", ctypes.c_long),
7139:                         ("top", ctypes.c_long),
7140:                         ("right", ctypes.c_long),
7141:                         ("bottom", ctypes.c_long),
7142:                     ]
7143: 
7144:                 class _MONITORINFO(ctypes.Structure):
7145:                     _fields_ = [
7146:                         ("cbSize", ctypes.c_ulong),
7147:                         ("rcMonitor", _RECT),
7148:                         ("rcWork", _RECT),
7149:                         ("dwFlags", ctypes.c_ulong),
7150:                     ]
7151: 
7152:                 pt = wintypes.POINT(int(x), int(y))
7153:                 hmon = ctypes.windll.user32.MonitorFromPoint(pt, 2)  # MONITOR_DEFAULTTONEAREST = 2
7154:                 if hmon:
7155:                     mi = _MONITORINFO()
7156:                     mi.cbSize = ctypes.sizeof(_MONITORINFO)
7157:                     if ctypes.windll.user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
7158:                         r = mi.rcWork
7159:                         return (int(r.left), int(r.top), int(r.right), int(r.bottom))
7160:             except Exception:
7161:                 pass
7162:         try:
7163:             sw = int(self.winfo_screenwidth() or 1920)
7164:             sh = int(self.winfo_screenheight() or 1080)
7165:         except Exception:
7166:             sw, sh = 1920, 1080
7167:         return (0, 0, sw, sh)
7168: 
```
- **CONFIRMED:** Both `ctypes.windll.user32.MonitorFromPoint` and `ctypes.windll.user32.GetMonitorInfoW` lack `argtypes` and `restype` declarations (defaulting `restype` to `c_int`, which truncates 64-bit `HMONITOR` handles on 64-bit Windows).

---

## 4. QUICK HYGIENE CHECK

- `git -C D:\Misora-Editor rev-parse HEAD`: `8affb7c53b6af6047ace423c7e4d830a978eb644`
- `git -C D:\Misora-Editor status --short --untracked-files=all`: clean (exit code 0, zero modified/untracked files; `error: daemon terminated` from git fsmonitor daemon)
- `*(1).py` files inside `D:\Misora-Editor` (excluding `.git`): `0` (`[]`)
- `post_pyc_count`: `125`

STOP — VERIFICATION COMPLETE
