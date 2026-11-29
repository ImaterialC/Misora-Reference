# CONSENSUS CONTRACT & POLICY DECISIONS (PENDING FORMAL RECORDING AS `DEC-17..21` BEFORE WAVE 1)

All **4** core contract/policy decisions (`DEC-17..20`) reached **unanimous reviewer consensus**, and **1 additional governance decision (`DEC-21`)** is added per Claude's v2 audit for `stale_disk_diverged` Save-blocking semantics.

> **Governance Prerequisite:** As of Repo A `6176c162`, `docs/project/DECISIONS.md` ends at `DEC-16`. These decisions are **NOT yet recorded in Repo A**. Project Lead MUST formally approve and record `DEC-17..21` in `docs/project/DECISIONS.md` before any Wave 1 execution charter is issued.

---

## Decision A (`DEC-17`) — `CQ-01` (Retired `MAP-062` Slot): `StoryDocument.inject_box()` Segment-Count Mismatch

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
  2. **Strict Prerequisite Ordering (`STAB-W1-03` BEFORE `STAB-W1-04`):** `misora.py:18959` (`_show_paste_preview_and_apply`) currently constructs `new_segs = [new_blk.text]` (length `1`) on multi-segment boxes (`len(segs) >= 2`). It MUST be fixed in `STAB-W1-03` BEFORE activating A1 in `STAB-W1-04`.
  3. **Repo-Wide Caller Grep Pre-Gate:** Before coding `STAB-W1-04`, grep all `inject_box(` callers (production + tests); fix any remaining mismatched caller (never weaken A1 to a warning that continues mutating).
  4. **Defensive Guard in `_apply_delta(BoxEditDelta)`:** Guard unexpected `target_segs` mismatch with structured logging and controlled abort/handling; update `inject_box()` docstring warning multi-segment callers to pass `seg_texts`.

---

## Decision B (`DEC-18`) — Canonical `MAP-020`: Load-Time External Bundle Fingerprint

- **Location:** `core/bundle_io.py:204-205, 300-303` (`load_bundle_story` / `save_bundle_story`) & `misora.py` Open/Save/Replace/Rollback paths
- **Consensus Ruling:** **OPTION B1 — Zero-TOCTOU load-time `FileFingerprint` + authoritative `expected_source_sha256` check inside `save_bundle_story()` + `ExternalBundleModifiedError(BundleIOError)` in dedicated session `STAB-W1-11`.**
- **Exact Interface & Responsibility Split (Zero Ambiguity):**
  1. **Typed Fingerprint (`NamedTuple`):**
     ```python
     class FileFingerprint(NamedTuple):
         size: int
         mtime_ns: int
         sha256: str
     ```
  2. **Zero-TOCTOU Load Sibling (Keeping Legacy 4-Tuple Wrapper Intact):**
     - Add `load_bundle_story_with_fingerprint(path) -> Tuple[StoryDocument, Any, Any, str, FileFingerprint]` which captures `FileFingerprint` from the exact bytes opened/loaded so Open-time TOCTOU cannot fingerprint newer bytes than loaded.
     - Keep `load_bundle_story(path) -> Tuple[StoryDocument, Any, Any, str]` as a thin wrapper preserving 100% compatibility with existing callers and tests.
  3. **Two-Layer Conflict Verification (UI Fast-Path + Authoritative Save Boundary):**
     - **Layer 1 — Caller / UI Preflight (BEFORE `.bak` creation at `misora.py:14046, 14203` and BEFORE UnityPy repack):** Compare current disk `(size, mtime_ns)` against stored `entry["source_fingerprint"]`; if unchanged, fast-path proceed; if `(size, mtime_ns)` differs (e.g., AV or cloud sync touching mtime), hash live disk bytes and raise `ExternalBundleModifiedError` ONLY if `live_sha256 != stored.sha256` (zero false conflict on mtime-only touch; zero orphan `.bak` on Cancel).
     - **Layer 2 — Authoritative Boundary inside `save_bundle_story(..., expected_source_sha256: Optional[str] = None)`:** Whenever `expected_source_sha256 is not None`, `save_bundle_story()` ITSELF verifies the current source file SHA-256 directly before repack/write (never trusting UI-only preflight), raising `ExternalBundleModifiedError(BundleIOError)` on mismatch. Existing 7-gate atomic write and intra-save `(mtime_ns, size)` check right before `os.replace()` remain 100% intact (`AGENTS.md §4`).
  4. **Exact 6 Self-Write/Reload Refresh Paths:** Refresh `entry["source_fingerprint"]` on all 6 actual `.unity3d` write/reload paths: `open_file()`, `on_save()`, `_save_document_entry()`, F5 reload, Multi-File Replace All (`STAB-W1-01`), and `BulkFileDelta` Undo/Redo rollback (`STAB-W1-08`). *(No `.unity3d` Save As exists in `misora.py`.)*
  5. **Feature-Freeze UI & Multi-Document Exit Safety (`AGENTS.md §6` / `F-GPT-03`):**
     - Prompt via existing `messagebox` (no new custom dialog) offering *Reload from Disk / Overwrite Anyway / Cancel*.
     - *Cancel* or *Reload* MUST return `False` from `on_save()` / `_save_document_entry()`, preventing unsafe close of that document.
     - **Multi-Document `_on_app_exit()` Contract:** When closing multiple dirty documents on app exit, if Document A encounters a conflict and the user picks *Cancel* or *Reload*, app exit is aborted cleanly (per `AGENTS.md §6`) while other dirty documents remain independently intact and selectable (no silent discard, no silent corruption of Document B, and clear per-document handling). *Overwrite Anyway* retries with `expected_source_sha256=None` (still protected by intra-save check) and refreshes `source_fingerprint` from the newly written bytes.

---

## Decision C (`DEC-19`) — Canonical `MAP-060`: `_clearable_xuat_sets()` Ineligible/Orphan Clearing

- **Location:** `misora.py:13854-13874` (`_clearable_xuat_sets()`, folding at `L13866` & `L13868`)
- **Consensus Ruling:** **OPTION C1 — Keep S11b2 clearing logic intact + add deduplicated non-blocking UX/log visibility for skipped ineligible boxes.**
- **4 Mandatory Guardrails:**
  1. Preserve S11b2 contract (`tests/test_v15_s11b2_xuat_batch_sync.py::test_probe_3` part `(e)` passes untouched). Never clear `conflict_skipped`, `freshness_failed`, or `io_failed` as succeeded.
  2. Track a single unique `meta["ineligible_box_count"]` (NEVER sum `len(ineligible_uids) + len(ineligible_indices)`).
  3. Emit one structured `INFO` log and one concise status-bar suffix per Save ONLY when `ineligible_box_count > 0` AND XUAT Sync is enabled, clearly separating `updated`, `unmatched`, and `skipped (no JP source key / ineligible)`.
  4. Guard fallback `boxes_to_sync = [self.current_box_idx]` (`misora.py:14083`) with `if self.current_doc.boxes and not getattr(self, "is_box0_active", False)` so saving an empty doc or Box 0 never emits a false `"1 skipped"` notice. Execute in `STAB-W1-09` AFTER provenance fixes (`MAP-025/026/029`).

---

## Decision D (`DEC-20`) — Wave 3 Dead Code Scope Policy (`MAP-050`..`MAP-056`, `STAB-W3-01`)

- **Consensus Ruling:** **CONFIRMED — `KEEP STRICTLY GATED / SEPARATE POST-WAVE-2 CHARTER` (`VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`).**
- **Mandatory Guardrails:**
  1. Zero deletion authorized in this pack; dead-code removal MUST NEVER be mixed into bugfix commits.
  2. Canonical Wave 3 ledger errata: `MAP-052` = permanently protected test-only symbols (`has_jp_key`, `clear_icon_cache`); `MAP-054` = passive helpers (`DEF-10`; **`build_xuat_index_async` REMOVED because it is LIVE / imported at `misora.py:72, 134`** — record erratum in `OPEN_ISSUES.md §K.4` without touching immutable `audit_post_t04/`); `MAP-055` = `apply_ngui_wrapper` (`DEF-10`); `MAP-056` = doc erratum `489 test_* / 12 production = 501`; `STAB-EXTRA-03` = no-op `finally` (`misora.py:22447-22450`).
  3. Fresh `git grep -w` gate (production, `tests/`, `.bat`, dynamic `getattr`/`after`/`bind`/`command=`, including `row_replace` and `clear_jp_keys`) required before any future deletion charter.
  4. Add permanent guard test protecting `has_jp_key`, `clear_icon_cache`, `find_and_update` (`MAP-022`), and `clone_boxes`.

---

## Decision E (`DEC-21`) — `stale_disk_diverged` Save-Guard Semantics (`STAB-W1-01` & `STAB-W1-08`)

- **Context:** When Multi-File Replace All (`MAP-011`) or `BulkFileDelta` Undo/Redo (`MAP-012`/`MAP-013`) updates or restores a bundle on disk, yet reloading the open in-memory AST fails, disk and memory have diverged. Blocking silent `on_save()` changes Save semantics and therefore requires an explicit decision record.
- **Recommended Ruling (`E1`):** Set `entry["stale_disk_diverged"] = True` when post-write/post-rollback in-memory reload fails. When `stale_disk_diverged` is `True`, `on_save()` and `_save_document_entry()` MUST prompt via existing `messagebox` (requiring explicit *Reload from Disk* or *Overwrite Disk with Stale Memory* confirmation, defaulting to *Cancel* / returning `False`) so a user can NEVER silently overwrite disk with stale memory. Clear `stale_disk_diverged` only after a successful reload or confirmed overwrite.
