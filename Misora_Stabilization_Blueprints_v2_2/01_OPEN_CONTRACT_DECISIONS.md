# CONSENSUS CONTRACT & POLICY DECISIONS (PENDING FORMAL RECORDING AS `DEC-17..21` BEFORE WAVE 1)

All **4** core contract/policy decisions (`DEC-17..20`) reached **unanimous reviewer consensus**, plus **`DEC-21`** for `stale_disk_diverged` Save-guard semantics and explicit `DEC-21` -> `DEC-18` prompt precedence. Ready-to-paste ledger text is provided in `07_DEC17_TO_DEC21_AND_LEDGER_DRAFT.md`.

> **Governance Prerequisite:** As of Repo A `6176c162`, `docs/project/DECISIONS.md` ends at `DEC-16`. Project Lead MUST formally approve and record `DEC-17..21` in `docs/project/DECISIONS.md` (`PRE-W1-DOCS`, docs-only, no version bump) before any Wave 1 execution charter is issued.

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
  1. **Validate BEFORE Any Mutation:** Length check runs before mutating `records`, `box.segs`, `seg.raw`, or dirty state (zero partial mutation on `ValueError`).
  2. **Strict Prerequisite Ordering (`STAB-W1-03` BEFORE `STAB-W1-04`):** `misora.py:18959` (`_show_paste_preview_and_apply`) currently constructs `new_segs = [new_blk.text]` (length `1`) on multi-segment boxes; it MUST be fixed in `STAB-W1-03` BEFORE activating A1 in `STAB-W1-04`.
  3. **Repo-Wide Caller Grep Pre-Gate:** Before coding `STAB-W1-04`, grep all `inject_box(` callers (production + tests); fix any remaining mismatched caller (never weaken A1 to a warning that continues mutating).
  4. **Defensive Guard in `_apply_delta(BoxEditDelta)`:** Guard unexpected `target_segs` mismatch with structured logging and controlled abort/handling; update `inject_box()` docstring warning multi-segment callers to pass `seg_texts`.

---

## Decision B (`DEC-18`) — Canonical `MAP-020`: Load-Time External Bundle Fingerprint

- **Location:** `core/bundle_io.py:204-205, 300-303` (`load_bundle_story` / `save_bundle_story`) & `misora.py` Open/Save/Replace/Rollback paths
- **Consensus Ruling:** **OPTION B1 — Zero-TOCTOU load-time `FileFingerprint` + authoritative `expected_source_sha256` check inside `save_bundle_story()` + `ExternalBundleModifiedError(BundleIOError)` in dedicated session `STAB-W1-11`.**
- **Exact Interface & Guardrails:**
  1. **Typed Fingerprint (`NamedTuple`):** `FileFingerprint(size: int, mtime_ns: int, sha256: str)`.
  2. **Zero-TOCTOU Load Sibling (Legacy 4-Tuple Preserved):** Add `load_bundle_story_with_fingerprint(path) -> Tuple[StoryDocument, Any, Any, str, FileFingerprint]` capturing `FileFingerprint` from the exact bytes opened/loaded; keep `load_bundle_story(path)` as a thin 4-tuple wrapper.
  3. **Two-Layer Conflict Check:**
     - **Layer 1 (UI Preflight BEFORE `.bak` at `misora.py:14046, 14203` & BEFORE repack):** Fast-path compare `(size, mtime_ns)` against stored `entry["source_fingerprint"]`; only hash disk bytes if metadata differs, raising `ExternalBundleModifiedError` ONLY if content SHA-256 differs (zero false conflict on mtime-only touch; zero orphan `.bak` on Cancel).
     - **Layer 2 (Authoritative Boundary inside `save_bundle_story(..., expected_source_sha256: Optional[str] = None)`):** Independently verifies live source file SHA-256 before repack/write whenever `expected_source_sha256 is not None`, preserving all 7 existing atomic-write gates and intra-save `(mtime_ns, size)` check right before `os.replace()` (`AGENTS.md §4`).
  4. **Exact 6 Self-Write/Reload Refresh Paths:** `open_file()`, `on_save()`, `_save_document_entry()`, F5 reload, Multi-File Replace All (`STAB-W1-01`), and `BulkFileDelta` Undo/Redo rollback (`STAB-W1-08`).
  5. **Precedence with `DEC-21` (No Stacked Prompts):** In `on_save()` / `_save_document_entry()`, evaluate `stale_disk_diverged` (`DEC-21`) **FIRST**. If the user already handled `stale_disk_diverged` via *Reload* (returning `False`) or *Confirmed Overwrite* (passing `expected_source_sha256=None` on that single save attempt), **skip** the redundant `source_fingerprint` prompt for that Save attempt so the user never faces two stacked dialogs.
  6. **Feature-Freeze UI & Multi-Document Exit Safety (`AGENTS.md §6` / `F-GPT-03`):** Existing `messagebox` (*Reload / Overwrite Anyway / Cancel*). *Cancel* or *Reload* returns `False` from `on_save()`/`_save_document_entry()`. In multi-document `_on_app_exit()`, conflict Cancel/Reload on Doc A aborts exit cleanly (`AGENTS.md §6`) while keeping other open dirty documents independently intact without silent loss or corruption.

---

## Decision C (`DEC-19`) — Canonical `MAP-060`: `_clearable_xuat_sets()` Ineligible/Orphan Clearing

- **Location:** `misora.py:13854-13874` (`_clearable_xuat_sets()`, folding at `L13866` & `L13868`)
- **Consensus Ruling:** **OPTION C1 — Keep S11b2 clearing logic intact + add deduplicated non-blocking UX/log visibility for skipped ineligible boxes.**
- **4 Mandatory Guardrails:**
  1. Preserve S11b2 contract (`tests/test_v15_s11b2_xuat_batch_sync.py::test_probe_3(e)` passes untouched). Never clear `conflict_skipped`, `freshness_failed`, or `io_failed` as succeeded.
  2. Track a single unique `meta["ineligible_box_count"]` (NEVER sum `len(ineligible_uids) + len(ineligible_indices)`).
  3. Emit one structured `INFO` log and one concise status-bar suffix per Save ONLY when `ineligible_box_count > 0` AND XUAT Sync is enabled.
  4. Guard fallback `boxes_to_sync = [self.current_box_idx]` (`misora.py:14083`) with `if self.current_doc.boxes and not getattr(self, "is_box0_active", False)` so saving an empty doc or Box 0 never emits a false `"1 skipped"` notice.

---

## Decision D (`DEC-20`) — Wave 3 Dead Code Scope Policy (`MAP-050`..`MAP-056`, `STAB-W3-01`)

- **Consensus Ruling:** **CONFIRMED — `KEEP STRICTLY GATED / SEPARATE POST-WAVE-2 CHARTER` (`VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`).**
- **Mandatory Guardrails:**
  1. Zero deletion authorized here; dead-code removal MUST NEVER mix with bugfix commits.
  2. Canonical Wave 3 errata: `MAP-052` = permanently protected test-only symbols (`has_jp_key`, `clear_icon_cache`); `MAP-054` = passive helpers (`DEF-10`; **`build_xuat_index_async` REMOVED because it is LIVE / imported at `misora.py:72, 134`**); `MAP-055` = `apply_ngui_wrapper` (`DEF-10`); `MAP-056` = doc erratum `489 test_* / 12 production = 501`; `STAB-EXTRA-03` = no-op `finally` (`misora.py:22447-22450`).
  3. Fresh `git grep -w` gate (production, `tests/`, `.bat`, dynamic `getattr`/`after`/`bind`/`command=`, including `row_replace` and `clear_jp_keys`) required before any future deletion charter.
  4. Protect `has_jp_key`, `clear_icon_cache`, `find_and_update` (`MAP-022`), `clone_boxes`, and LIVE `build_xuat_index_async` with a permanent guard test.

---

## Decision E (`DEC-21`) — `stale_disk_diverged` Save-Guard Semantics & Precedence (`STAB-W1-01` & `STAB-W1-08`)

- **Context:** When Multi-File Replace All (`MAP-011`) or `BulkFileDelta` Undo/Redo (`MAP-012`/`MAP-013`) updates/restores disk while in-memory AST reload fails, disk and memory diverge.
- **Ruling (`E1`):** Set `entry["stale_disk_diverged"] = True` on post-write/post-rollback in-memory reload failure. In `on_save()` / `_save_document_entry()`, check `stale_disk_diverged` **BEFORE** `DEC-18` `source_fingerprint`: prompt via existing `messagebox` (*Reload from Disk* / *Overwrite Disk with Stale Memory* / *Cancel*, defaulting to *Cancel* / returning `False`). If confirmed Overwrite succeeds, clear `stale_disk_diverged = False`, bypass redundant `DEC-18` prompt for that same Save attempt, and refresh `source_fingerprint` from the newly written bytes.
