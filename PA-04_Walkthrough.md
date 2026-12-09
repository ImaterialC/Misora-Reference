# PA-04 Walkthrough — Experimental Continuation Box

**Contract Lock:** Issue #38 (`#issuecomment-7556953059`) · `PROJECT-LEAD-GO` · Tagged `EXPERIMENTAL`  
**Branch (`D:\Misora-Editor`):** `feat/pa-04-experimental-continuation-box` (uncommitted per strict two-repo boundary; base `b6e27d2`)  
**Internal Version Authority:** `__version__ = "1.4.15.38"` in `__init__.py` (unchanged)  
**Bytecode Hygiene:** `pre_pyc_count == post_pyc_count == 160` (`py -3.12 -B -W error::SyntaxWarning`)  
**QA Screenshots & Metrics:** `pa04_qa_screenshots/` (`6` Win32 `PrintWindow` 125% DPI PNGs + `metrics.json`)

---

## Summary of Implemented Changes

### Created Files (`4`)
1. **`core/continuation_box.py`** — Pure-Python (`stdlib` + `core.story_ast` only; zero `tkinter`/`misora`/`ui`):
   - `scan_continuation_hazards(doc, source_box_idx) -> tuple[str, ...]` scanning the active adjacent record span `[prev_box_end + 1, next_box_start)` (skipping `removed_records` tombstones) for all 6 ADV control-flow hazards: `choice (#91)`, `choice_jump (#92)`, `flag_jump (#122)`, `movie (#14)`, `window_visible (#80)`, and `end (#125)`.
   - `insert_continuation_box(doc, source_box_idx, *, is_box0=False) -> int` enforcing fail-closed validation (rejects invalid/empty `doc`, Box 0 `-1`/`is_box0=True`, `bool`, out-of-range, `target_idx <= 0`), anchoring strictly at `_get_box_record_span(source_box)[1] + 1`, stripping audio/lip-sync (`cmd_id` 12/9 never cloned; leading `touch#10` resets any interleaved `vo_*`), emitting 1 clean blank segment (`print#6` or `tag#35` per `DEF-02`, slicing extra args strictly by source `first_rec.cmd_name`), tagging the synthetic record ephemerally with `_pa04_continuation = True`, and handling localized boundary separation (preserving existing `touch#10` UIDs and unrelated breakers, appending trailing `touch#10` before unseparated `end#125` or merge-risk text commands).
2. **`ui/dialogs/continuation_warning.py`** — Standalone synchronous modal (`grab_set()` + `wait_window()`, zero module-scope `import misora`, uses `ui/legacy_seam.py`, `master=self` on `tk.BooleanVar`, `safe_grab_release`, `apply_window_icon`, `<Escape>` + `WM_DELETE_WINDOW` cancel, clean reference teardown):
   - Displays `EXPERIMENTAL` badge, Priconne runtime freeze risk, backup advice, CSIF block-count shift (`N -> N+1`), `DEF-01` `" "` / `\e` serialization notice, detected ADV control-flow hazards panel, and session-only skip checkbox (never persisted to `misora_config.json`; hazards still always warn).
   - Verified WCAG >= 4.5:1 contrast across Light (`Misora Purple & White`, min `6.10:1`) and canonical Dark (`Misora Classic (Dark)`, min `5.83:1`).
3. **`tests/test_pa04_headless_contract.py`** — 7 comprehensive headless contract tests covering strict anchoring, spoken/narration/multi-seg/blank-speaker-`print` extra-args, `DEF-01` binary/v2 round-trips, tombstone & unrelated-breaker preservation, `end#125` trailing breaker, guard rejections, hazard scanner, byte-exact Insert→Undo→Redo with `removed_records` & `_modified_box_uids`, `RawTextLoadSnapshot` fail-closed even after deletion/conversion of other boxes, active-batch/hazard-override/drift/All-Script-flush host guards, WCAG palettes, imports, version, CI (33 suites / `contents: read`), `FEATURES.md`, and `DEC-04` icon integrity.
4. **`tests/test_pa04_live_tk.py`** — 4 live Windows 11 Tkinter tests covering Edit menu states & Box 0 transitions, real synchronous modal Cancel/Confirm/Escape/session-skip/no-config-write/hazard-override/WCAG/dialog weakref, Dialogue + All Script + Dual View + locked source & downstream lock retention + pool card Undo/Redo sync, byte-exact Undo/Redo + zero `_widget_owners` bleed + `DEC-19` ineligible save + `weakref.ref(app)() is None`.

### Modified Files (`10`)
1. **`core/story_ast.py`** — Fixed `_collapse_duplicate_breakers()` to pass tombstoned `r.uid in self.removed_records` through untouched without mutating `last_was_empty_tap`.
2. **`core/undo_journal.py`** — Added backward-compatible optional fields `old_modified_uids: Optional[Set[int]] = None` and `new_modified_uids: Optional[Set[int]] = None` to `DocumentRecordsDelta`.
3. **`core/raw_text_snapshot.py`** — Updated `resolve_raw_text_snapshot()` to detect `_pa04_continuation` synthetic boxes, bypass the unchanged-structure fast path when any synthetic box exists, and exclude synthetic boxes from all candidate pools so continuation boxes always fail closed regardless of deletions/conversions elsewhere.
4. **`ui/dual_view.py`** — Added per-document resolved snapshot map caching inside `DualViewController._snapshot_for_index()` (resolving `L-03` $O(\text{cards} \cdot N^2)$ lag while retaining `original_for_current_index` fallback) and cleared cache in `destroy()`.
5. **`ui/mixins/chrome.py`** — Added `Edit -> Insert Continuation Box (Experimental)...` invoking `self.on_insert_continuation_box` and live `doc`/index/Box-0 state syncing in `_sync_edit_menu_states()` (preserving exact **16 callables** / **16 `tk.*Var`s**, `test_mod_06` PASS).
6. **`misora.py`** — Added `self._pa04_skip_warning_session = False`, `on_insert_continuation_box(self) -> bool` (active-batch guard, full flush of Quick Edit + All Script cards + active widget, hazard-never-bypassed modal, mid-modal drift guard, atomic `DocumentRecordsDelta` with zero JP-key registration per `MAP-025`/`DEC-19`, UID-based `_selected_boxes` remap, `_resync_box_indices_from_uids()`, view + Dual View + pool-card refresh), `_sync_edit_menu_states()` + `_refresh_raw_text_panel()` + All Script Dual pool-card sync in `_update_views()`, and `_clear_widget_owners()` / `_selected_boxes` remap / optional `_modified_box_uids` restoration in `_apply_delta(DocumentRecordsDelta)`. Legacy `on_box_new()`, `Ctrl+N`, and `btn_box_new` remain untouched.
7. **`docs/project/FEATURES.md`** — Recorded `PA-04` (`PROJECT-LEAD-GO` · `Issue #38 comment 7556953059`, `EXPERIMENTAL`, cross-linked to `T-09`) and retired the temporary `PA-03` pointer.
8. **`.github/workflows/ci-headless.yml`** — Registered `tests.test_pa04_headless_contract` (33 suites total; `permissions: contents: read` unchanged).
9. **`tests/test_pa03_headless_contract.py`** — Migrated `PA-03` governance assertion from `FEATURES.md` to `MILESTONES.md`.
10. **`tests/test_pa01_layout_contract.py`** — Asserted `Edit -> Insert Continuation Box (Experimental)...` menu routing.

---

## Verification Matrix (Windows 11 · Python 3.12 · `py -3.12 -B -W error::SyntaxWarning`)

| Gate | Command / Suites | Result | Notes |
|---|---|---|---|
| BOM-safe in-memory compile | All `172` tracked + new `.py` files (`utf-8-sig`) | **PASS (`172/172`)** | Zero `SyntaxWarning` / BOM issues |
| Headless CI suites (all 33) | `ci-headless.yml` Step D (`33` suites) | **PASS (`254/254`, 9.73s)** | Includes `test_mod_06`, `test_pa01`, `test_pa02a`, `test_pa02b`, `test_pa03`, `test_pa04` |
| PA-04 Live-Tk | `tests.test_pa04_live_tk` | **PASS (`4/4`, 20.32s)** | Menu states, synchronous modal, Dual/All Script, Undo/Redo, `DEC-19`, `weakref=None` |
| AST / Binary / Voice / DEC-19 / 54d | `test_p3_s04_ast_mutations` (6/6), `test_p3_s03_binary_v2` (9/9), `test_stab_w1_05_ast_voice_span` (7/7), `test_stab_w1_09_jpkey_provenance_xuat_clear` (7/7), `test_v15_s09_core_fixes_54d` (12/13) | **41/42 PASS, 1 pre-existing ERROR** | `test_v15_s09_core_fixes_54d:test_probe_6` fails with `AttributeError: ... no attribute 'debug_menu'` (pre-existing PA-02b menu consolidation test debt; unrelated to PA-04) |
| Existing `DocumentRecordsDelta` producers | `test_stab_w1_03_speaker_paste_undo` (6/6), `test_p3_s19_raw_commands_edit` (4/4) | **PASS (`10/10`, 22.44s)** | Zero regressions on speaker-merge, paste-merge, or Raw Commands v2 |
| PA-02b / PA-03 / Teardown Live-Tk | `test_pa02b_live_tk` (7/7), `test_pa03_live_tk` (4/4), `test_stab_w0_02_teardown_lifecycle` (9/9) | **PASS (`20/20`, 107.41s)** | 5-cycle weakref & resource teardown green |
| Bytecode & Hygiene | `pre_pyc_count` vs `post_pyc_count`, forbidden paths check | **PASS (`160 == 160`)** | `__version__ = "1.4.15.38"`, 0 legacy PNG changes (`DEC-04`), 0 forbidden files modified |

---

## Win32 `PrintWindow` 125% DPI QA Captures (`pa04_qa_screenshots/`)

All 6 captures and `metrics.json` were verified visually and programmatically:
- `pa04_warning_dialog_hazards_light_125dpi.png` (`580×466`, `"Misora Purple & White"`): `buttons_unclipped: true`, `hazards_count: 2` (`choice #91`, `choice_jump #92`), `wcag_min_ratio: 6.10` (`>= 4.5`).
- `pa04_warning_dialog_hazards_dark_125dpi.png` (`588×606`, `"Misora Classic (Dark)"`): `buttons_unclipped: true`, `hazards_count: 2`, `wcag_min_ratio: 5.83` (`>= 4.5`).
- `pa04_dual_view_inserted_light_125dpi.png` & `pa04_dual_view_inserted_dark_125dpi.png` (`1296×859`): Active Box 2/3 (`Pecorine`, blank, unvoiced) anchored at `[006]` strictly before `[007] touch` / `[008] choice` / `[009] choice_jump`; Dual Source shows fail-closed notice; `btn_restore_dialogue_box` state is `"disabled"`.
- `pa04_dual_view_shifted_light_125dpi.png` & `pa04_dual_view_shifted_dark_125dpi.png` (`1296×859`): Shifted original Box 3/3 (`Kokkoro`, `vo_adv_1002` preserved) resolves original JP text cleanly; `btn_restore_dialogue_box` state is `"normal"`.

---

## Rollback & Reversibility Notes

PA-04 is self-contained and easy to revert if live Princess Connect! Re:Dive client testing reveals runtime issues:
1. Delete `core/continuation_box.py`, `ui/dialogs/continuation_warning.py`, `tests/test_pa04_headless_contract.py`, and `tests/test_pa04_live_tk.py`.
2. Remove the `Edit -> Insert Continuation Box (Experimental)...` menu item in `ui/mixins/chrome.py` and `on_insert_continuation_box()` + imports/session flag in `misora.py`.
3. Note: the surgical core fixes (`_collapse_duplicate_breakers` tombstone safety, `DocumentRecordsDelta` optional modified-UID fields, `DualViewController` `L-03` snapshot cache) are general correctness/performance improvements with zero breaking changes and can be kept or reverted independently.
4. Remember to regenerate `docs/architecture/MISORA_SYMBOL_INDEX.md` via `py -3.12 -B tools/generate_symbol_index.py` (and `--check`) during the normal Windows commit/PR workflow after Lead Neon review.
