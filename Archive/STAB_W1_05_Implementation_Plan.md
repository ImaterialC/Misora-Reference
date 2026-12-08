# Misora Stabilization — `STAB-W1-05` Implementation Plan (Target `v1.4.15.8`)

**Task ID:** `STAB-W1-05` (`MAP-036`: AST voice-cue span ownership across `core/story_ast.py` and all 5 callers of `_get_box_record_span()`)  
**Posture:** `GeminiNeon`'s P0 destructive-wipe claim remains **REFUTED**; this session resolves the real narrow two-box voice-cue orphan/misattribution bug without deleting or overwriting intervening staging commands (`face`, `bgm`, `se`).  
**Mode:** `/plan` (STRICT READ-ONLY on `D:\Misora-Editor`; zero source, test, `.pyc`, or git changes performed).  
**Target Internal Stabilization Version:** `1.4.15.8` (project-specific 4-part stabilization sequence; **NOT** SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`).

---

## 1. Pre-Verified Baseline (`HEAD` `43ad8ff96c640d799f9f7baba3da127351800c84`)

### 1.1 Repository, Environment & Baseline Parity
- **Repo A (`D:\Misora-Editor`) Branch:** `main`
- **Exact `HEAD`:** `43ad8ff96c640d799f9f7baba3da127351800c84`
- **`git status --short --untracked-files=all`:** Clean (empty)
- **`CREATE ONLY` check (`tests/test_stab_w1_05_ast_voice_span.py` exists):** `False`
- **`pre_pyc_count`:** `125`
- **`py -3.12 -B tools/generate_symbol_index.py --check`:** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **`unittest.defaultTestLoader.discover('tests').countTestCases()`:** `565`

| File | Bytes | Native EOL Profile | SHA-256 (`HEAD` `43ad8ff96c640d799f9f7baba3da127351800c84`) |
|---|---:|---|---|
| `__init__.py` | `55` | `CRLF=2`, `LF=0`, `bare_CR=0` | `df3b76aa8c17bc566819ba08a6bdc3696c9c3f05425ed957d48bc178a24fa24f` |
| `core/story_ast.py` | `47,638` | `CRLF=1104`, `LF=0`, `bare_CR=0` | `8b8f42fff0225edb2a8d85be9acd0837a6c59d0367cd6a2349462bb276d728e2` |
| `AGENTS.md` | `5,275` | `CRLF=0`, `LF=46`, `bare_CR=0` | `a46d938f7574a797e98ed6130ba040ae6bcb50716ae0f05e5d02d1d835f5c7d6` |
| `PROJECT_STATE.md` | `6,119` | `CRLF=59`, `LF=0`, `bare_CR=0` | `dc67d097050c00fe7409d5aa8e0a5c47476590aaa8fa031c8f03b1ca5035e7e7` |
| `docs/project/OPEN_ISSUES.md` | `41,400` | `CRLF=227`, `LF=0`, `bare_CR=0` | `68957ce6b25811133313977de665a5b3284f061f9a5ca12135691e55fe675fe8` |
| `CHANGELOG.md` | `156,331` | `CRLF=0`, `LF=832`, `bare_CR=0` | `1aab914bd626aaa8211f7adac6abdbb362d783c398a2e05d7a42f6f86fea4697` |

*(HARD STOP on any baseline mismatch at execution start.)*

### 1.2 Live Symbol & Existing AST Test Inspection
- **`core/story_ast.py` (`43ad8ff96c640d799f9f7baba3da127351800c84`, `1,104` lines):**
  - `Box` (`L293-298`): `@dataclass` with fields `(speaker, voice_cue, segs, kind)`. Adding `voice_record: Optional[Record] = None` at the end preserves all positional and keyword callers (`Box(speaker, voice_cue, segs, kind)`).
  - `_rebuild_boxes()` (`L347-388`): Tracks `cur_voice` for `r.cmd_name == "voice" and r.args` or `r.cmd_id == 12 and r.args and r.args[0].startswith("vo_")`, attaches `voice_cue=cur_voice` on box creation (`L379`), and resets `cur = None; cur_voice = ""` on box creation (`L381`) or `r.cmd_id in DEFAULT_BREAKER_IDS` (`L383-385`, where `DEFAULT_BREAKER_IDS = frozenset({0, 1, 4, 10, 36})`).
  - `_get_box_record_span()` (`L461-485`): Currently scans backward from `first_seg_idx - 1` and hits an unconditional `break` on `L483` after inspecting the first non-removed record. When any staging command (`face`, `bgm`, `se`, `cmd_32`, etc.) sits between `vo_*` and `print_0`, `_get_box_record_span()` breaks early and returns `(first_seg_idx, last_seg_idx, None)`, leaving `vo_*` unowned and causing `delete_boxes` / `replace_box` / `move_box` / `insert_box` / `set_box_kind` to orphan or detach `vo_*`. Conversely, fixing `L483` alone without non-contiguous ownership would cause `delete_boxes` / `replace_box` / `move_box` slicing `self.records[start_idx : end_idx + 1]` to wipe or drag intervening staging commands (`face`, `bgm`, `se`)!
  - **All 5 callers of `_get_box_record_span()` (verified by `git grep` across `core/` and `tests/`, zero callers outside `core/story_ast.py`):**
    1. `set_box_kind()` (`L519`, `L565-570`)
    2. `insert_box()` (`L764`, `L769`, `L774`)
    3. `replace_box()` (`L805`, `L847`)
    4. `delete_boxes()` (`L869-889`)
    5. `move_box()` (`L914-916`, `L946-954`)
- **Inspected Existing AST Regression Suites:**
  - `tests/test_misora_core.py` (`test_01..test_20`): verifies `Box` projection, `{0}` <-> `{playername}`, binary/v2 round-trips, `insert_box`/`clone_boxes`/`move_box`/`delete_boxes`, and `BoxSnapshot` multi-segment cloning.
  - `tests/test_p3_s03_binary_v2.py` (`Probe 1..6`, `Guard 1..3`): verifies strict binary parsing, `cmd_id=0/35/32` invariance, `touch#10` vs `touch#12 vo_*` projection, and DEF-01 `" "` sentinel.
  - `tests/test_p3_s04_ast_mutations.py` (`Probe 1..5`, `Guard 1`): `test_probe_2_bug05_structural_ownership_voice_and_breakers` moves `Box 0` (`vo_001`) past `r_unk` (`cmd_id=999`) + `Box 1` (`vo_002`), asserts `r_unk` is preserved, deletes `Box 0`, and verifies zero stacked `touch#10 touch#10` in binary round-trip.

---

## 2. Version, Allowlist & Scope Lock

- **Target Internal Stabilization Version:** `1.4.15.8` (`__init__.py:__version__`).
- **Commit 1 Allowlist (EXACTLY 7 files — ZERO `misora.py` edits):**
  1. `__init__.py` (`__version__ = "1.4.15.8"`)
  2. `core/story_ast.py` (`MAP-036`: `Box.voice_record`, `_rebuild_boxes()`, `_get_box_owned_record_indices()`, `_get_box_record_span()`, and all 5 callers: `set_box_kind`, `insert_box`, `replace_box`, `delete_boxes`, `move_box`)
  3. `tests/test_stab_w1_05_ast_voice_span.py` (`CREATE ONLY`, 0 Tk roots / 0 GDI handles)
  4. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
  5. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; next planned work -> `STAB-W1-06` `MAP-023/024/033/034/037`; `base HEAD 43ad8ff96c640d799f9f7baba3da127351800c84; post-STAB-W1-05`)
  6. `docs/project/OPEN_ISSUES.md` (close `MAP-036` with symbol-based target and actual observed test count before Commit 1)
  7. `CHANGELOG.md` (`[1.4.15.8]` — `STAB-W1-05 — Internal Stabilization Patch, NOT a Public Release`)
- **Step 2 (Post-Commit N-4, NO version bump):** `py -3.12 -B tools/generate_symbol_index.py` + `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
- **Strictly Out of Scope:** `misora.py`, `assets/**`, `tools/**`, `STAB-W1-06..11`, binary IDs 35/32 (`DEF-02`), DEF-01 `" "` sentinel, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Fix Design (`core/story_ast.py` ONLY)

### 3.1 Box Voice Ownership Projection (`Box` & `_rebuild_boxes()`)
1. Add `voice_record: Optional[Record] = None` at the end of `Box` dataclass (`L293-298`), preserving backward compatibility for any positional `Box(speaker, voice_cue, segs, kind)` instantiation.
2. Track `cur_voice_rec: Optional[Record] = None` alongside `cur_voice: str = ""` inside `_rebuild_boxes()` (`L347-388`):
   - Set `cur_voice = r.args[0]; cur_voice_rec = r` whenever `(r.cmd_name == "voice" and r.args)` or `(r.cmd_id == 12 and r.args and r.args[0].startswith("vo_"))`.
   - Pass `voice_record=cur_voice_rec` when constructing `cur = Box(...)` (`L379`), then reset both `cur_voice = ""` and `cur_voice_rec = None`.
   - On `elif r.cmd_id in DEFAULT_BREAKER_IDS:`, reset `cur = None`, `cur_voice = ""`, and `cur_voice_rec = None`.

### 3.2 Explicit Analysis & Contract for Multiple Voice Cues (`[vo_A, vo_B, face_X, print_0, print_1]`)
- **Trace:** In `[vo_A, vo_B, face_X, print_0, print_1]` (where `print_0` and `print_1` form two distinct boxes):
  - `_rebuild_boxes()` reads `vo_A` (`cur_voice = "vo_A"`, `cur_voice_rec = vo_A`), then reads `vo_B` which overwrites both (`cur_voice = "vo_B"`, `cur_voice_rec = vo_B`), then preserves `cur_voice_rec = vo_B` across `face_X`, and attaches `voice_cue="vo_B", voice_record=vo_B` to `Box 0` (`print_0`).
  - `Box 0`'s owned records (`_get_box_owned_record_indices(Box 0)`) are strictly `{idx(vo_B), idx(print_0)}` — neither `vo_A` nor `face_X` is owned by `Box 0`.
  - If `Box 0` is **deleted** (`delete_boxes([0])`) or **moved away** (`move_box(0, 1)`), `vo_B` and `print_0` are removed/relocated while `vo_A` and `face_X` remain in `self.records`. On the subsequent `_rebuild_boxes()`, because `vo_A` now precedes `print_1` with no intervening `DEFAULT_BREAKER_IDS` breaker, `vo_A` attaches to `Box 1` (`print_1.voice_cue == "vo_A"`).
- **Contract Justification (Single-Owner Conservation & Lossless Undo):**
  1. `Box` projects a single `voice_cue: str` and `BoxSnapshot` stores a single `voice_cue: str`. If `delete_boxes([0])` deleted superseded `vo_A` alongside `vo_B`, `BoxSnapshot`-based Undo (`insert_box(0, snap)`) could **never** restore `vo_A`, causing silent, permanent record loss in `StoryDocument.records` (violating `AGENTS.md §3` authoritative-record preservation).
  2. Treating unprojected `vo_A` identically to `face_X` (owned by zero boxes until projected) guarantees 1-to-1 conservation between `Box.voice_record` and `BoxSnapshot.voice_cue`: `Box 0` owns at most the one `voice_record` it actually projects.
  3. On backward `move_box(1, 0)` (or `insert_box(0, snap)` before `Box 1`), `_get_box_record_span(Box 1)` anchors at `min(idx(print_1), idx(vo_A))`, so `vo_A` stays cleanly attached to `Box 1` without being split by `touch#10`.

### 3.3 Non-Contiguous Ownership Helper & `_get_box_record_span()`
1. Add `_get_box_owned_record_indices(self, box: Box) -> Set[int]`:
   - Returns `set()` if `not box.segs`.
   - Builds `uid_to_idx = {r.uid: i for i, r in enumerate(self.records)}`.
   - Collects `uid_to_idx[seg.record.uid]` for every active (`not in self.removed_records` and present in `uid_to_idx`) segment record, plus `uid_to_idx[box.voice_record.uid]` if `box.voice_record is not None` and active in `self.records`.
   - **Never** includes intervening non-owned staging commands (`face`, `bgm`, `se`, `cmd_32`, etc.).
2. Update `_get_box_record_span(self, box: Box) -> Tuple[int, int, Optional[Record]]`:
   - Returns `(0, 0, None)` if `not box.segs`.
   - Resolves `first_seg_idx` and `last_seg_idx` via `uid_to_idx`.
   - Verifies `box.voice_record` is non-`None`, active (`not in self.removed_records`), and present in `uid_to_idx`; if so, sets `v_idx = uid_to_idx[v_uid]`, `start_idx = min(first_seg_idx, v_idx)`, and `voice_rec = self.records[v_idx]`.
   - Eliminates the broken single-step backward scan (`L483` `break`) while preserving the exact 3-tuple return contract `(start_idx, end_idx, voice_record)`.

### 3.4 Alignment of All 5 Callers of `_get_box_record_span()`
1. **`delete_boxes()` (`L853-895`):**
   - Replace `for r in self.records[start_idx : end_idx + 1]: uids_to_remove.add(r.uid)` with `for r_idx in self._get_box_owned_record_indices(box): uids_to_remove.add(self.records[r_idx].uid)`.
   - Intervening `face_X`/`bgm`/`se` between `vo_A` and `print_0` (or between segments) are never added to `uids_to_remove`.
   - Keep the empty tap-breaker (`cmd_id == 10 and not args`) neighbor-merge check at `end_idx + 1` intact (filtering out `self.removed_records` alongside `uids_to_remove` when checking `prec_cmd`/`foll_cmd`).
2. **`replace_box()` (`L783-851`):**
   - Capture `owned_indices = self._get_box_owned_record_indices(old_box)` and `preserved_between = [self.records[i] for i in range(start_idx, end_idx + 1) if i not in owned_indices]`.
   - Replace `self.records[start_idx : end_idx + 1] = new_records` with `self.records[start_idx : end_idx + 1] = preserved_between + new_records`.
   - Preserves all non-owned staging records (`face_X`, `se_Z`) before `new_records` (and before any `QW-B01` leading `touch#10`), removes `old_box.voice_record` cleanly so `vo_A` is never stranded onto `Box 1`, and preserves `QW-B01` same-kind/same-speaker separation before and after.
3. **`move_box()` (`L897-958`):**
   - Replace `move_recs = self.records[start_idx : end_idx + 1]` with `owned_indices = sorted(self._get_box_owned_record_indices(box_to_move)); move_recs = [self.records[i] for i in owned_indices]`.
   - Leaves intervening `face_X`/`se_Z` in place at the source; checks `prec_active`/`foll_active` gap-breaker insertion (`insert_gap_pos = min(start_idx, len(self.records))`, strictly before any surviving `foll_active`'s `vo_*`); and when `to_index < from_index`, anchors `move_recs + [breaker_rec]` BEFORE `d_start = min(dest_first_seg_idx, dest_voice_idx)` so `dest_box`'s voice cue is never detached.
4. **`insert_box()` (`L729-781`):**
   - Verified `index <= 0` (`L762-766`) and `0 < index < len(self.boxes)` (`L772-776`) both call `dest_start, _, _ = self._get_box_record_span(...)` and insert `new_records + [breaker_rec]` at `dest_start:dest_start`. With `_get_box_record_span()` fixed to return `min(first_seg_idx, voice_idx)`, `touch#10` is always inserted BEFORE `vo_B`, never between `vo_B` and `print_1`.
5. **`set_box_kind()` (`L506-600`):**
   - Verified `start_idx, end_idx, voice_rec = self._get_box_record_span(box)` (`L519`) inserts `need_breaker_after` at `end_idx + 1` and `need_breaker_before` at `start_idx` (`L566-569`, before `vo_*`), preserving both `vo_*` and `face_X` across `print <-> tag` conversion.

---

## 4. Dedicated Regression Test Suite (`tests/test_stab_w1_05_ast_voice_span.py` — `CREATE ONLY`)

- **Zero-GDI Discipline:** Pure AST `unittest.TestCase` (`TestStabW105AstVoiceSpan`), `0` Tk roots, `0` Windows GDI handles.
- **7 Focused Test Methods:**
  1. `test_01_delete_box0_with_intervening_face_preserves_face_no_orphan_and_undo`: `[vo_A, face_X, print_0, print_1]` -> `delete_boxes([0])` removes `vo_A` + `print_0`, preserves `face_X`, leaves `Box 1.voice_cue == ""`; `insert_box(0, snap)` + `to_binary()`/`from_binary()` restores exact semantic/structural projection (`Box 0.voice_cue == "vo_A"`, `face_X` preserved, `Box 1.voice_cue == ""`, zero orphaned voice cue).
  2. `test_02_delete_box1_and_insert_before_box1_keeps_vo_b_attached`: `[print_0, vo_B, face_Y, print_1]` -> `insert_box(1, snap)` keeps `vo_B` attached to `Box 2` (`print_1`); `delete_boxes([1])` keeps `Box 0` and `face_Y`, removes `vo_B` + `print_1`; Undo via `insert_box(1, snap)` restores `vo_B` and keeps `face_Y`.
  3. `test_03_multiple_voice_cues_and_box0_metadata_interaction`: `[vo_A, vo_B, face_X, print_0, print_1]` (single-owner conservation trace on `delete_boxes([0])`) + Box 0 metadata (`cmd_id=0, 1, 32`) preservation + stale `vo_*` before `cmd_id=0` breaker ignored.
  4. `test_04_move_box_forward_and_backward_preserves_staging_and_voice`: `move_box(0, 1)` and `move_box(1, 0)` on `[vo_A, face_X, print_0, vo_B, face_Y, print_1]`, plus same-speaker gap-breaker insertion anchored before surviving box's `vo_*`.
  5. `test_05_replace_box_preserves_staging_no_stranded_voice_and_qwb01`: `replace_box(0, snap)` on `[vo_A, face_X, print_0, print_1]` keeps `face_X`, removes `vo_A`, enforces `QW-B01`, and keeps new `vo_NEW` attached on same-speaker replacement.
  6. `test_06_set_box_kind_preserves_voice_and_staging_across_breakers`: `set_box_kind` (`print <-> tag`) on `[tag_0, vo_B, face_Y, print_1]` and `[print_0, vo_B, face_Y, tag_1]` inserts `touch#10` before `vo_B`, preserving both `vo_B` and `face_Y`.
  7. `test_07_multisegment_intervening_command_and_binary_v2_roundtrip_35_32`: `[cmd_32, vo_A, face_X, p0_seg0, se_Z, p0_seg1, tag_1(cmd_id=35)]` verifies `delete_boxes([0])` and `replace_box(0, ...)` preserve `cmd_32`, `face_X`, `se_Z`, `cmd_35`, and both `to_binary()` and `to_v2_text()` round-trips leave `cmd_id` `35`/`32` unchanged.

---

## 5. Complete Pre-Validated Unified Diffs & Validation Evidence

### 5.1 Pre-Validation Summary (Isolated Temp Git Sandbox — `D:\Misora-Editor` Untouched)
- **`git -C D:\Misora-Editor apply --check <temp_patch>`:** `exit 0` (`''`)
- **BOM-safe `utf-8-sig` `compile()` (`__init__.py`, `core/story_ast.py`, `tests/test_stab_w1_05_ast_voice_span.py`):** `OK`
- **Isolated temp unit test run (`py -3.12 -B -m unittest -v tests.test_stab_w1_05_ast_voice_span`):** `Ran 7 tests in 0.002s — OK`
- **`git diff --numstat`:**
```text
1	1	AGENTS.md
10	0	CHANGELOG.md
9	9	PROJECT_STATE.md
1	1	__init__.py
63	26	core/story_ast.py
1	1	docs/project/OPEN_ISSUES.md
307	0	tests/test_stab_w1_05_ast_voice_span.py
```

### 5.2 Projected Post-Patch File Metrics & EOL Parity (Before Placeholder Resolution)

| File | Projected Bytes | Cap | Native EOL Profile |
|---|---:|---:|---|
| `__init__.py` | `55` | — | `CRLF=2`, `LF=0`, `bare_CR=0` |
| `core/story_ast.py` | `49,430` | — | `CRLF=1141`, `LF=0`, `bare_CR=0` |
| `tests/test_stab_w1_05_ast_voice_span.py` | `17,179` | — | `CRLF=0`, `LF=307`, `bare_CR=0` |
| `AGENTS.md` | `5,287` | `<= 6,144` | `CRLF=0`, `LF=46`, `bare_CR=0` |
| `PROJECT_STATE.md` | `5,985` | `<= 15,360` | `CRLF=59`, `LF=0`, `bare_CR=0` |
| `docs/project/OPEN_ISSUES.md` | `41,806` | — | `CRLF=227`, `LF=0`, `bare_CR=0` |
| `CHANGELOG.md` | `158,724` | — | `CRLF=0`, `LF=842`, `bare_CR=0` |

*(Re-verify final byte sizes and EOLs after Section 6 placeholder resolution prior to Commit 1.)*

### 5.3 Unified Diffs (All 7 Commit-1 Files)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index e6ddcfd..2ed63db 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.7` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.8` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index be98139..b2f0637 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,16 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.8] — <TBD_YYYY_MM_DD> (STAB-W1-05 — Internal Stabilization Patch, NOT a Public Release)
+- **AST Voice-Cue Span Ownership (`MAP-036` — `core/story_ast.py`):**
+  - Added backward-compatible `voice_record: Optional[Record] = None` field to `Box` and tracked `cur_voice_rec` alongside `cur_voice` inside `StoryDocument._rebuild_boxes()` under the exact existing `DEFAULT_BREAKER_IDS` and `voice`/`cmd_id==12 vo_*` attachment rules.
+  - Added `_get_box_owned_record_indices(box)` returning the exact non-contiguous set of active `seg.record` indices plus active `box.voice_record` index, and updated `_get_box_record_span(box)` to resolve `(min(first_seg_idx, voice_idx), last_seg_idx, voice_rec)` via `box.voice_record` (eliminating the single-step `break` bug without deleting intervening staging commands).
+  - Aligned all 5 callers of `_get_box_record_span()`: `delete_boxes()` (removes only `_get_box_owned_record_indices(box)`), `replace_box()` (preserves non-owned intervening staging records in `[start_idx, end_idx]` before `new_records` while enforcing `QW-B01`), `move_box()` (moves only sorted owned records and anchors before destination `d_start`), `insert_box()` (anchors before destination `dest_start` including `vo_*`), and `set_box_kind()` (anchors `need_breaker_before` before `start_idx` including `vo_*`).
+- **Regression Tests & Governance (`tests/test_stab_w1_05_ast_voice_span.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_05_ast_voice_span.py` (`<TBD_NEW_TESTS>` zero-GDI tests covering `[vo_A, face_X, print_0, print_1]` delete/undo, `[print_0, vo_B, face_Y, print_1]` insert/delete, multiple voice cues + Box 0 metadata `0/1/32`, `move_box` forward/backward + gap breaker, `replace_box` + `QW-B01`, `set_box_kind`, and multi-segment intervening commands + binary/v2 `35/32` round-trip).
+  - Updated `__init__.__version__` (`1.4.15.8`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-06` `MAP-023/024/033/034/037`), and `docs/project/OPEN_ISSUES.md` (`MAP-036` resolved).
+- **Verification:** `countTestCases() == <TBD_TOTAL_DISCOVERED>`; targeted 6-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` in `<TBD_NEW_SECS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>` in `<TBD_REG_SECS>`); monolithic `unittest discover -s tests` `<TBD_MONOLITHIC_SUMMARY>`.
+
 ## [1.4.15.7] — 2026-12-01 (STAB-W1-04 — Internal Stabilization Patch, NOT a Public Release)
 - **Collision-Free Empty & Whitespace v2 Round-Trip (`MAP-064` — `core/story_ast.py`):**
   - Added `\e` empty-string sentinel at the top of `escape_arg()` and `unescape_arg()` (zero collision with literal `\e` -> `\\e` or DEF-01 binary `" "` -> `\s`).
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index c56cdb5..dc7fd35 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-01 `STAB-W1-04` (`MAP-064`, `CQ-01`/`DEC-17`) on `v1.4.15.7` (base HEAD `d4c526a5cb5a286d6b26ddab251abf11b062b737`; post-STAB-W1-04)<br>
+**Last reconciled:** <TBD_YYYY_MM_DD> `STAB-W1-05` (`MAP-036`) on `v1.4.15.8` (base HEAD `43ad8ff96c640d799f9f7baba3da127351800c84`; post-STAB-W1-05)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.7` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.8` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-04 on `v1.4.15.7`)
+## 2. Verification baseline (STAB-W1-05 on `v1.4.15.8`)
 
-`565` discovered test methods (`countTestCases() == 565`, `+7` in `test_stab_w1_04_v2_empty_and_inject_contract`, `0` GDI handles): targeted 8-suite gate `64/64 OK` (`7/7` in `0.003s` + `57/57` in `41.843s`, `skipped=2`); monolithic `unittest discover -s tests` cleared `559` tests (`519 PASS + 35 SKIP + 3 FAIL + 2 ERROR`, `0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003` aborts, `0` new regressions) before hitting Windows GDI `Fail to allocate bitmap` on trailing `test_v15_s11e_polish_splash_menu_tooltips` (which passed `9/9 OK` in `32.148s` standalone). `MAP-064` and `CQ-01` (`DEC-17` Option A1) resolved in `core/story_ast.py` and `misora.py`.
+`<TBD_TOTAL_DISCOVERED>` discovered test methods (`countTestCases() == <TBD_TOTAL_DISCOVERED>`, `+<TBD_NEW_TESTS>` in `test_stab_w1_05_ast_voice_span`, `0` GDI handles): targeted 6-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` in `<TBD_NEW_SECS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>` in `<TBD_REG_SECS>`); monolithic `unittest discover -s tests` `<TBD_MONOLITHIC_SUMMARY>`. `MAP-036` resolved in `core/story_ast.py`.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 565 |
-| Targeted 8-suite gate | `64/64 OK` (`7/7` + `57/57`, `skipped=2`) |
-| Monolithic `discover` | `559` cleared (`Fail to allocate bitmap` GDI ceiling on trailing `test_v15_s11e`, `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | <TBD_TOTAL_DISCOVERED> |
+| Targeted 6-suite gate | `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>`) |
+| Monolithic `discover` | <TBD_MONOLITHIC_TABLE> |
 
-**565 is the total discovered count, not 565 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**<TBD_TOTAL_DISCOVERED> is the total discovered count, not <TBD_TOTAL_DISCOVERED> passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-05` (`MAP-036` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-06` (`MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index ffa4ce9..ee0c700 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.7"
+__version__ = "1.4.15.8"
diff --git a/core/story_ast.py b/core/story_ast.py
index a13f1f4..c8aad78 100644
--- a/core/story_ast.py
+++ b/core/story_ast.py
@@ -295,6 +295,7 @@ class Box:
     voice_cue: str
     segs: List[Seg]
     kind: str  # "print" or "tag"
+    voice_record: Optional[Record] = None
 
     @property
     def text(self) -> str:
@@ -349,6 +350,7 @@ class StoryDocument:
         boxes: List[Box] = []
         cur: Optional[Box] = None
         cur_voice: str = ""
+        cur_voice_rec: Optional[Record] = None
 
         # Detect line break style
         counter = Counter()
@@ -357,11 +359,13 @@ class StoryDocument:
         for r in active_records:
             if r.cmd_name == "voice" and r.args:
                 cur_voice = r.args[0]
+                cur_voice_rec = r
             # touch(cmd_id=12) with a voice filename argument is the character
             # voice-clip cue in PriConne story format.  touch(cmd_id=10) with no
             # args is the tap-to-advance wait; ignore that one.
             elif r.cmd_id == 12 and r.args and r.args[0].startswith("vo_"):
                 cur_voice = r.args[0]
+                cur_voice_rec = r
             for a in r.args:
                 for m in BREAK_RE.finditer(a):
                     counter[m.group()] += 1
@@ -376,13 +380,21 @@ class StoryDocument:
                     continue
 
                 if cur is None or cur.speaker != sp or cur.kind != r.cmd_name:
-                    cur = Box(speaker=sp, voice_cue=cur_voice, segs=[], kind=r.cmd_name)
+                    cur = Box(
+                        speaker=sp,
+                        voice_cue=cur_voice,
+                        segs=[],
+                        kind=r.cmd_name,
+                        voice_record=cur_voice_rec,
+                    )
                     boxes.append(cur)
                     cur_voice = ""
+                    cur_voice_rec = None
                 cur.segs.append(Seg(record=r, text=tx, raw=tx))
             elif r.cmd_id in DEFAULT_BREAKER_IDS:
                 cur = None
                 cur_voice = ""
+                cur_voice_rec = None
 
         self.boxes = [b for b in boxes if b.segs]
         self.break_char = counter.most_common(1)[0][0] if counter else "\n"
@@ -458,29 +470,47 @@ class StoryDocument:
         # Rebase box projection so segment pointers remain strictly valid
         self._rebuild_boxes()
 
+    def _get_box_owned_record_indices(self, box: Box) -> Set[int]:
+        """
+        Return the exact (possibly non-contiguous) set of indices in self.records
+        owned by `box`: all active segment records plus its active attached voice_record.
+        Intervening staging commands (e.g. face, bgm, se) are never included.
+        """
+        if not box.segs:
+            return set()
+        uid_to_idx = {r.uid: i for i, r in enumerate(self.records)}
+        owned: Set[int] = set()
+        for seg in box.segs:
+            uid = seg.record.uid
+            if uid not in self.removed_records and uid in uid_to_idx:
+                owned.add(uid_to_idx[uid])
+        if box.voice_record is not None:
+            v_uid = box.voice_record.uid
+            if v_uid not in self.removed_records and v_uid in uid_to_idx:
+                owned.add(uid_to_idx[v_uid])
+        return owned
+
     def _get_box_record_span(self, box: Box) -> Tuple[int, int, Optional[Record]]:
         """
         Return (start_idx, end_idx, voice_record) in self.records for box.
-        start_idx points to the attached preceding voice cue (if present) or first segment record.
-        end_idx points to the last segment record (inclusive).
+        start_idx points to min(first_seg_idx, voice_idx) when box.voice_record is
+        active in self.records, else first_seg_idx. end_idx points to the last
+        segment record (inclusive).
         """
         if not box.segs:
             return 0, 0, None
-        first_seg_uid = box.segs[0].record.uid
-        last_seg_uid = box.segs[-1].record.uid
-        first_seg_idx = next((i for i, r in enumerate(self.records) if r.uid == first_seg_uid), 0)
-        last_seg_idx = next((i for i, r in enumerate(self.records) if r.uid == last_seg_uid), first_seg_idx)
+        uid_to_idx = {r.uid: i for i, r in enumerate(self.records)}
+        first_seg_idx = uid_to_idx.get(box.segs[0].record.uid, 0)
+        last_seg_idx = uid_to_idx.get(box.segs[-1].record.uid, first_seg_idx)
 
         start_idx = first_seg_idx
-        voice_rec = None
-        for i in range(first_seg_idx - 1, -1, -1):
-            r = self.records[i]
-            if r.uid in self.removed_records:
-                continue
-            if (r.cmd_id == 12 and r.args and r.args[0].startswith("vo_")) or (r.cmd_name == "voice" and r.args):
-                start_idx = i
-                voice_rec = r
-            break
+        voice_rec: Optional[Record] = None
+        if box.voice_record is not None:
+            v_uid = box.voice_record.uid
+            if v_uid not in self.removed_records and v_uid in uid_to_idx:
+                v_idx = uid_to_idx[v_uid]
+                start_idx = min(first_seg_idx, v_idx)
+                voice_rec = self.records[v_idx]
 
         return start_idx, last_seg_idx, voice_rec
 
@@ -803,6 +833,12 @@ class StoryDocument:
 
         old_snapshot = BoxSnapshot.from_box(old_box)
         start_idx, end_idx, _ = self._get_box_record_span(old_box)
+        owned_indices = self._get_box_owned_record_indices(old_box)
+        preserved_between = [
+            self.records[i]
+            for i in range(start_idx, end_idx + 1)
+            if i not in owned_indices
+        ]
         new_records, target_kind, target_sp = self._records_from_snapshot(snapshot)
 
         # Preserve separation from preceding/following same-kind/same-speaker boxes (QW-B01)
@@ -844,7 +880,7 @@ class StoryDocument:
             if foll_kind == target_kind and foll_sp == target_sp:
                 new_records.append(Record(cmd_id=10, cmd_name="touch", args=[]))
 
-        self.records[start_idx : end_idx + 1] = new_records
+        self.records[start_idx : end_idx + 1] = preserved_between + new_records
         self.prune_removed_records()
         self._collapse_duplicate_breakers()
         self._rebuild_boxes()
@@ -866,17 +902,17 @@ class StoryDocument:
             if 0 <= idx < len(self.boxes):
                 box = self.boxes[idx]
                 snapshots.append(BoxSnapshot.from_box(box))
-                start_idx, end_idx, voice_rec = self._get_box_record_span(box)
-                for r in self.records[start_idx : end_idx + 1]:
-                    uids_to_remove.add(r.uid)
+                start_idx, end_idx, _ = self._get_box_record_span(box)
+                for r_idx in self._get_box_owned_record_indices(box):
+                    uids_to_remove.add(self.records[r_idx].uid)
 
                 # Check if immediately followed by an empty tap-breaker (cmd_id == 10 and not args)
                 if end_idx + 1 < len(self.records):
                     nxt = self.records[end_idx + 1]
                     if nxt.cmd_id == 10 and not nxt.args:
                         # Check surviving neighbor before start_idx and after end_idx+1
-                        prec_cmd = next((self.records[i] for i in range(start_idx - 1, -1, -1) if self.records[i].uid not in uids_to_remove and self.records[i].cmd_name in DEFAULT_TEXT_CMDS), None)
-                        foll_cmd = next((self.records[i] for i in range(end_idx + 2, len(self.records)) if self.records[i].uid not in uids_to_remove and self.records[i].cmd_name in DEFAULT_TEXT_CMDS), None)
+                        prec_cmd = next((self.records[i] for i in range(start_idx - 1, -1, -1) if self.records[i].uid not in uids_to_remove and self.records[i].uid not in self.removed_records and self.records[i].cmd_name in DEFAULT_TEXT_CMDS), None)
+                        foll_cmd = next((self.records[i] for i in range(end_idx + 2, len(self.records)) if self.records[i].uid not in uids_to_remove and self.records[i].uid not in self.removed_records and self.records[i].cmd_name in DEFAULT_TEXT_CMDS), None)
                         # If surviving neighbors would merge (same kind and speaker), keep the breaker
                         neighbors_would_merge = False
                         if prec_cmd and foll_cmd:
@@ -910,9 +946,10 @@ class StoryDocument:
         dest_box = self.boxes[to_index]
         dest_primary_uid = dest_box.segs[0].record.uid
 
-        # Owned span includes attached voice cue
-        start_idx, end_idx, voice_rec = self._get_box_record_span(box_to_move)
-        move_recs = self.records[start_idx : end_idx + 1]
+        # Owned records include attached voice cue + segments (never intervening staging commands)
+        start_idx, end_idx, _ = self._get_box_record_span(box_to_move)
+        owned_indices = sorted(self._get_box_owned_record_indices(box_to_move))
+        move_recs = [self.records[i] for i in owned_indices]
         move_uids = {r.uid for r in move_recs}
 
         # Check neighbors left in the gap at source
@@ -925,7 +962,7 @@ class StoryDocument:
             if prec_active.cmd_name == foll_active.cmd_name and p_sp == f_sp:
                 prec_idx = next(i for i, r in enumerate(self.records) if r.uid == prec_active.uid)
                 foll_idx = next(i for i, r in enumerate(self.records) if r.uid == foll_active.uid)
-                has_brk = any(self.records[i].cmd_id in DEFAULT_BREAKER_IDS for i in range(prec_idx + 1, foll_idx) if self.records[i].uid not in move_uids)
+                has_brk = any(self.records[i].cmd_id in DEFAULT_BREAKER_IDS for i in range(prec_idx + 1, foll_idx) if self.records[i].uid not in move_uids and self.records[i].uid not in self.removed_records)
                 if not has_brk:
                     need_gap_breaker = True
 
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index c047c9c..582eac1 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -178,7 +178,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-033** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:419-430, 581-593` | `batch_sync` mixed-EOL `split(newline)` + unreadable-file skip handling. |
 | **MAP-034** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:926-929` | `xuat_cleanup` mixed-EOL `split(nl)` during cleanup line filtering. |
 | **MAP-035** | P4 | `SOURCE-OBSERVED` | `core/story_ast.py:317` | `Box.__deepcopy__` raises `TypeError` by design (`BoxSnapshot` used, preserved per `AGENTS.md §3`); close via 1 isolation guard test. |
-| **MAP-036** | P2-low | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:455-479` | **Two-box voice-cue orphan (`GeminiNeon` P0 REFUTED):** `_get_box_record_span` breaks on the first non-removed non-voice record (`break` outside `if`), so deleting a box preceded by a non-voice command (e.g. `face`) leaves `vo_*` orphaned onto the next box; does NOT wipe preceding boxes. |
+| **MAP-036** | P2-low | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-05` `<TBD_YYYY_MM_DD>`) | `core/story_ast.py:Box.voice_record, _rebuild_boxes, _get_box_owned_record_indices, _get_box_record_span, set_box_kind, insert_box, replace_box, delete_boxes, move_box` | **RESOLVED:** Added `Box.voice_record` projection in `_rebuild_boxes()`, non-contiguous `_get_box_owned_record_indices()`, and active `voice_record` lookup in `_get_box_record_span()` (eliminating the single-step `break` bug); aligned all 5 callers (`delete_boxes`, `replace_box`, `move_box`, `insert_box`, `set_box_kind`) so intervening staging commands (`face`, `bgm`, `se`) are never deleted, overwritten, or moved. Verified by `test_stab_w1_05_ast_voice_span` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`, 0 GDI handles). |
 | **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:360-380, 1033-1044, 1049+` | **Confirmation-gated false-empty (NOT auto-delete):** `is_xuat_file_meaningfully_empty(Path)` splits on `decoded.newline` (`372`), returning false `True` on mixed CRLF/LF files (`# comment\nJP=EN\r\n`); `execute_cleanup` (`1033-1044`) flags `EmptyFileInfo` for `delete_empty_xuat_files` (`1049+`, confirmation-gated). |
 | **MAP-038** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_index.py` | XUAT index build error-swallowing / duplicate-key / BOM edge cases. |
 | **MAP-039** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:16260-16367` | `close_file` / `close_all_files` edge cases when active file is removed from disk before close/switch. |
diff --git a/tests/test_stab_w1_05_ast_voice_span.py b/tests/test_stab_w1_05_ast_voice_span.py
new file mode 100644
index 0000000..ab92c20
--- /dev/null
+++ b/tests/test_stab_w1_05_ast_voice_span.py
@@ -0,0 +1,307 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+r"""
+tests/test_stab_w1_05_ast_voice_span.py
+=========================================
+STAB-W1-05 regression suite covering MAP-036 (AST voice-cue span ownership):
+  - Box.voice_record projection in _rebuild_boxes()
+  - Non-contiguous _get_box_owned_record_indices() & _get_box_record_span()
+  - Alignment of all 5 callers: delete_boxes, replace_box, move_box, insert_box, set_box_kind
+
+Zero Tk roots / zero Windows GDI handles created.
+"""
+
+import sys
+import unittest
+from pathlib import Path
+
+_REPO = Path(__file__).resolve().parent.parent
+if str(_REPO) not in sys.path:
+    sys.path.insert(0, str(_REPO))
+
+from core.story_ast import BoxSnapshot, Record, StoryDocument  # noqa: E402
+
+
+class TestStabW105AstVoiceSpan(unittest.TestCase):
+    """STAB-W1-05 regression suite (MAP-036 AST voice-cue ownership)."""
+
+    def test_01_delete_box0_with_intervening_face_preserves_face_no_orphan_and_undo(self) -> None:
+        """[vo_A, face_X, print_0, print_1]: delete Box 0 keeps face_X, leaves Box 1 unvoiced, Undo restores."""
+        vo_a = Record(cmd_id=12, cmd_name="touch", args=["vo_A"])
+        face_x = Record(cmd_id=5, cmd_name="face", args=["face_X"])
+        p0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Line Zero"])
+        p1 = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Line One"])
+        doc = StoryDocument([vo_a, face_x, p0, p1])
+
+        self.assertEqual(len(doc.boxes), 2)
+        self.assertEqual(doc.boxes[0].voice_cue, "vo_A")
+        self.assertIs(doc.boxes[0].voice_record, vo_a)
+        self.assertEqual(doc.boxes[1].voice_cue, "")
+        self.assertIsNone(doc.boxes[1].voice_record)
+
+        snaps = doc.delete_boxes([0])
+        self.assertEqual(len(snaps), 1)
+        self.assertEqual(snaps[0].voice_cue, "vo_A")
+        self.assertEqual(len(doc.boxes), 1)
+        self.assertEqual(doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(doc.boxes[0].clean_text, "Line One")
+        self.assertEqual(doc.boxes[0].voice_cue, "")
+        self.assertIsNone(doc.boxes[0].voice_record)
+        self.assertTrue(any(r.uid == face_x.uid for r in doc.records))
+        self.assertFalse(any(r.uid == vo_a.uid for r in doc.records))
+        self.assertFalse(any(r.uid == p0.uid for r in doc.records))
+
+        # Undo via insert_box(0, snap) restores exact semantic/structural projection
+        doc.insert_box(0, snaps[0])
+        self.assertEqual(len(doc.boxes), 2)
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual(doc.boxes[0].clean_text, "Line Zero")
+        self.assertEqual(doc.boxes[0].voice_cue, "vo_A")
+        self.assertEqual(doc.boxes[1].speaker, "Kokkoro")
+        self.assertEqual(doc.boxes[1].voice_cue, "")
+        self.assertTrue(any(r.uid == face_x.uid for r in doc.records))
+
+        rt = StoryDocument.from_binary(doc.to_binary())
+        self.assertEqual(len(rt.boxes), 2)
+        self.assertEqual(rt.boxes[0].voice_cue, "vo_A")
+        self.assertEqual(rt.boxes[1].voice_cue, "")
+
+    def test_02_delete_box1_and_insert_before_box1_keeps_vo_b_attached(self) -> None:
+        """[print_0, vo_B, face_Y, print_1]: insert_box(1) keeps vo_B on Box 2; delete_boxes([1]) keeps face_Y."""
+        p0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Line Zero"])
+        vo_b = Record(cmd_id=12, cmd_name="touch", args=["vo_B"])
+        face_y = Record(cmd_id=5, cmd_name="face", args=["face_Y"])
+        p1 = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Line One"])
+
+        # (a) insert_box(1, snap) must anchor touch#10 BEFORE vo_B (never between vo_B and print_1)
+        doc_ins = StoryDocument([p0, vo_b, face_y, p1])
+        doc_ins.insert_box(1, BoxSnapshot(speaker="Kyaru", voice_cue="vo_INS", kind="print", seg_texts=["Inserted"]))
+        self.assertEqual(len(doc_ins.boxes), 3)
+        self.assertEqual([b.speaker for b in doc_ins.boxes], ["Pecorine", "Kyaru", "Kokkoro"])
+        self.assertEqual([b.voice_cue for b in doc_ins.boxes], ["", "vo_INS", "vo_B"])
+        self.assertIs(doc_ins.boxes[2].voice_record, vo_b)
+        self.assertTrue(any(r.uid == face_y.uid for r in doc_ins.records))
+
+        # (b) delete_boxes([1]) removes vo_B + print_1, preserves Box 0 and face_Y
+        p0_b = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Line Zero"])
+        vo_b2 = Record(cmd_id=12, cmd_name="touch", args=["vo_B"])
+        face_y2 = Record(cmd_id=5, cmd_name="face", args=["face_Y"])
+        p1_b = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Line One"])
+        doc_del = StoryDocument([p0_b, vo_b2, face_y2, p1_b])
+
+        snaps = doc_del.delete_boxes([1])
+        self.assertEqual(len(doc_del.boxes), 1)
+        self.assertEqual(doc_del.boxes[0].speaker, "Pecorine")
+        self.assertEqual(doc_del.boxes[0].voice_cue, "")
+        self.assertTrue(any(r.uid == face_y2.uid for r in doc_del.records))
+        self.assertFalse(any(r.uid == vo_b2.uid for r in doc_del.records))
+
+        doc_del.insert_box(1, snaps[0])
+        self.assertEqual(len(doc_del.boxes), 2)
+        self.assertEqual(doc_del.boxes[1].voice_cue, "vo_B")
+        self.assertTrue(any(r.uid == face_y2.uid for r in doc_del.records))
+
+    def test_03_multiple_voice_cues_and_box0_metadata_interaction(self) -> None:
+        """Multiple voice cues [vo_A, vo_B, face_X, print_0, print_1] + Box 0 metadata (cmd_id 0, 1, 32)."""
+        vo_a = Record(cmd_id=12, cmd_name="touch", args=["vo_A"])
+        vo_b = Record(cmd_id=12, cmd_name="touch", args=["vo_B"])
+        face_x = Record(cmd_id=5, cmd_name="face", args=["face_X"])
+        p0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Box 0"])
+        p1 = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Box 1"])
+        doc = StoryDocument([vo_a, vo_b, face_x, p0, p1])
+
+        self.assertEqual(doc.boxes[0].voice_cue, "vo_B")
+        self.assertIs(doc.boxes[0].voice_record, vo_b)
+        self.assertEqual(doc._get_box_owned_record_indices(doc.boxes[0]), {1, 3})
+        self.assertEqual(doc._get_box_record_span(doc.boxes[0]), (1, 3, vo_b))
+
+        # Deleting Box 0 removes only effective vo_B + p0; superseded unowned vo_A stays in records
+        # and attaches to Box 1 (single-owner conservation avoids unrecoverable BoxSnapshot data loss).
+        doc.delete_boxes([0])
+        self.assertEqual(len(doc.boxes), 1)
+        self.assertTrue(any(r.uid == vo_a.uid for r in doc.records))
+        self.assertTrue(any(r.uid == face_x.uid for r in doc.records))
+        self.assertFalse(any(r.uid == vo_b.uid for r in doc.records))
+        self.assertEqual(doc.boxes[0].voice_cue, "vo_A")
+
+        # Box 0 metadata (cmd_id=0 title, 1 summary, 32 subtitle): breakers reset stale vo_*,
+        # and deleting Box 0 preserves all metadata + staging records.
+        r_title = Record(cmd_id=0, cmd_name="fade", args=["Ep Title"])
+        r_sum = Record(cmd_id=1, cmd_name="log", args=["Ep Summary"])
+        r_sub = Record(cmd_id=32, cmd_name="cmd_32", args=["Ep Sub"])
+        vo_meta = Record(cmd_id=12, cmd_name="touch", args=["vo_M"])
+        face_m = Record(cmd_id=5, cmd_name="face", args=["face_M"])
+        pm0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "First"])
+        pm1 = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Second"])
+        doc_meta = StoryDocument([r_title, r_sum, r_sub, vo_meta, face_m, pm0, pm1])
+
+        doc_meta.delete_boxes([0])
+        self.assertEqual(doc_meta.get_metadata(), {"title": "Ep Title", "subtitle": "Ep Sub", "summary": "Ep Summary"})
+        self.assertTrue(any(r.uid == face_m.uid for r in doc_meta.records))
+        self.assertEqual(doc_meta.boxes[0].voice_cue, "")
+
+        # Stale voice cue BEFORE cmd_id=0 title breaker must never be owned by Box 0
+        vo_stale = Record(cmd_id=12, cmd_name="touch", args=["vo_stale"])
+        r_brk0 = Record(cmd_id=0, cmd_name="fade", args=["Ep Title"])
+        face_s = Record(cmd_id=5, cmd_name="face", args=["face_S"])
+        ps0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "After Title"])
+        doc_brk = StoryDocument([vo_stale, r_brk0, face_s, ps0])
+        self.assertEqual(doc_brk.boxes[0].voice_cue, "")
+        self.assertIsNone(doc_brk.boxes[0].voice_record)
+        self.assertEqual(doc_brk._get_box_owned_record_indices(doc_brk.boxes[0]), {3})
+
+    def test_04_move_box_forward_and_backward_preserves_staging_and_voice(self) -> None:
+        """move_box (0->1 and 1->0) moves only owned vo_* + segs, keeps face_* in place, preserves dest vo_*."""
+        def _build():
+            vo_a = Record(cmd_id=12, cmd_name="touch", args=["vo_A"])
+            fx = Record(cmd_id=5, cmd_name="face", args=["face_X"])
+            p0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Zero"])
+            vo_b = Record(cmd_id=12, cmd_name="touch", args=["vo_B"])
+            fy = Record(cmd_id=5, cmd_name="face", args=["face_Y"])
+            p1 = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "One"])
+            return StoryDocument([vo_a, fx, p0, vo_b, fy, p1]), fx.uid, fy.uid
+
+        # Forward 0 -> 1
+        doc_f, fx_uid, fy_uid = _build()
+        doc_f.move_box(0, 1)
+        self.assertEqual([b.clean_text for b in doc_f.boxes], ["One", "Zero"])
+        self.assertEqual([b.voice_cue for b in doc_f.boxes], ["vo_B", "vo_A"])
+        rec_uids_f = [r.uid for r in doc_f.records]
+        self.assertIn(fx_uid, rec_uids_f)
+        self.assertIn(fy_uid, rec_uids_f)
+        self.assertLess(rec_uids_f.index(fx_uid), rec_uids_f.index(doc_f.boxes[0].voice_record.uid))
+
+        # Backward 1 -> 0
+        doc_b, fx_uid_b, fy_uid_b = _build()
+        doc_b.move_box(1, 0)
+        self.assertEqual([b.clean_text for b in doc_b.boxes], ["One", "Zero"])
+        self.assertEqual([b.voice_cue for b in doc_b.boxes], ["vo_B", "vo_A"])
+        rec_uids_b = [r.uid for r in doc_b.records]
+        self.assertIn(fx_uid_b, rec_uids_b)
+        self.assertIn(fy_uid_b, rec_uids_b)
+
+        # Same-speaker gap-breaker insertion must stay BEFORE surviving Box's vo_*
+        p_prev = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Prev"])
+        vo_m = Record(cmd_id=12, cmd_name="touch", args=["vo_M"])
+        fm = Record(cmd_id=5, cmd_name="face", args=["face_M"])
+        p_mid = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Mid"])
+        vo_n = Record(cmd_id=12, cmd_name="touch", args=["vo_N"])
+        p_next = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Next"])
+        doc_gap = StoryDocument([p_prev, vo_m, fm, p_mid, vo_n, p_next])
+        doc_gap.move_box(1, 2)
+        self.assertEqual([b.clean_text for b in doc_gap.boxes], ["Prev", "Next", "Mid"])
+        self.assertEqual([b.voice_cue for b in doc_gap.boxes], ["", "vo_N", "vo_M"])
+        self.assertTrue(any(r.uid == fm.uid for r in doc_gap.records))
+
+    def test_05_replace_box_preserves_staging_no_stranded_voice_and_qwb01(self) -> None:
+        """replace_box on [vo_A, face_X, print_0, print_1] keeps face_X, removes vo_A, enforces QW-B01."""
+        vo_a = Record(cmd_id=12, cmd_name="touch", args=["vo_A"])
+        face_x = Record(cmd_id=5, cmd_name="face", args=["face_X"])
+        p0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Old Zero"])
+        p1 = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "One"])
+        doc = StoryDocument([vo_a, face_x, p0, p1])
+
+        old_snap = doc.replace_box(
+            0,
+            BoxSnapshot(speaker="Kokkoro", voice_cue="", kind="print", seg_texts=["Replaced Zero"]),
+        )
+        self.assertEqual(old_snap.voice_cue, "vo_A")
+        self.assertEqual(len(doc.boxes), 2)
+        self.assertEqual([b.speaker for b in doc.boxes], ["Kokkoro", "Kokkoro"])
+        self.assertEqual([b.clean_text for b in doc.boxes], ["Replaced Zero", "One"])
+        self.assertEqual([b.voice_cue for b in doc.boxes], ["", ""])
+        self.assertTrue(any(r.uid == face_x.uid for r in doc.records))
+        self.assertFalse(any(r.uid == vo_a.uid for r in doc.records))
+
+        # Replacing with a new voice cue preceded by same speaker keeps new voice attached
+        p_prev = Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Prev"])
+        vo_old = Record(cmd_id=12, cmd_name="touch", args=["vo_OLD"])
+        face_y = Record(cmd_id=5, cmd_name="face", args=["face_Y"])
+        p_cur = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Cur"])
+        doc2 = StoryDocument([p_prev, vo_old, face_y, p_cur])
+        doc2.replace_box(
+            1,
+            BoxSnapshot(speaker="Kokkoro", voice_cue="vo_NEW", kind="print", seg_texts=["New Cur"]),
+        )
+        self.assertEqual(len(doc2.boxes), 2)
+        self.assertEqual(doc2.boxes[1].voice_cue, "vo_NEW")
+        self.assertTrue(any(r.uid == face_y.uid for r in doc2.records))
+        self.assertFalse(any(r.uid == vo_old.uid for r in doc2.records))
+
+    def test_06_set_box_kind_preserves_voice_and_staging_across_breakers(self) -> None:
+        """set_box_kind (print <-> tag) anchors touch#10 before vo_B, keeping vo_B and face_Y intact."""
+        t0 = Record(cmd_id=35, cmd_name="tag", args=["Narration Zero"])
+        vo_b = Record(cmd_id=12, cmd_name="touch", args=["vo_B"])
+        face_y = Record(cmd_id=5, cmd_name="face", args=["face_Y"])
+        p1 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Spoken One"])
+        doc = StoryDocument([t0, vo_b, face_y, p1])
+
+        doc.set_box_kind(1, "tag")
+        self.assertEqual(len(doc.boxes), 2)
+        self.assertEqual([b.kind for b in doc.boxes], ["tag", "tag"])
+        self.assertEqual(doc.boxes[1].voice_cue, "vo_B")
+        self.assertIs(doc.boxes[1].voice_record, vo_b)
+        self.assertTrue(any(r.uid == face_y.uid for r in doc.records))
+
+        # Reverse: print_0(Narrator) + vo_B + face_Y + tag_1 -> print
+        p0_n = Record(cmd_id=6, cmd_name="print", args=["Narrator", "Spoken Zero"])
+        vo_b2 = Record(cmd_id=12, cmd_name="touch", args=["vo_B"])
+        face_y2 = Record(cmd_id=5, cmd_name="face", args=["face_Y"])
+        t1 = Record(cmd_id=35, cmd_name="tag", args=["Narration One"])
+        doc2 = StoryDocument([p0_n, vo_b2, face_y2, t1])
+
+        doc2.set_box_kind(1, "print")
+        self.assertEqual(len(doc2.boxes), 2)
+        self.assertEqual([b.kind for b in doc2.boxes], ["print", "print"])
+        self.assertEqual(doc2.boxes[1].voice_cue, "vo_B")
+        self.assertIs(doc2.boxes[1].voice_record, vo_b2)
+        self.assertTrue(any(r.uid == face_y2.uid for r in doc2.records))
+
+    def test_07_multisegment_intervening_command_and_binary_v2_roundtrip_35_32(self) -> None:
+        """Multi-seg [vo_A, face_X, p0_seg0, se_Z, p0_seg1] preserves staging + cmd_id 35/32 round-trip."""
+        def _build_multi():
+            sub = Record(cmd_id=32, cmd_name="cmd_32", args=["SubLine"])
+            vo_a = Record(cmd_id=12, cmd_name="touch", args=["vo_A"])
+            fx = Record(cmd_id=5, cmd_name="face", args=["face_X"])
+            s0 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Seg Zero "])
+            se_z = Record(cmd_id=8, cmd_name="se", args=["se_Z"])
+            s1 = Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Seg One"])
+            t1 = Record(cmd_id=35, cmd_name="tag", args=["Narr"])
+            return StoryDocument([sub, vo_a, fx, s0, se_z, s1, t1]), (sub, vo_a, fx, s0, se_z, s1, t1)
+
+        doc_del, (sub, vo_a, fx, s0, se_z, s1, t1) = _build_multi()
+        self.assertEqual(len(doc_del.boxes), 2)
+        self.assertEqual(len(doc_del.boxes[0].segs), 2)
+        self.assertEqual(doc_del._get_box_owned_record_indices(doc_del.boxes[0]), {1, 3, 5})
+
+        doc_del.delete_boxes([0])
+        self.assertEqual(len(doc_del.boxes), 1)
+        self.assertEqual(doc_del.boxes[0].kind, "tag")
+        self.assertEqual(doc_del.boxes[0].voice_cue, "")
+        uids_del = {r.uid for r in doc_del.records}
+        self.assertTrue({sub.uid, fx.uid, se_z.uid, t1.uid}.issubset(uids_del))
+        self.assertFalse(any(u in uids_del for u in (vo_a.uid, s0.uid, s1.uid)))
+
+        # Replace on multi-segment box preserves fx + se_z + cmd_32 + cmd_35
+        doc_rep, (sub2, vo_a2, fx2, s0_2, se_z2, s1_2, t1_2) = _build_multi()
+        doc_rep.replace_box(
+            0,
+            BoxSnapshot(speaker="Kokkoro", voice_cue="vo_R", kind="print", seg_texts=["R0 ", "R1"]),
+        )
+        uids_rep = {r.uid for r in doc_rep.records}
+        self.assertTrue({sub2.uid, fx2.uid, se_z2.uid, t1_2.uid}.issubset(uids_rep))
+        self.assertFalse(any(u in uids_rep for u in (vo_a2.uid, s0_2.uid, s1_2.uid)))
+        self.assertEqual(doc_rep.boxes[0].voice_cue, "vo_R")
+        self.assertEqual(doc_rep.boxes[1].voice_cue, "")
+
+        # Binary + v2 round-trip preserves cmd_id 32 and 35 unchanged
+        bin_rt = StoryDocument.from_binary(doc_rep.to_binary())
+        v2_rt = StoryDocument.from_v2_text(doc_rep.to_v2_text())
+        for rt in (bin_rt, v2_rt):
+            self.assertEqual([r.cmd_id for r in rt.records], [r.cmd_id for r in doc_rep.records])
+            self.assertTrue(any(r.cmd_id == 32 and r.args == ["SubLine"] for r in rt.records))
+            self.assertTrue(any(r.cmd_id == 35 and r.args == ["Narr"] for r in rt.records))
+
+
+if __name__ == "__main__":
+    unittest.main()
```

---

## 6. Placeholder Resolution Checklist (MUST Resolve to ZERO `<TBD_*>` Before Commit 1)

| Placeholder | File(s) | Resolution Rule |
|---|---|---|
| `<TBD_YYYY_MM_DD>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with exact execution reconciliation date (`YYYY-MM-DD`). |
| `<TBD_NEW_TESTS>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with actual executed count from `test_stab_w1_05_ast_voice_span` (`7` expected). |
| `<TBD_TOTAL_DISCOVERED>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual `countTestCases()` observed post-patch (`572` expected). |
| `<TBD_GATE_PASS>` / `<TBD_GATE_TOTAL>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual targeted 6-suite pass/total counts observed post-patch. |
| `<TBD_NEW_SECS>` / `<TBD_REG_PASS>` / `<TBD_REG_TOTAL>` / `<TBD_REG_SECS>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual observed targeted-suite timings and regression counts. |
| `<TBD_MONOLITHIC_SUMMARY>` / `<TBD_MONOLITHIC_TABLE>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace verbatim with the observed `1x` monolithic `unittest discover -s tests` result (and standalone `test_v15_s11e` confirmation if Windows GDI ceiling is hit). |

---

## 7. Execution Verification Gates & Step 2 N-4

1. **Syntax, Byte & EOL Verification (post-edit):**
   - BOM-safe `utf-8-sig` `compile()` (`py -3.12 -B`, zero `.pyc` emitted) across `__init__.py`, `core/story_ast.py`, and `tests/test_stab_w1_05_ast_voice_span.py`.
   - Verify `AGENTS.md <= 6,144` bytes (`LF_only`), `PROJECT_STATE.md <= 15,360` bytes (`CRLF`, `<br>` preserved), `OPEN_ISSUES.md` (`CRLF`), `CHANGELOG.md` (`LF_only`), `bare_CR == 0`, and zero `<TBD_*>` / `<COMMIT_HASH` placeholders.
   - Verify `countTestCases()` (`572` expected) and zero edits outside the 7-file allowlist (especially zero `misora.py`, `assets/**`, `tools/**` edits).
2. **Targeted 6-Suite Regression Gate (`py -3.12 -B -m unittest ... -v`):**
   - New suite (`0` GDI handles):
     `tests.test_stab_w1_05_ast_voice_span`
   - Existing regression suites (5 suites):
     `tests.test_misora_core`, `tests.test_p3_s03_binary_v2`, `tests.test_p3_s04_ast_mutations`, `tests.test_stab_w1_04_v2_empty_and_inject_contract`, `tests.test_stab_w1_03_speaker_paste_undo`
3. **Full Monolithic Discovery (`1x`):**
   - `py -3.12 -B -m unittest discover -s tests -v`
   - Record exact totals + any pre-existing missing `storydata_1001005.unity3d` fixture debt (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`). If Windows GDI `Fail to allocate bitmap` / `Tk_GetPixmap` ceiling is hit on trailing `test_v15_s11e_polish_splash_menu_tooltips`, report it honestly and run `py -3.12 -B -m unittest -v tests.test_v15_s11e_polish_splash_menu_tooltips` standalone to confirm `9/9 OK`.
4. **Commit 1 (7 allowlisted files ONLY)** after resolving all Section 6 placeholders with actual observed counts.
5. **Step 2 (Post-Commit N-4, NO version bump):**
   - Run `py -3.12 -B tools/generate_symbol_index.py`
   - Run `py -3.12 -B tools/generate_symbol_index.py --check` -> require `CHECK PASS`
   - Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 8. Pinned Hash-Verified File-Scoped Rollback (NO `HEAD`, NO `git reset --hard`)

If `STAB-W1-05` must be rolled back before or after Commit 1, restore **only** the allowlisted tracked files directly from exact baseline commit `43ad8ff96c640d799f9f7baba3da127351800c84` (never `HEAD`, never `git reset --hard`, never `git clean`) and delete the newly created test file only after verifying its SHA-256 against `$EXPECTED_NEW_TEST_SHA256`:

```powershell
$BASELINE_SHA = "43ad8ff96c640d799f9f7baba3da127351800c84"
$CREATED_BY_STAB_W1_05 = "D:\Misora-Editor\tests\test_stab_w1_05_ast_voice_span.py"
$EXPECTED_NEW_TEST_SHA256 = "<ACTUAL_COMMITTED_SHA256_OF_test_stab_w1_05_ast_voice_span.py>"

# 1. Restore tracked files from pinned pre-session SHA (including symbol index if Step 2 ran)
git -C D:\Misora-Editor restore --source=$BASELINE_SHA -- `
    __init__.py `
    core/story_ast.py `
    AGENTS.md `
    PROJECT_STATE.md `
    docs/project/OPEN_ISSUES.md `
    CHANGELOG.md `
    docs/architecture/MISORA_SYMBOL_INDEX.md

# 2. Hash-gated removal of CREATE-ONLY test file
if (Test-Path -LiteralPath $CREATED_BY_STAB_W1_05 -PathType Leaf) {
    $actual = (Get-FileHash -LiteralPath $CREATED_BY_STAB_W1_05 -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -eq $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        Remove-Item -LiteralPath $CREATED_BY_STAB_W1_05
    } else {
        throw "Refusing to delete ${CREATED_BY_STAB_W1_05}: SHA-256 mismatch ($actual != $EXPECTED_NEW_TEST_SHA256)"
    }
}
```

---

STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED
