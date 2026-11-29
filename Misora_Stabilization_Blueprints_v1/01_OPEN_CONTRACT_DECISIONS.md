# LOCKED CONTRACT & POLICY DECISIONS (UNANIMOUS 5/5 REVIEWER CONSENSUS)

All **4** open contract & policy decisions reached **5/5 unanimous consensus** across Claude Sonnet 5.5 High, Gemini Neon High, Qwen, GPT-6-t-mini, and Gemini MCP/Drive. They are consolidated below with every mandatory guardrail ready to be recorded in `docs/project/DECISIONS.md` (`DEC-17`..`DEC-20`) prior to Wave 1 execution.

---

## Decision A — `CQ-01` (Retired `MAP-062` Slot): `StoryDocument.inject_box()` Segment-Count Mismatch

- **Location:** `core/story_ast.py:596-671` (`StoryDocument.inject_box()`)
- **Consensus Ruling:** **OPTION A1 — Strict `ValueError` on explicit length mismatch; retain 3-branch fallback ONLY for `seg_texts=None`.**
- **Exact Contract:**
  ```python
  if seg_texts is not None and len(seg_texts) != len(box.segs):
      raise ValueError(
          f"seg_texts length ({len(seg_texts)}) must match box.segs length ({len(box.segs)})"
      )
  ```
- **4 Mandatory Guardrails:**
  1. **Validate BEFORE Any Mutation:** The length check MUST execute before modifying `records`, `box.segs`, `seg.raw`, or dirty state so a raised `ValueError` leaves the document 100% unchanged.
  2. **Strict Prerequisite Ordering (`STAB-W1-03` BEFORE `STAB-W1-04`):** Production code at `misora.py:18959` (`_show_paste_preview_and_apply`) currently creates `new_segs = [new_blk.text]` (length `1`) on multi-segment boxes (`len(segs) >= 2`), which would crash Redo with `ValueError` under A1. `misora.py:18959` MUST be fixed in `STAB-W1-03` BEFORE activating A1 in `STAB-W1-04`.
  3. **Repo-Wide Caller Grep Pre-Gate:** Before coding `STAB-W1-04`, grep all `inject_box(` callers (production + tests); any remaining legitimate caller with mismatched `seg_texts` MUST be fixed (never weaken A1 to a warning that continues mutating).
  4. **Defensive Guard in `_apply_delta(BoxEditDelta)`:** Guard unexpected `target_segs` mismatch (e.g., after external mutation) with structured logging and controlled abort/handling rather than an unhandled Tk callback traceback; update docstring to warn that multi-segment callers MUST pass `seg_texts` to avoid flattening.

---

## Decision B — Canonical `MAP-020` *(corrected from v1 typo `MAP-022`)*: Load-Time External Bundle Fingerprint

- **Location:** `core/bundle_io.py:204-205, 300-303` (`save_bundle_story` / `load_bundle_story`) & `misora.py` Open/Save/Replace/Rollback paths
- **Consensus Ruling:** **OPTION B1 — Opt-in `expected_source_sha256: Optional[str] = None` + `ExternalBundleModifiedError(BundleIOError)` in its own dedicated session (`STAB-W1-11`).**
- **6 Mandatory Guardrails:**
  1. **Pre-Check Outside 7-Gate Pipeline:** Implement load-time comparison as a pre-check prior to repack/atomic-write (preserving `AGENTS.md §4` 7-gate atomic-write invariants unchanged; keeping intra-save `source_fingerprint` check before `os.replace()`).
  2. **Keep 4-Tuple Return of `load_bundle_story()`:** Do NOT alter `(doc, env, target_obj, target_name)` arity. Add helper `compute_file_sha256(path)` / `capture_file_fingerprint(path) -> (size, mtime_ns, sha256)` called on `open_file()` and stored in `open_documents[path]["source_fingerprint"]`.
  3. **Fast-Path + Content Hash:** Compare `(size, mtime_ns)` first; if either differs (e.g., antivirus or cloud sync touching mtime), compute SHA-256 and raise `ExternalBundleModifiedError(BundleIOError)` ONLY if content SHA-256 actually changed.
  4. **Check Before Backup & Repack:** Perform the load-time conflict check BEFORE creating `.bak` files (`misora.py:14046, 14203`) or repacking UnityPy, so User Cancel leaves zero orphan backups.
  5. **Update Stored Fingerprint on ALL Self-Writes/Reloads:** Refresh `source_fingerprint` after every successful `on_save()`, `_save_document_entry()`, Save As, F5 reload, Multi-File Replace All (`STAB-W1-01`), and `BulkFileDelta` Undo/Redo rollback (`STAB-W1-08`) — preventing false-positive conflicts on subsequent saves.
  6. **Feature-Freeze UI & `AGENTS.md §6` Exit-Save Safety:** Use existing `messagebox` (no new custom dialog) offering *Reload from Disk / Overwrite Anyway / Cancel*. Selecting *Reload* or *Cancel* MUST return `False` from `on_save()` so `close_file()` and `_on_app_exit()` remain 100% compliant with `AGENTS.md §6` (`F-GPT-03`), without trapping the user or aborting saves of other unrelated open files unexpectedly. TOCTOU between check and final write is documented as an accepted residual risk (mitigated by intra-save check).

---

## Decision C — Canonical `MAP-060`: `_clearable_xuat_sets()` Ineligible/Orphan Clearing

- **Location:** `misora.py:13854-13874` (`_clearable_xuat_sets()`, folding at `L13866` & `L13868`)
- **Verified Historical Contract (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`):**
  > `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded | unmatched) | ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry[\"modified_box_uids\"] (fixing the premature entry[\"modified_box_uids\"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."`
- **Consensus Ruling:** **OPTION C1 — Keep S11b2 clearing logic intact + add clear, non-blocking UX/log visibility for skipped ineligible boxes.**
- **4 Mandatory Guardrails:**
  1. **Zero Regression on S11b2 Contract:** Keep `(succeeded | unmatched) | ineligible/orphan` clearing (`tests/test_v15_s11b2_xuat_batch_sync.py::test_probe_3` part `(e)` MUST pass untouched). Never clear `conflict_skipped`, `freshness_failed`, or `io_failed` as succeeded.
  2. **Deduplicated Counter (Avoid Double-Counting):** Do NOT sum `len(ineligible_uids) + len(ineligible_indices)` (both contain the same box). Track a single unique `meta["ineligible_box_count"]` incremented once per ineligible box.
  3. **Concise Non-Blocking Feedback:** Emit one structured `INFO` log and one concise status-bar suffix per Save ONLY when `ineligible_box_count > 0` AND XUAT Sync is enabled, explicitly separating `updated`, `unmatched`, and `skipped (no JP source key / ineligible)`.
  4. **Guard Empty / Box-0 Fallback (`misora.py:14083`):** When `_modified_boxes` is empty, guard fallback `boxes_to_sync = [self.current_box_idx]` with `if self.current_doc.boxes and not getattr(self, "is_box0_active", False)` so saving an empty doc or Box 0 never emits a false `"1 skipped (ineligible)"` notice. Execute `MAP-060` in `STAB-W1-09` AFTER `MAP-025`/`026`/`029` provenance fixes reduce spurious ineligibility.

---

## Decision D — Wave 3 Dead Code Scope Policy (`MAP-050`..`MAP-056`, `STAB-W3-01`)

- **Consensus Ruling:** **CONFIRMED — `KEEP STRICTLY GATED / SEPARATE POST-WAVE-2 CHARTER` (`VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`).**
- **Mandatory Corrections Incorporated in v2:**
  1. Zero code deletion is authorized by this Blueprint Pack; Wave 3 requires a fresh Project Lead charter strictly after Waves 0–2 stabilize, and dead-code removals MUST NEVER be mixed into bugfix commits.
  2. **Canonical IDs Corrected:** `MAP-052` = permanently protected test-only symbols (`has_jp_key`, `clear_icon_cache`); `MAP-053` = 5 obsolete `assets/preview_frames.py` exports (`DEF-10`); `MAP-054` = legacy helpers (`DEF-10`, with **`build_xuat_index_async` REMOVED from dead-code list because it is LIVE / imported at `misora.py:72, 134`**); `MAP-055` = `apply_ngui_wrapper` dead branch (`DEF-10`); `MAP-056` = doc erratum `489 test_* / 12 production = 501` (`RECONCILED-DOC-ERRATUM`); `STAB-EXTRA-03` = no-op `finally` at `misora.py:22447-22450`.
  3. **Mandatory Re-Verification Gate Before Any Future Deletion:** Fresh `git grep -w` at live `HEAD` spanning production, `tests/`, `.bat`, and dynamic dispatch (`getattr`, string names in `after`/`bind`/`command=`), including explicit `git grep -w row_replace` across `tests/` for `MAP-051` and `clear_jp_keys` for `MAP-050`.
  4. **Protection Guard Test:** Protect `has_jp_key`, `clear_icon_cache`, `find_and_update` (`MAP-022`), and `clone_boxes` with an explicit regression test so they cannot be accidentally deleted.
