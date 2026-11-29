# DRAFT GOVERNANCE UPDATE — `PRE-W1-DOCS` (DOCS-ONLY PREREQUISITE BEFORE WAVE 1)

**Status:** DRAFT FOR PROJECT LEAD SIGN-OFF (Zero code changes, zero version bump — execute as a small docs-only commit on `ImaterialC/Misora-Editor` right before `STAB-W1-01`).

---

## Part 1 — Entries to Append to `docs/project/DECISIONS.md` (After `DEC-16`)

```markdown
### DEC-17 — `StoryDocument.inject_box()` Segment-Count Mismatch Contract (`CQ-01`, Retired `MAP-062`)
- **Decision:** Adopt **Option A1**: keep the existing 3-branch flat-text redistribution fallback **ONLY** when `seg_texts is None`; when `seg_texts is not None` and `len(seg_texts) != len(box.segs)`, **raise `ValueError` BEFORE performing any mutation** to `records`, `box.segs`, `seg.raw`, or dirty state.
- **Prerequisites & Guardrails:**
  1. `STAB-W1-03` (`MAP-016`/`MAP-065`) MUST fix `misora.py:18959` (`new_segs = [new_blk.text]`) BEFORE `STAB-W1-04` activates `DEC-17`.
  2. Run a repo-wide grep for `inject_box(` callers (production + tests) before activation and fix any remaining mismatched caller.
  3. Guard `_apply_delta(BoxEditDelta)` against unexpected external-mutation length mismatches cleanly.

### DEC-18 — Load-Time External Bundle Fingerprint Detection (`MAP-020`, `AGENTS.md §4` & `§6`)
- **Decision:** Adopt **Option B1** in dedicated session `STAB-W1-11`: introduce `FileFingerprint(size, mtime_ns, sha256)` (`NamedTuple`) and zero-TOCTOU sibling `load_bundle_story_with_fingerprint(path)` (keeping legacy 4-tuple `load_bundle_story(path)` as a thin wrapper), plus optional `expected_source_sha256: Optional[str] = None` on `save_bundle_story()` raising `ExternalBundleModifiedError(BundleIOError)` on content-hash mismatch.
- **Guardrails:**
  1. Preserve all 7 existing atomic-write gates and intra-save `(mtime_ns, size)` verification before `os.replace()`.
  2. UI preflight checks `(size, mtime_ns)` fast-path BEFORE `.bak` creation (`misora.py:14046, 14203`) and UnityPy repack, hashing only on metadata change (zero false conflict on mtime-only touch); `save_bundle_story()` authoritatively verifies `expected_source_sha256` directly whenever provided.
  3. Refresh `entry["source_fingerprint"]` on all 6 actual bundle write/reload paths (`open_file`, `on_save`, `_save_document_entry`, F5 reload, Multi-File Replace All, `BulkFileDelta` rollback).
  4. Prompt via existing `messagebox` (*Reload / Overwrite Anyway / Cancel*); *Reload* or *Cancel* returns `False` (`AGENTS.md §6` / multi-document exit-safe). Respect `DEC-21` precedence (no stacked prompts).

### DEC-19 — `_clearable_xuat_sets()` Ineligible/Orphan Clearing & User Visibility (`MAP-060`)
- **Decision:** Adopt **Option C1**: preserve the S11b2 clearing contract (`(succeeded | unmatched) | ineligible/orphan` cleared; `conflict_skipped` / `freshness_failed` / `io_failed` never cleared as succeeded) AND surface a single deduplicated `meta["ineligible_box_count"]` non-blocking status-bar suffix + structured `INFO` log per Save whenever `ineligible_box_count > 0` and XUAT Sync is enabled. Guard empty/Box-0 fallback (`misora.py:14083`) so Box 0 / empty documents never emit false skipped notices.

### DEC-20 — Wave 3 Dead-Code Verification Gate (`MAP-050`..`MAP-056`, `STAB-EXTRA-03`)
- **Decision:** Reaffirm **`VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`**. Wave 3 remains strictly verification-only until a separate Project Lead post-Wave-2 charter authorizes any removal, and dead-code deletion MUST NEVER be mixed into bugfix commits. Permanently protect test-only APIs (`has_jp_key`, `clear_icon_cache`, `find_and_update`, `clone_boxes`) and LIVE function `build_xuat_index_async` (`core/xuat_index.py:488`).

### DEC-21 — `stale_disk_diverged` Save-Guard Semantics & Prompt Precedence (`MAP-011`, `MAP-012`, `MAP-013`)
- **Decision:** When Multi-File Replace All (`STAB-W1-01`) or `BulkFileDelta` Undo/Redo rollback (`STAB-W1-08`) writes/restores a bundle on disk while in-memory AST reload fails, set `entry["stale_disk_diverged"] = True`. On subsequent `on_save()` / `_save_document_entry()`, evaluate `stale_disk_diverged` **BEFORE** `DEC-18` `source_fingerprint` and prompt via existing `messagebox` (*Reload from Disk* / *Overwrite Disk with Stale Memory* / *Cancel*, defaulting to *Cancel* / returning `False`). On confirmed Overwrite, clear `stale_disk_diverged`, skip the redundant `DEC-18` prompt for that Save attempt, and refresh `source_fingerprint`.
```

---

## Part 2 — Targeted Errata & Additions for `docs/project/OPEN_ISSUES.md` (§K)

1. **`MAP-054` LIVE Erratum:** Note explicitly in `§K.4` that `core/xuat_index.py:488 build_xuat_index_async` is **LIVE** (imported in `misora.py:72, 134`) and excluded from dead-code candidates (without modifying immutable `audit_post_t04/`).
2. **`MAP-025` Live Target Erratum:** Note explicitly in `§K.2` that `clone_boxes` (`core/story_ast.py:942-963`) is test-only (zero production callers); the live provenance path is `insert_box` / `_records_from_snapshot` (`core/story_ast.py:679-710`) + `misora.py:9783-9786, 11105, 11437, 11662`.
3. **`MAP-022`, `MAP-028`, `MAP-035`, `MAP-061`, `MAP-045` Source-Verified Dispositions:**
   - `MAP-022`: confirmed test-only API (`P4` parity, protected).
   - `MAP-028`: cross-doc UID collision dismissed (monotonic UIDs); unregister-on-close/reload cache hygiene only.
   - `MAP-035`: `Box.__deepcopy__` raises `TypeError` by design (`BoxSnapshot` used); close via 1 isolation guard test.
   - `MAP-061`: `_on_app_exit` flush-failure abort is `AGENTS.md §6` compliant; optional UX log only.
   - `MAP-045`: exact count is 5 source lines / 6 `winfo_ismapped()` call expressions (`L13756` has 2 calls).
4. **3 Non-MAP Findings (`SPLIT-SOURCE RULE`):** Register `STAB-EXTRA-01` (single-file Replace All `misora.py:15268-15315`), `STAB-EXTRA-02` (`misora_config.json.tmp` orphan `misora.py:3090-3092`), and `STAB-EXTRA-03` (no-op `finally` `misora.py:22447-22450`) cleanly outside the 58 canonical `MAP-*` slots.
