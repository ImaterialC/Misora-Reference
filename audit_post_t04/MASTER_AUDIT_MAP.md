# Misora Post-T-04 — Master Audit Map (`DOCS-02`)

**Baseline:** `Misora-Editor` `main` @ `8affb7c53b6af6047ace423c7e4d830a978eb644`, `v1.4.15` (product version `1.4.15`; `v1.5.0` `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Archive Repo:** `Misora-Reference` `main` @ `db575a36d5ed95e497ca575735949c1cd40a5761`  
**Scope:** Strictly docs-only reconciliation (`DOCS-02`). **ZERO `.py` edits; ZERO code/STAB/dead-code-removal authorization.**

---

## 1. Permanent `SPLIT-SOURCE RULE`

> **SPLIT-SOURCE RULE:** When a multi-AI audit report or synthesis splits a single code site into multiple distinct failure mechanisms (or when an earlier umbrella/alias ID in `Misora_PostT04_Master_Map_Claude.md` or `05_conflict_verification.md` conflates distinct root causes), each distinct root cause, apply path, undo path, or verification target **MUST** receive its own canonical `MAP-*` entry (e.g., `MAP-016` apply-path flattening vs. `MAP-065` undo-path missing `old_seg_texts`/`new_seg_texts`; `MAP-001` diagnostic umbrella vs. `MAP-004` independent dialog/worker teardown vs. `MAP-007..009` `MisoraApp` Tk-retention candidates). Non-defect contract questions (`CQ-01`, retired `MAP-062` slot) are tracked separately from defect `MAP-*` IDs.

---

## 2. Exact 25-Artifact Immutable Audit Inventory

All 25 pre-existing artifacts in `D:\Reference\Misora-Reference\audit_post_t04\` are **100% immutable**:
- **7 numbered `00..05` files:**
  1. `00_AUDIT_SUMMARY.md`
  2. `00_baseline.txt`
  3. `01_ast_static_report.md`
  4. `02_ruff_report.txt`
  5. `03_vulture_report.txt`
  6. `04_priority_watch_audit.md`
  7. `05_conflict_verification.md`
- **1 scanner script:**
  8. `scan_static_ast.py`
- **17 `Result/` entries = 16 report files (10 `.md` + 6 `.txt`) incl. `Misora_PostT04_Master_Map_Claude.md` derivative synthesis + 1 `Result.zip` archive:**
  9. `Result/ChatGPT-Post T04 Audit Findings.md`
  10. `Result/ChatGPT1.md`
  11. `Result/ChatGPT5.4TerraMax.md`
  12. `Result/Claude.md`
  13. `Result/ClaudeSonnet-5-5.txt`
  14. `Result/GPTCodex5.6TerraH.txt`
  15. `Result/GeminiCarbon.md`
  16. `Result/GeminiNeon.md`
  17. `Result/Grok1.md`
  18. `Result/Meta AI.md`
  19. `Result/Misora_PostT04_Master_Map_Claude.md` *(derivative 15-AI synthesis)*
  20. `Result/Mistral.txt`
  21. `Result/Qwen4Max.txt`
  22. `Result/Qwen4Max2.md`
  23. `Result/Result.zip` *(archive)*
  24. `Result/ZAIAgent.txt`
  25. `Result/ZAIWeb.txt`

Cross-reference: See [05_conflict_verification.md](file:///D:/Reference/Misora-Reference/audit_post_t04/05_conflict_verification.md) for verbatim source extracts and probe outputs on `05 MAP-005`, `05 MAP-006`, `05 MAP-007`, `05 MAP-008`, `05 MAP-012`, and `05 MAP-018`.

---

## 3. Canonical Master Table (`58` Canonical `MAP-*` Entries + `1` Separate `CQ-01`)

### 3.1 Wave 0 — Test Reliability, Teardown & Worker Lifecycle (`MAP-001..009`, 9 entries)

| Canonical ID | Sev | Evidence | Target | Summary & Verification Gate |
|---|---|---|---|---|
| **MAP-001** | P2 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2630-2877` | **Diagnostic Watch Umbrella (`Tcl_AsyncDelete`):** Cross-test `Variable.__del__` / `Tcl_AsyncDelete` abort in monolithic `discover`. Distinguishes `MisoraApp`/Tk object-retention candidates (`MAP-007..009`) from independent dialog/worker teardown (`MAP-004`). |
| **MAP-002** | P3 (infra) | `SOURCE-OBSERVED` | `tests/test_s8b2`, `s8b3`, `s4`, `s5` | 13 `Tk()` roots per monolithic run; 8/13 modules omit `gc.collect()` in `tearDown()`; 2 modules lack `CONFIG_PATH` isolation. |
| **MAP-003** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:17975, 18119-18139` | Cancelled `_mtl_all` batch leaves `_mtl_drawer_pending` inflated, so 50 ms poll loop never stops. |
| **MAP-004** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2329, 2810-2817, 22079, 22343-22458, 22883, 23015-23059` | **Independent dialog/worker teardown:** `XuatCleanupDialog` scan worker survives parent destroy (`WM_DELETE` bypasses `_on_close`); `MTLSettingsDialog` overwrites `WM_DELETE_WINDOW` leaking `_poll_job`; test-connection worker lacks `try/except`; `_mtl_all_executor` non-daemon threads can linger. |
| **MAP-005** | P4 (doc) | `SOURCE-OBSERVED` | `04_priority_watch_audit.md` | Doc correction: `misora.py:14403` is the search worker, NOT the XUAT index worker (`misora.py:19126`, which IS joined in `_on_root_destroy`). |
| **MAP-006** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:18440, 19178-19186` | `ImportFromXUATDialog` worker/button state can remain permanently disabled on early error/close race. |
| **MAP-007** | P2 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2207+, 2720-2877` | **`MisoraApp` Tk-retention candidate 1:** `destroy()` does not clear 80+ Tk `Variable` references before Tk interpreter teardown. |
| **MAP-008** | P2 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2567-2574, 14403, 18497, 22401` | **`MisoraApp` Tk-retention candidate 2:** Global `sys.excepthook` and daemon-thread closures capture `self` (`MisoraApp`), delaying GC past interpreter shutdown. |
| **MAP-009** | P3 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2630-2718` | **`MisoraApp` Tk-retention candidate 3:** Duplicated teardown between `destroy()` and `_on_root_destroy()`; `<Destroy>` binding can fire on child widgets. |

### 3.2 Wave 1 — Data Safety, Silent Failure & Edge Cases (`MAP-010..039`, `MAP-060..061`, `MAP-063..065`, 35 entries)

| Canonical ID | Sev | Evidence | Target | Summary & Verification Gate |
|---|---|---|---|---|
| **MAP-010** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15389-15424` | `on_replace_all` per-file `except Exception: pass` (`15420`) hides read/parse errors and can report `"No matches"` or partial replacement. |
| **MAP-011** | P1-P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15455-15549` | `on_replace_all` on `.unity3d` reloads fresh `Record.uid`s (`load_bundle_story`), bypassing `locked_box_uids` and dropping locks/JP keys. |
| **MAP-012** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15940-15975` | `_apply_delta` `BulkFileDelta`: failed `from_v2_text()` (`except pass` `15966`) falls through to `plain_text`, desyncing `entry["doc"]` / `current_doc` / dirty state. |
| **MAP-013** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15985-16032` | `_apply_delta` rollback: failed bundle reload (`except pass` `15999`/`16032`) still reports `"safely rolled back"`. |
| **MAP-014** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15691-15732, 16311-16318, 9608-9611` | `_apply_delta` / `close_file` fallback does not check `open_file(target)` return, risking delta application to wrong doc or dangling active state. |
| **MAP-015** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10963-10980` | `_record_saved_checkpoint` swallows `to_v2_text()` failure (`except pass` `10979`), leaving stale checkpoint baseline. |
| **MAP-016** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13011, 18956-18995` | **Apply-path flattening (split from `MAP-065`):** `_commit_speaker_edit` (`13011`) and `_show_paste_preview_and_apply` call `inject_box()` without `seg_texts`, flattening multi-segment boxes on apply. |
| **MAP-017** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:23718, 23802, 23919-23947` | `BatchTranslateDialog._poll_worker_queue` applies results by positional index to `current_doc` without document-identity guard (`grab_set` is only barrier). |
| **MAP-018** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:3103-3104, 2626` | Failed preferences save on exit (`silent=True`) is invisible to user. |
| **MAP-019** | P4 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:21800-21802` | `_on_apply_import` clears `_xuat_cleanup_dialog = None` even if `_on_close()` fails. |
| **MAP-020** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:204-205, 300-303` | Source bundle fingerprint is captured at save start, not file open; external edits while open are overwritten on save. |
| **MAP-021** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:161-172` | `_get_raw_bytes` `b""` fallback can make non-target SHA-256 verification vacuous. |
| **MAP-022** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:262-331, 406-422` | Legacy `find_and_update` skips unreadable XUAT files silently (`except: continue`), drops `.txt` on backup, and can collide within 1 second. |
| **MAP-023** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:1020-1027` | `execute_cleanup` rollback restore swallows failure (`except pass` `1025`) while still reporting `rolled_back`. |
| **MAP-024** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/text_encoding.py:127-132`, `core/xuat_index.py:441-443` | `detect_encoding_and_decode` (`127-132`) selects `"\r\n"` whenever any CRLF exists; downstream `split(newline)` in `xuat_index` / `xunity_sync` merges LF-only lines in mixed-EOL files. |
| **MAP-025** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:942-963, 679-710` | `F-GPT-07` provenance gap: cloned/inserted boxes get fresh UIDs with current (possibly edited) text registered as JP key. |
| **MAP-026** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10250-10260, 15804-15831` | `_remap_locks_and_jp_keys` / `BoxStructuralDelta` undo/redo edge cases on lock and JP-key remapping. |
| **MAP-027** | P4 (test-only) | `SOURCE-OBSERVED` | `core/text_encoding.py:190-191` | **Test-only:** `write_atomic_encoded` branches on a test-mock attribute in production code (`Qwen4Max SCAN-010`). |
| **MAP-028** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:168-182` | `register_jp_key` / `jp_source_cache` lacks per-document scoping on multi-doc/reload edges. |
| **MAP-029** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:9775-9786, 11433-11447` | `open_file` / paste-replace JP-key registration & stale `sync_manager` cache entry on replaced boxes. |
| **MAP-030** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13787-13853` | `_build_xuat_batch_targets` / `_sync_modified_boxes_to_xuat` skips newly inserted/cloned boxes without original JP key silently. |
| **MAP-031** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:11433-11560` | Paste-Replace / structural paste UID/JP-key edge cases. |
| **MAP-032** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15665-15684` | `_apply_delta` / undo journal error-handling edge cases. |
| **MAP-033** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:419-430, 581-593` | `batch_sync` mixed-EOL `split(newline)` + unreadable-file skip handling. |
| **MAP-034** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:926-929` | `xuat_cleanup` mixed-EOL `split(nl)` during cleanup line filtering. |
| **MAP-035** | P4 | `REPORTED + NEEDS-REPRO` | `core/story_ast.py:317` | `Box.__deepcopy__` / multi-segment clone shared-state watch (`UNABLE TO FETCH` in MA; preserved per AGENTS §3). |
| **MAP-036** | P2-low | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:455-479` | **Two-box voice-cue orphan (`GeminiNeon` P0 REFUTED):** `_get_box_record_span` breaks on the first non-removed non-voice record (`break` outside `if`), so deleting a box preceded by a non-voice command (e.g. `face`) leaves `vo_*` orphaned onto the next box; does NOT wipe preceding boxes. |
| **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:360-380, 1033-1044, 1049+` | **Confirmation-gated false-empty (NOT auto-delete):** `is_xuat_file_meaningfully_empty(Path)` splits on `decoded.newline` (`372`), returning false `True` on mixed CRLF/LF files (`# comment\nJP=EN\r\n`); `execute_cleanup` (`1033-1044`) flags `EmptyFileInfo` for `delete_empty_xuat_files` (`1049+`, confirmation-gated). |
| **MAP-038** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_index.py` | XUAT index build error-swallowing / duplicate-key / BOM edge cases. |
| **MAP-039** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:16260-16367` | `close_file` / `close_all_files` edge cases when active file is removed from disk before close/switch. |
| **MAP-060** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13855-13874` (`13866`/`13868`) | **`_clearable_xuat_sets` ineligible/orphan clearing:** Lines `13866` and `13868` fold `ineligible_uids` / `ineligible_indices` into `clearable_uids` / `clearable_indices` without user feedback. Note (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`): `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded \| unmatched) \| ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry[\"modified_box_uids\"] (fixing the premature entry[\"modified_box_uids\"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."` |
| **MAP-061** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2585-2628` | `_on_app_exit` silent return on `_flush_active_widget() == False` (compliant with AGENTS §6 abort-on-failed-flush; UX feedback watch). |
| **MAP-063** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:149-154, 424-430` | `escape_xuat_value` (`149-154`) and `batch_sync` (`424-430`) key normalization drift vs `XuatIndex` (escaped `\=` and NGUI tags). |
| **MAP-064** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:143-178, 1067-1077` | Empty-string dialogue roundtrip via `to_v2_text()` / `from_v2_text()` drops empty arg and emits spurious `(0, 'Other', [])` record. |
| **MAP-065** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:12996-13008` | **Undo-path missing `old_seg_texts`/`new_seg_texts` (split from `MAP-016`):** `_commit_speaker_edit` records `BoxEditDelta` at `12996-13008` *before* `inject_box()` (`13011`) and omits `old_seg_texts`/`new_seg_texts`. **Locked 6-step isolated probe:** (1) capture original 2-segment snapshot; (2) temporarily wrap only the initial `inject_box()` during `_commit_speaker_edit()`, forwarding captured `seg_texts`; (3) confirm initial mutation preserves both segments; (4) confirm recorded `BoxEditDelta` still has `old_seg_texts=None` and `new_seg_texts=None`; (5) restore original `inject_box()`; (6) execute real `on_undo()` and `on_redo()` and compare exact segment snapshots. |

### 3.3 Wave 2 — UI & Lifecycle (`MAP-040..046`, 7 entries)

| Canonical ID | Sev | Evidence | Target | Summary & Verification Gate |
|---|---|---|---|---|
| **MAP-040** | P2 | `SOURCE-OBSERVED` (symptom `CONFIRMED`) | `misora.py:7016-7019, 12087-12101, 12459, 13348-13412` | **`T-03` primary root cause:** Nav callers (`on_next_box`, `on_prev_box`, `_navigate_pinned_speaker`, `_jump_to_speaker`) mutate `current_box_idx` before `_focus_continuous_box()`, so `_set_as_active_card(old_idx, new_idx)` sees `old_idx == new_idx` and skips un-highlighting. (`_selected_boxes` disproven.) |
| **MAP-041** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:12041-12060, 12114-12220` | **`T-03` secondary:** `_bind_as_pool_card` / `_layout_as_visible_cards` recycle pool cards without resetting active highlight styling. |
| **MAP-042** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:734-763, 2417-2512, 3067` | **`T-08a` open sub-item:** `sanitize_window_geometry()` regex rejects `+-N` offsets, clamps to primary screen only (ignoring `_get_work_area()`), and `_deferred_restore()` does not re-clamp after `deiconify()`. |
| **MAP-043** | P2 | `SOURCE-OBSERVED` (symptom `CONFIRMED`) | `misora.py:2121-2125, 9092-9132` | **`T-08b` snap-half (~960px):** `minsize(980, 620)` exceeds 960 px half-screen width and right action bar does not wrap. |
| **MAP-044** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:7132-7167` | `_get_monitor_work_area()` calls Win32 `MonitorFromPoint` / `GetMonitorInfoW` without `argtypes`/`restype` (64-bit `HMONITOR` truncation risk). |
| **MAP-045** | P4 | `SOURCE-OBSERVED` | `misora.py:10778, 13756, 13767, 13770, 23597` | 5 remaining `winfo_ismapped()` calls (majority benign/idempotent; `L10778` low-risk watch). |
| **MAP-046** | P3 | `REPORTED + NEEDS-REPRO` | `misora.py` (`T-06b` / close / `Q-04.1.2/3`) | UI/lifecycle coverage watch items (`T-06b` close behavior, `Q-04.1.2/3` pending manual repro). |

### 3.4 Wave 3 — Dead Code & Verification-Only (`MAP-050..056`, 7 entries — ZERO deletion authorized)

| Canonical ID | Sev | Evidence | Target | Summary & Verification Gate |
|---|---|---|---|---|
| **MAP-050** | P4 | `UNVERIFIED-DEAD` / `VERIFIED-UNREFERENCED` | 12 production methods (`01_ast_static_report.md`) | `core/xuat_cleanup.py:110`, `core/font_manager.py:223`, `core/xunity_sync.py:188`, `misora.py:1626, 10632, 10640, 10681, 10689, 12514, 16906, 20768, 21424`. Verification-only (`git grep -w` gate). |
| **MAP-051** | P4 | `VERIFIED-UNREFERENCED` | `misora.py:1604-1630, 5224` | `_ReplaceRowProxy` (incl. `winfo_viewable`/`winfo_manager` shims) instantiated/dead. |
| **MAP-052** | P4 | `VERIFIED-UNREFERENCED` (prod) | `core/xunity_sync.py:184-186`, `assets/icon.py:235` | `has_jp_key` and `clear_icon_cache` are production-unreferenced, test-referenced only. |
| **MAP-053** | P4 | `UNVERIFIED-DEAD` | `assets/preview_frames.py:200-392` | 5 obsolete All Script preview helpers exported from `assets`. |
| **MAP-054** | P4 | `UNVERIFIED-DEAD` | `core/xuat_index.py:488-507` + ZA +9 symbols | Legacy index/compatibility helpers. |
| **MAP-055** | P4 | `DEFERRED` (`DEF-10`) | `misora.py:7634-7639`, unused imports/dead-stores | `apply_ngui_wrapper` dead branch and lint hygiene; deferred to `DEF-10`. |
| **MAP-056** | P4 (doc) | `SOURCE-OBSERVED` | `scan_static_ast.py`, `01_ast_static_report.md` | Exact split is `489 test_* / 12 production` (`501` total; `~465` in `00_AUDIT_SUMMARY.md` was approximate); dynamic dispatch & public top-level functions require manual grep gate. |

### 3.5 Separate Non-Defect Contract Question (`CQ-01`, retired `MAP-062` slot)

| ID | Status | Target | Contract Question |
|---|---|---|---|
| **CQ-01** | `CONTRACT-QUESTION` (non-defect; retired `MAP-062` slot) | `core/story_ast.py:596-671` (`StoryDocument.inject_box()`) | **Docstring (`L604-608`):** `"Update a dialogue box in-place, redistributing text across underlying binary segments. Preserves unmanaged command arguments, updates seg.raw, and enforces narration rules. Rejects records not owned by this document."` Body (`L638-671`) implements a 3-branch redistribution fallback when `seg_texts` is `None` or length-mismatched (clearing non-target segments to `fill`). Clarify whether `seg_texts` length mismatch should remain silent fallback or raise/warn in a future charter. |

---

## 4. 59-Row 3-State Attribution Crosswalk Table

Attribution states:
- `DIRECT ALIAS` — exact 1:1 mapping to the prior ID/finding
- `PARENT / BROADER CLAIM` — prior ID/finding was a broader umbrella or multi-cause claim
- `NO DIRECT ALIAS — SOURCE DECOMPOSITION` — decomposed directly from source/reports under the `SPLIT-SOURCE RULE`

Whenever both `Gemini MAP-*` (`Misora_PostT04_Master_Map_Claude.md` / `Gemini*`) and `05 MAP-*` (`05_conflict_verification.md`) appear, separate per-artifact labels are shown.

| # | Canonical ID | Attribution Class | Source / Prior Artifact Mapping |
|---:|---|---|---|
| 1 | **MAP-001** | `PARENT / BROADER CLAIM` | `Gemini MAP-001` (`PARENT / BROADER CLAIM`); `CL/CS/GN/GK/MM/Q1/Q2/ZA/CP/CX SCAN-*` (`PARENT / BROADER CLAIM` umbrella) |
| 2 | **MAP-002** | `DIRECT ALIAS` | `Gemini MAP-002` (`DIRECT ALIAS`); `ZA SCAN-002`, `CX SCAN-003`, `Q1 SCAN-001` (`DIRECT ALIAS`) |
| 3 | **MAP-003** | `DIRECT ALIAS` | `Gemini MAP-003` (`DIRECT ALIAS`); `CS SCAN-002`, `GN SCAN-010` (`PARENT / BROADER CLAIM`) |
| 4 | **MAP-004** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-003` (`PARENT / BROADER CLAIM`); `CP SCAN-002`, `CS SCAN-003/004`, `GN SCAN-002`, `MM SCAN-002` (`DIRECT ALIAS` sub-items) |
| 5 | **MAP-005** | `DIRECT ALIAS` | `Gemini MAP-004` (`DIRECT ALIAS`); `ZA SCAN-013` (`DIRECT ALIAS`) |
| 6 | **MAP-006** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `GN SCAN-010` (`PARENT / BROADER CLAIM` — `ImportFromXUATDialog` worker/button race) |
| 7 | **MAP-007** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-001` (`PARENT / BROADER CLAIM`); `GK SCAN-001`, `MM SCAN-001`, `Q1 SCAN-001` (`MisoraApp` Tk Variables) |
| 8 | **MAP-008** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-001` (`PARENT / BROADER CLAIM`); `GN SCAN-001`, `CL SCAN-006`, `GK SCAN-001` (`sys.excepthook` / daemon closures) |
| 9 | **MAP-009** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-001` (`PARENT / BROADER CLAIM`); `MM SCAN-001`, `MA SCAN-002` (duplicated teardown / `<Destroy>`) |
| 10 | **MAP-010** | `DIRECT ALIAS` | `Gemini MAP-005` (`DIRECT ALIAS`) & `05 MAP-005` (`NO DIRECT ALIAS — SOURCE DECOMPOSITION`: `05_conflict_verification.md` used `MAP-005` for voice-cue span, NOT `on_replace_all`); `CP SCAN-003`, `CL SCAN-004`, `MM SCAN-004`, `ZA SCAN-005`, `GK SCAN-006`, `CX SCAN-002` |
| 11 | **MAP-011** | `DIRECT ALIAS` | `Gemini MAP-006` (`DIRECT ALIAS`) & `05 MAP-006` (`DIRECT ALIAS`); `GN SCAN-004` (`DIRECT ALIAS`) |
| 12 | **MAP-012** | `DIRECT ALIAS` | `Gemini MAP-007` (`DIRECT ALIAS`) & `05 MAP-007` (`NO DIRECT ALIAS — SOURCE DECOMPOSITION`: `05_conflict_verification.md` used `MAP-007` for mixed CRLF/LF); `GK SCAN-005`, `ZA SCAN-003`, `GC SCAN-003` |
| 13 | **MAP-013** | `DIRECT ALIAS` | `Gemini MAP-008` (`DIRECT ALIAS`) & `05 MAP-008` (`NO DIRECT ALIAS — SOURCE DECOMPOSITION`: `05_conflict_verification.md` used `MAP-008` for empty-string v2 roundtrip); `CP SCAN-004`, `MM SCAN-007`, `CS SCAN-007` |
| 14 | **MAP-014** | `DIRECT ALIAS` | `Gemini MAP-009` (`DIRECT ALIAS`); `CL SCAN-003`, `ZA SCAN-006` (`DIRECT ALIAS`) |
| 15 | **MAP-015** | `DIRECT ALIAS` | `Gemini MAP-010` (`DIRECT ALIAS`); `GN SCAN-011`, `GC SCAN-004` (`DIRECT ALIAS`) |
| 16 | **MAP-016** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-013` (`PARENT / BROADER CLAIM`) & `05 MAP-012` (`PARENT / BROADER CLAIM`); `GN SCAN-009` (`PARENT / BROADER CLAIM` — apply-path flattening split from `MAP-065`) |
| 17 | **MAP-017** | `DIRECT ALIAS` | `Gemini MAP-021` (`DIRECT ALIAS`); `CL SCAN-002`, `MM SCAN-003`, `GK SCAN-008` (`DIRECT ALIAS`) |
| 18 | **MAP-018** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-022` (`PARENT / BROADER CLAIM`); `ZA SCAN-004` (`DIRECT ALIAS`) |
| 19 | **MAP-019** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-022` (`PARENT / BROADER CLAIM`); `CS` `_on_apply_import` note (`DIRECT ALIAS`) |
| 20 | **MAP-020** | `DIRECT ALIAS` | `Gemini MAP-020` (`DIRECT ALIAS`); `CS SCAN-006` (`DIRECT ALIAS`) |
| 21 | **MAP-021** | `DIRECT ALIAS` | `Gemini MAP-019` (`DIRECT ALIAS`); `Q1 SCAN-009` (`DIRECT ALIAS`) |
| 22 | **MAP-022** | `DIRECT ALIAS` | `Gemini MAP-016` (`DIRECT ALIAS`); `Q1 SCAN-005/007`, `MM SCAN-005` (`DIRECT ALIAS`) |
| 23 | **MAP-023** | `DIRECT ALIAS` | `Gemini MAP-017` (`DIRECT ALIAS`); `Q1 SCAN-006`, `Q2`, `GN SCAN-011` (`DIRECT ALIAS`) |
| 24 | **MAP-024** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-011` (`PARENT / BROADER CLAIM`) & `05 MAP-007` (`PARENT / BROADER CLAIM`); `GN SCAN-005` (`PARENT / BROADER CLAIM`) |
| 25 | **MAP-025** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `Q1 SCAN-008`, `TM SCAN-002` (`DIRECT ALIAS`) |
| 26 | **MAP-026** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `GN SCAN-008` (`DIRECT ALIAS`) |
| 27 | **MAP-027** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-022` (`PARENT / BROADER CLAIM`); `Q1 SCAN-010` (`DIRECT ALIAS` — test-only) |
| 28 | **MAP-028** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `MA SCAN-005` (`PARENT / BROADER CLAIM`) |
| 29 | **MAP-029** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `Q2 SCAN-006` (`DIRECT ALIAS`) |
| 30 | **MAP-030** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `TM SCAN-002`, `MM SCAN-006` (`PARENT / BROADER CLAIM`) |
| 31 | **MAP-031** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `Q2 SCAN-006` (`PARENT / BROADER CLAIM`) |
| 32 | **MAP-032** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-007/008` (`PARENT / BROADER CLAIM`); `MA SCAN-008` (`PARENT / BROADER CLAIM`) |
| 33 | **MAP-033** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-011` (`PARENT / BROADER CLAIM`) & `05 MAP-007` (`PARENT / BROADER CLAIM`); `ZA SCAN-007` (`DIRECT ALIAS`) |
| 34 | **MAP-034** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-011` (`PARENT / BROADER CLAIM`) & `05 MAP-007` (`PARENT / BROADER CLAIM`); `Q1 SCAN-004` (`PARENT / BROADER CLAIM`) |
| 35 | **MAP-035** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-022` (`PARENT / BROADER CLAIM`); `MA SCAN-010` (`DIRECT ALIAS` — `UNABLE TO FETCH`) |
| 36 | **MAP-036** | `DIRECT ALIAS` | `Gemini MAP-012` (`DIRECT ALIAS`) & `05 MAP-005` (`DIRECT ALIAS`); `Q1 SCAN-002` (`DIRECT ALIAS`); `GN SCAN-003` (`PARENT / BROADER CLAIM` — P0 refuted) |
| 37 | **MAP-037** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-011` (`PARENT / BROADER CLAIM`) & `05 MAP-007` (`PARENT / BROADER CLAIM`); `Q1 SCAN-004` (`DIRECT ALIAS` — confirmation-gated false-empty, NOT auto-delete) |
| 38 | **MAP-038** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-011` (`PARENT / BROADER CLAIM`); `MA SCAN-007` (`PARENT / BROADER CLAIM`) |
| 39 | **MAP-039** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-009` (`PARENT / BROADER CLAIM`); `ZA SCAN-006` (`DIRECT ALIAS`) |
| 40 | **MAP-060** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-015` (`PARENT / BROADER CLAIM`); `MM SCAN-006` (`DIRECT ALIAS` — `misora.py:13855-13874`) |
| 41 | **MAP-061** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `MA SCAN-004` (`PARENT / BROADER CLAIM` — `_on_app_exit` silent return on flush fail; abort behavior compliant) |
| 42 | **MAP-063** | `DIRECT ALIAS` | `Gemini MAP-018` (`DIRECT ALIAS`) & `05 MAP-018` (`DIRECT ALIAS`); `GN SCAN-007` (`DIRECT ALIAS` — `core/xunity_sync.py:149-154, 424-430`) |
| 43 | **MAP-064** | `DIRECT ALIAS` | `Gemini MAP-014` (`DIRECT ALIAS`) & `05 MAP-008` (`DIRECT ALIAS`); `GN SCAN-006` (`DIRECT ALIAS`) |
| 44 | **MAP-065** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `05 MAP-012` (`DIRECT ALIAS`); `Gemini MAP-013` (`PARENT / BROADER CLAIM`); `GN SCAN-009` (`PARENT / BROADER CLAIM` — undo-path missing `old_seg_texts`/`new_seg_texts`) |
| 45 | **MAP-040** | `DIRECT ALIAS` | `Gemini MAP-023` (`DIRECT ALIAS`); `CP SCAN-001`, `CL SCAN-001`, `CX SCAN-001`, `GK SCAN-002`, `MM SCAN-009`, `ZA SCAN-008`, `Q2 SCAN-007`, `GN SCAN-012` (`DIRECT ALIAS`) |
| 46 | **MAP-041** | `DIRECT ALIAS` | `Gemini MAP-024` (`DIRECT ALIAS`); `TM SCAN-001`, `Q1 SCAN-011`, `MA SCAN-011` (`DIRECT ALIAS`) |
| 47 | **MAP-042** | `DIRECT ALIAS` | `Gemini MAP-025` (`DIRECT ALIAS`); `CL SCAN-005`, `GN SCAN-013`, `GK SCAN-004`, `MM SCAN-011`, `ZA SCAN-010`, `Q2 SCAN-009` (`DIRECT ALIAS`) |
| 48 | **MAP-043** | `DIRECT ALIAS` | `Gemini MAP-026` (`DIRECT ALIAS`); `CP SCAN-005`, `CX SCAN-004`, `GK SCAN-003`, `MM SCAN-012`, `ZA SCAN-011`, `Q2 SCAN-008`, `GN SCAN-014` (`DIRECT ALIAS`) |
| 49 | **MAP-044** | `DIRECT ALIAS` | `Gemini MAP-028` (`DIRECT ALIAS`) & `05 MAP-018` (`NO DIRECT ALIAS — SOURCE DECOMPOSITION`: `05` used `MAP-018` for `batch_sync`); `GN SCAN-016` (`DIRECT ALIAS`) |
| 50 | **MAP-045** | `DIRECT ALIAS` | `Gemini MAP-027` (`DIRECT ALIAS`); `CL SCAN-007`, `MM SCAN-010`, `ZA SCAN-009`, `Q1 SCAN-012`, `GN SCAN-015` (`DIRECT ALIAS`) |
| 51 | **MAP-046** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `OPEN_ISSUES.md` `T-06b` / `Q-04.1.2/3` (`DIRECT ALIAS` watch items) |
| 52 | **MAP-050** | `DIRECT ALIAS` | `Gemini MAP-029` (`DIRECT ALIAS`); `TM SCAN-003`, `GK SCAN-009`, `MM SCAN-013`, `ZA SCAN-012`, `GN SCAN-017` (`DIRECT ALIAS`) |
| 53 | **MAP-051** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-029` (`PARENT / BROADER CLAIM`); `MM SCAN-015`, `CP SCAN-008` (`DIRECT ALIAS`) |
| 54 | **MAP-052** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-030` (`PARENT / BROADER CLAIM`); `MM SCAN-014` (`DIRECT ALIAS`) |
| 55 | **MAP-053** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-030` (`PARENT / BROADER CLAIM`); `CP SCAN-009` (`DIRECT ALIAS`) |
| 56 | **MAP-054** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Gemini MAP-030` (`PARENT / BROADER CLAIM`); `ZA SCAN-012` (`PARENT / BROADER CLAIM`) |
| 57 | **MAP-055** | `DIRECT ALIAS` | `Gemini MAP-031` (`DIRECT ALIAS`); `GN`, `ZA` (`DIRECT ALIAS` — deferred to `DEF-10`) |
| 58 | **MAP-056** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | `Q1 SCAN-013`, `GN SCAN-018` (`DIRECT ALIAS` — `489 test_* / 12 production` split) |
| 59 | **CQ-01** | `NO DIRECT ALIAS — SOURCE DECOMPOSITION` | Retired `MAP-062` slot; `Gemini MAP-013` (`PARENT / BROADER CLAIM`); `Q1 SCAN-003` (`PARENT / BROADER CLAIM` — `StoryDocument.inject_box()` contract question) |

---

## 5. Rejected / Refuted Claims & Errata (`C-01..C-19` & Static/Doc Errata)

| Ref | Claim / Conflict | Resolution & Source Proof |
|---|---|---|
| **C-01** (`C-1`) | `GeminiNeon SCAN-003` P0 (`_get_box_record_span` wipes preceding boxes) vs `Qwen4Max SCAN-002` S1 (two-box voice-cue orphan) | **P0 REFUTED / S1 CONFIRMED** (`05_conflict_verification.md` §1, `core/story_ast.py:455-479`). `break` is outside `if`, so non-voice commands stop the backward scan and leave `vo_*` orphaned onto the next box (`MAP-036`). |
| **C-02** (`C-2`) | Mixed CRLF/LF XUAT line splitting (`core/text_encoding.py:127-132`) | **CONFIRMED** (`05_conflict_verification.md` §2). `detect_encoding_and_decode` sets `newline="\r\n"` whenever `"\r\n" in text`; downstream `split(newline)` leaves LF-only lines unsplit (`MAP-024`, `MAP-033`, `MAP-034`, `MAP-037`). |
| **C-03** (`C-3`) | `BatchTranslateDialog` worker apply vs `grab_set` guard | **CONFIRMED** (`misora.py:23718, 23802, 23919-23947`). Applies by index without document-identity guard (`MAP-017`). |
| **C-04** (`C-4`) | `F-GPT-07` JP-key drift on clone/insert (`MM` refuted shared-UID vs `Q1`/`TM`/`GN` provenance) | **Split:** Shared-UID collision **REFUTED** (`_next_rec_uid` monotonic `itertools.count(1)`); original-JP provenance gap on clone/insert **CONFIRMED** (`MAP-025`, `MAP-030`, `MAP-060`). |
| **C-05** (`C-5`) | `T-03` pre-mutated `old_idx == new_idx` (`MAP-040`) vs pool-card recycling (`MAP-041`) vs `_selected_boxes` | **`_selected_boxes` DISPROVEN.** Both `MAP-040` (primary) and `MAP-041` (secondary) are `SOURCE-OBSERVED`. |
| **C-06** (`C-6`) | `T-08a` `sanitize_window_geometry` (`+-N` regex failure, primary-screen-only, post-deiconify) | **CONFIRMED** (`misora.py:734-763, 2417-2512` — `MAP-042`). |
| **C-07** (`C-7`) | `_record_saved_checkpoint` failure impact | `SOURCE-OBSERVED` (`misora.py:10963-10980` — `MAP-015`). |
| **C-08** (`C-8`) | `_apply_delta` rollback reload failure | `SOURCE-OBSERVED` (`misora.py:15985-16032` — `MAP-013`). |
| **C-09** (`C-9`) | 5 remaining `winfo_ismapped()` sites | Majority benign/idempotent; `L10778` low-risk watch (`MAP-045`). |
| **C-10** (`C-10`) | Dead-code verification labels (`VERIFIED-UNREFERENCED` vs `UNVERIFIED-DEAD`) | Verification-only `git grep -w` gate (`MAP-050..056`). Zero deletion authorized. |
| **C-11** (`C-11`) | `bundle_io` 7-gate verification vs `_get_raw_bytes` `b""` / load-time fingerprint | Complementary boundaries (`MAP-020`, `MAP-021`). |
| **C-12** (`C-12`) | `T-08b` `minsize(980, 620)` > `960px` snap-half & non-wrapping action bar | `SOURCE-OBSERVED` (`MAP-043`). |
| **C-13** (`C-13`) | Severity inflation (`GN` P0/P1 without probes; `GK`/`GC` P1) | Normalized to P1/P2/P3/P4 evidence rules. |
| **C-14** (`C-14`) | `GPTCodex5.6TerraH` claiming `CONFIRMED` without execution | Downgraded to `SOURCE-OBSERVED + NEEDS-REPRO`. |
| **C-15** | `ZAIWeb.txt` wrong task (reviewed T-01 Rev 2 @ `648cb52`) | **REJECTED** (out of scope). |
| **C-16** | `ChatGPT1.md` stub (0 findings; noted `PROJECT_STATE.md` drift) | **NON-REPORT** (reconciled by `DOCS-02`). |
| **C-17** | `Meta AI.md` ungrounded claims (`SCAN-004` `_on_app_exit` abort, `SCAN-005` UID leak, `SCAN-006` shared UID) | **REFUTED** (`F-GPT-03` compliant; `itertools.count(1)` monotonic). |
| **C-18** | `04_priority_watch_audit.md` mislabeling `misora.py:14403` as XUAT index worker | **ERRATUM (`MAP-005`):** `misora.py:14403` is the **search worker**; XUAT index worker is `misora.py:19126`. |
| **C-19** | `00_AUDIT_SUMMARY.md` approximate `"~465 test methods"` in 501 `UNVERIFIED-DEAD` | **ERRATUM (`MAP-056`):** Exact split in `01_ast_static_report.md` is **`489 test_* / 12 production`** (`501` total). |
