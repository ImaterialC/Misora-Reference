# INDEPENDENT TEMPERING AUDIT — WAVE 1 DRAFT PR #153 (`1.0.102`)

**Auditor:** ChatGPT (independent technical reviewer / GPT tempering role, read-only)
**Audit date (UTC):** 2026-12-06T02:17Z
**Repository:** `ImaterialC/Kyouka-Asset-Explorer-Beta`
**Branch audited:** `feat/wave1-cdb-ux-skel-flatten-1.0.102`
**Exact audited HEAD SHA:** `9f1bda5e715d55b6ca9c1017ce04d31c1d75608e`
  - Follow-up commit verified as latest HEAD (committed `2026-12-06T02:01:02Z`):
    `fix(layout): resolve P1 flattened collision skip, bounded lock timeout, and 8.3 path assertions`
  - Parent commit: `997610efae8c` (initial Wave 1 implementation, `2026-12-06T01:52:57Z`)
  - HEAD re-verified unchanged at audit close (no commits landed during review).
**PR:** #153 `[DRAFT] feat(cdb,spine): Wave 1 CDB UX/rerun/composite-PK and Spine .skel + derivative flatten/prefix (1.0.102)`
  - State: `open`, **draft = true**, `mergeable_state = clean`
  - Base: `main` @ `b3542aa11c8244a1e6caf7c9c4950dad9e380dfa` (matches the `v1.0.101` field-test baseline in #149)
  - Diff size: 25 files, **+2,411 / −130**
**Related issues:** #149 (Part 1 — CDB GUI UX / rerun / composite-PK) and #150 (Part 1 — Spine `.skel` + derivative flatten/prefix). Both correctly remain open for Wave 2+ scope.

## CI Status (visible, at audited SHA)

| Check | Status | Conclusion | Completed (UTC) |
|---|---|---|---|
| `Validate (windows-latest)` | completed | ✅ success | 2026-12-06T02:04:33Z |
| `Validate (ubuntu-latest)` | completed | ✅ success | 2026-12-06T02:03:04Z |

Actions run `47596146288` (jobs `145913460229` / `145913459973`). No legacy commit-status contexts exist; CI is expressed solely through the two Actions check runs above, both green **on the exact audited SHA**.

## Method & Scope Compliance

- Read-only audit via GitHub API (branch/PR metadata, per-file diff patches, check runs) plus targeted raw reads of small modules. **`src/gui.py` was reviewed via diff hunks only — no full-file load**, per audit instruction.
- Inspected in full: `src/derivative_layout.py` (new, 366 ln), `tests/test_wave1_skel_and_flatten.py` (new, 626 ln). Inspected via hunks: `src/bundle_content_index.py`, `src/files/{bundle,sound,movie}_file.py`, `src/cdb_anchor_map.py`, `src/coneshell_v3.py`, `src/ui/download_right_panel.py`, `src/gui.py`, all four targeted test files, plus `config/preset_store/preset_capabilities/dataminer` and docs/ledger/version hunks.
- Supporting context reads (small, targeted): `src/path_safety.py`, `src/preset_capabilities.py`, `BundleFile.process_data/_extract_text`, dataminer error-string format, and the follow-up commit's own diff.

## Verified Behaviors (evidence-backed)

1. **Spine `.skel` classification & byte preservation (#150 §1):** strict suffix matching (`.cysp`/`.skel`/`.skel.bytes`) evaluated *before* the storydata fallback; `.atlas`/`.atlas.txt` stay TEXT; loose `".cysp" in name` misclassification removed; `INDEX_FORMAT_VERSION 3→4` invalidates stale caches (tested). `.skel.bytes` → strips trailing `.bytes`. Bounded **≤64-byte** header sniff (8-byte-hash + length-prefixed version, 4-byte LE/BE variant, varint variants, binary-control/non-UTF-8 fallback); JSON requires `"skeleton"`/`"bones"` in head; ambiguous payloads → `.txt` **with warning, bytes never mutated**. `process_data` re-encodes `str` payloads via `surrogateescape`; `_extract_text` writes raw bytes (`write_bytes` + atomic `os.replace`) for non-storydata — byte-exact round-trip asserted end-to-end. Transitional union gate `convert_spine OR convert_text` applies to `.skel`-named assets only; `.cysp` remains `convert_spine`-gated (tested). Lazy skip avoids payload reads when the default target exists.
2. **Derivative-only flatten/prefix (#150 §3):** opt-in flags default `False`, boolean-validated in `RuntimeSettings.load`, normalized `False` for legacy presets, forced `False` for DELTA/CDB capability profiles and hardcoded `False` in Delta refresh. **Hard invariants test-asserted:** raw `AssetBundle.path`, Delta `ManifestTarget.local_path`, `AssetInventory` raw/local identities, and Downloader Skip revalidation all remain canonical (with `samefile()` assertions tolerant of Windows 8.3 aliases — the follow-up's "8.3 path assertions"). Flatten auto-suggests Prefix while honoring explicit uncheck + persistence round-trip (tested). Amber warning label + English tooltips present; `RINGKASAN` → `SUMMARY` localization fix test-locked.
3. **Collision registry & locking:** casefolded keys; cross-thread `RLock` + cross-process `msvcrt`/`fcntl` lock with **bounded 10 s timeout → `TimeoutError`** (spawn-subprocess contention test). Deterministic `sha256(source_identity)` 8→16-hex disambiguation; identities include raw bundle path + PathID + type (bundle), raw path + subsong stem (sound), raw path (movie). Tests prove: case-only intra-bundle duplicates, cross-bundle same-name `.skel` (even with equal PathIDs), and same-stem AWBs in different dirs **all coexist**, and second runs skip with **zero duplicates and zero external-tool invocations**. The follow-up commit genuinely fixes the prior P1s: dry-run resolution now consults the registry without persisting (`use_layout_registry=True, persist_claim=claim`), and sound Skip checks are scoped to claimed/planned outputs of the same raw source.
4. **Windows path safety:** `path_safety` rejects reserved device names (incl. `COM1-9`/`LPT1-9` and superscript variants), trailing dot/space, invalid chars, traversal, and out-of-root resolution; 259-char ceiling reserves 56 chars for temp/`.raw` overhead, truncates extension-preservingly with an 8-hex digest, fail-fast `ValueError` when budget < 16; `.raw` fallback names are also ceiling-checked. Reserved-name and near-260 cases tested.
5. **CDB UX (#149 Part 1):** live muted default-path hints (incl. local-input trace); clear action hierarchy (`Download / Update Raw CDB` vs `Decode / Export 0003.cdb Now`); post-download C1/C2 **executes even when Stage A is all-skipped**; outcomes (`complete/partial/failed/skipped`) surface via `DatamineSummary.cdb_post_summary` in the status bar (CDB failure counted as `1 failed`, never `0 failed`), `[CDB SUMMARY]` log, and **main-thread-only** dialogs (worker-thread messagebox absence test-asserted). Exported entry counts replace the misleading `0 converted` signal.
6. **CDB rerun & composite PK:** byte-identical existing SQLite is reused (`reused_identical=True`, no clobber); differing content fails cleanly at `atomic_output_write` with the path in the message; `FileExistsError` race re-checks. Implicit default export dir auto-uses `run_YYYYMMDD_HHMMSS` (same-second counter tested); explicit occupied dirs still fail cleanly. Composite-PK export reads the full PK tuple (resolved schema, `PRAGMA table_info` pk-index fallback), `ORDER BY <all PK cols> ASC`, unique `entry_id = <table>:<pk1|pk2|…>:<field>`; twin tables with **reversed obfuscated column order** produce byte-identical JSON across runs (tested). Single-PK identity format preserved. Read-only locks intact: no CDB writer, raw `.cdb` hash preservation tested, reuse path only reads the destination. New test fixtures contain **no copyrighted JP text** (synthetic strings + locally computed SHA-256 anchors).

## P0 / BLOCKER

**None found.** No raw-file corruption path, no canonical-identity leakage, no traversal/reserved-name/overlength write path, no unbounded lock/wait, no silent C1/C2 failure, no worker-thread UI calls, no read-only violation.

## P1 / EDGE-CASE (fix or explicitly accept before merge adjudication)

1. **`"0003.cdb"` substring gate false-positive on `0003.cdb.sig` failures** — `src/gui.py` `_start_download`: `cdb_0003_failed = any("0003.cdb" in str(err) for err in summary.errors)`. Real download errors are formatted `f"DL {obj.name}: {msg}"` (`src/dataminer.py:3416`), so a failed **`masterdata_master_0003.cdb.sig`** download yields `"DL masterdata_master_0003.cdb.sig: …"`, which *contains* `"0003.cdb"` → C1/C2 is skipped with the misleading message "masterdata_master_0003.cdb failed Stage A download" even though a valid local `0003.cdb` exists. The PR's own regression test only covers `0004.cdb.sig` (which does not collide). Non-download errors mentioning the 0003 path (e.g., `CDB provenance report failed: …`, `dataminer.py:2842`) can also false-trigger. **Impact:** explicit, recoverable false-skip (no corruption), but it contradicts the PR's stated intent for `.sig` failures. **Recommended fix:** match the exact target name (parse the `DL <name>:` prefix and compare `== "masterdata_master_0003.cdb"`, or track failed target identities structurally in `DatamineSummary`) + add a `0003.cdb.sig`-failure regression test.
2. **Claim-registry O(N²) rewrite scalability** — `src/derivative_layout.py::_write_claims_atomic` rewrites the *entire* `.kyouka_derivative_layout.json` under a process-global lock for **every newly claimed derivative**. A fresh flatten/prefix run over N files performs N full-JSON rewrites (≈ N²/2 × entry-size cumulative I/O; tens of thousands of files → multi-GB writes + worker lock contention). Correctness and idempotence are unaffected, and the feature is opt-in for browsing-scale use, but full-library flattening will be pathologically slow. **Recommended:** batch claims per bundle, or move to a SQLite/append-journal registry (Wave 2); until then, document the intended scale.

## P2 / REFINEMENT

1. **Ledger wording vs. actual sanitizer scope:** `docs/ledger/DELTA_AND_GUI.md` claims layout flags "cannot leak into `DELTA`, `CDB`, `SOUND`, or `MOVIE` runs", but `preset_capabilities.ALL_CONVERSION_FIELDS` excludes the layout flags, so only DELTA/CDB (`allowed=()`) clear them; SOUND/MOVIE/CUSTOM retain them — which is *desirable* per #150 (`.wav`/`.mp4` are flattenable derivatives). Fix the ledger sentence (or the code, if stricter scoping was truly intended).
2. **Generic composite-PK labels:** no shipped `TableAnchorSpec` sets the new `pk_columns`, so unmapped composite PK columns fall back to `inv_col_map` or generic `pk2/pk3/pk4` in `record_key` (uniqueness/order already correct). Populate logical labels (e.g., `unit_id, trigger, voice_id, time` for `room_unit_comments`) for translator-friendly provenance.
3. **Registry-loss / pre-1.0.102 migration churn:** with flatten/prefix on, deleting `.kyouka_derivative_layout.json` (or encountering untracked pre-registry outputs) makes the next run write `__<sha>` duplicates instead of re-adopting existing files. No clobbering; deterministic thereafter. Document the registry's role ("do not delete") or add a re-adoption pass.
4. **Sniff binary fallback breadth:** any non-UTF-8/control-byte payload *named* `.skel` is labeled `.skel` without positive Spine magic confirmation. Acceptable given the name gate, but consider an info-level provenance note for the generic-binary fallback path.
5. **UI polish / pre-existing limits:** flatten/prefix checkboxes are not visibly capability-disabled in CDB/Delta modes (runtime sanitizer already protects them); the default non-flatten layout still has no 260-char ceiling (pre-existing, out of Wave 1 scope). `resolve_default_cdb_export_dir` has a same-second `exists()`→`mkdir` TOCTOU (counter-mitigated; acceptable for single-user GUI).

## Test Coverage Assessment

`tests/test_wave1_skel_and_flatten.py` (626 ln) + new hunks in `test_cdb_anchor_map.py` (+127), `test_coneshell_v3.py` (+57), `test_preset_capabilities_and_ui.py` (+205), `test_gui_localization.py` (+2) directly cover: classifier precedence & cache invalidation, byte-exact sniff/extraction, union gating, legacy-preset defaults, raw/Delta/Inventory canonical invariants, case/cross-bundle/same-stem collisions with two-run idempotence, reserved names & 260-char ceiling, cross-process lock timeout, composite-PK determinism across reversed twin schemas, timestamped rerun dirs, identical-SQLite reuse vs. clean refusal, and all four post-download CDB outcome paths incl. dialog-thread discipline. Coverage is adversarial and matches the issue locks; the only gap found is the `0003.cdb.sig` substring case (P1-1).

## FINAL VERDICT

**`WAVE1_PASS_NO_BLOCKERS`**

Wave 1 satisfies the #149/#150 Part-1 locks: derivatives-only layout with canonical raw/Skip/Delta/Inventory identities, byte-preserving Spine `.skel` handling, truthful CDB completion/rerun UX, deterministic composite-PK export, and strictly read-only CDB behavior — all CI-green on Windows and Ubuntu at the audited SHA. **Recommendation (non-gating):** fix P1-1 (small patch + regression test) before ready-for-review, and log P1-2 as a documented Wave-2 follow-up; Lead may alternatively accept both explicitly. Merge authorization remains exclusively with the Project Lead; this audit is tempering evidence, not merge approval.

*Audited SHA (canonical record): `9f1bda5e715d55b6ca9c1017ce04d31c1d75608e` · PR #153 · base `b3542aa11c8244a1e6caf7c9c4950dad9e380dfa` · CI: windows-latest ✅ / ubuntu-latest ✅*