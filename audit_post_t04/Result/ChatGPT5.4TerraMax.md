# Audit Misora stabilization gaps

> \# MISORA: STORY EDITOR — POST-T-04 READ-ONLY STABILIZATION, BUG & DEAD-CODE AUDIT
> \
>
> \
> You are performing a strictly \*\*READ-ONLY\*\* technical audit of \*\*Misora: Story Editor\*\* (\`v1.4.15\`) during a \*\*Stabilization, Reliability & Technical Debt Audit\*\* phase (feature freeze: do NOT propose new features or UI redesigns).
> \
>
> \
> \## 1. Single Pinned Baseline & Reference Artifacts (MANDATORY)
> \
> \- Editor: D:\Misora-Editor (\`main\` @ HEAD \*\*\`8affb7c53b6af6047ace423c7e4d830a978eb644\`\*\*)
> \
> &#x20; \* Product version: \`1.4.15\`; \`MISORA_SYMBOL_INDEX.md --check\`: \`CHECK PASS\`; \`516\` tests (\`473 PASS + 35 SKIP + 6 FAIL + 2 ERROR\`).
> \
> \- Reference Repo: D:\Reference\Misora-Reference (\`main\`, folder \`audit_post_t04/\`)
> \
> &#x20; \* Already completed local AST + Priority Watch reports are in \`audit_post_t04/00_AUDIT_SUMMARY.md\`, \`01_ast_static_report.md\`, and \`04_priority_watch_audit.md\` (note: \`ruff\` and \`vulture\` were not installed locally, so if you have access to static analysis tools or deep code reading, focus on gaps not yet covered).
> \
> \- \*\*Anti-Hallucination & Grounding Rules:\*\*
> \
> &#x20; 1\. Inspect ACTUAL files at \`8affb7c53b6af6047ace423c7e4d830a978eb644\`. If you cannot fetch a file, write \`UNABLE TO FETCH \<path>\` — NEVER guess line numbers or reconstruct code from memory.
> \
> &#x20; 2\. Read \`AGENTS.md\`, \`PROJECT_STATE.md\`, \`docs/ai/CONTEXT_ROUTER.md\`, \`docs/project/OPEN_ISSUES.md\`, and \`docs/architecture/MISORA_SYMBOL_INDEX.md\` first. Do NOT load \`docs/archive/\`.
> \
> &#x20; 3\. Every finding MUST include exact \`file:line-range\`, a verbatim 2–8 line snippet from \`8affb7c5\`, concrete failure mechanism, and a minimal reproduction/verification probe.
> \
>
> \
> \## 2. What Is ALREADY Verified (Do Not Waste Time Re-Reporting Without New Evidence)
> \
> \- \`F-GPT-03\` (\`\_on_app_exit\` \`L2585–2628\`, \`close_file\` \`L16260–16342\`, \`close_all_files\` \`L16363–16367\`): Already implements per-doc Save/Discard/Cancel & aborts on Cancel/save-fail (AGENTS §6 compliant).
> \
> \- \`core/bundle_io.py\`: 7-gate atomic write, non-target SHA-256 verification, and \`\_save_lock\` re-entry guard verified.
> \
> \- \`T-12\`: Synchronous XUAT \`batch_sync\` is an accepted S11b2 Option A waiver (\~2.899s); NOT a new P1 bug.
> \
> \- AST baseline already confirmed: 0 real duplicate methods, 0 unreachable statements, 0 mutable defaults, 0 dead standalone scripts.
> \
>
> \
> \## 3. High-Value Blind Spots to Audit Deeply (Priority Order)
> \
> 1\. \*\*Wave 0 — Test Infrastructure & Tk Teardown (\`Tcl_AsyncDelete\`):\*\*
> \
> &#x20;  \- Audit \`MisoraApp.destroy()\` (\`L2720+\`), \`\_on_root_destroy()\` (\`L2630+\`), \`\_mtl_all_executor\` (\`L2329\`), 6 daemon threads (\`L18500, 19126, 22454, 23064, 23644, 23905\`), 26 \`after()\` call sites, and Tk \`Variable\` teardown causing \`Variable.\_\_del\_\_\` / \`Tcl_AsyncDelete\` aborts during monolithic \`unittest discover\`.
> \
> 2\. \*\*Wave 1 — Data Integrity, Silent Error Swallowing, UnityPy & XUAT Edge Cases:\*\*
> \
> &#x20;  \- Spot-check critical-path \`except Exception: pass\` blocks flagged in \`01_ast_static_report.md\`: \`\_on_app_exit\` (\`L2620, 2622\`), \`\_save_user_prefs\` (\`L3100\`), \`\_record_saved_checkpoint\` (\`L10979\`), \`on_replace_all\` (\`L15420\`), \`\_restore_bundle_atomic\` (\`L15665, 15673\`), \`\_apply_delta\` (\`L15684, 15966, 15999, 16032\`), \`close_file\` (\`L16337\`), \`\_on_apply_import\` (\`L21800\`), \`\_save_document_entry\`, and \`core/xuat_cleanup.py\`.
> \
> &#x20;  \- Audit UnityPy/binary AST edge cases (unknown commands, multi-segment edits, box clone/insert UID & JP-key edge cases), XUAT sync edge cases (BOM, CRLF/LF, duplicate keys, empty values, Japanese Unicode), and Undo/Redo state consistency after complex operations.
> \
> &#x20;  \- Audit worker thread races (late worker callbacks firing after doc switch, box mutation, or app close).
> \
> 3\. \*\*Wave 2 — UI & Lifecycle Bugs:\*\*
> \
> &#x20;  \- Trace the FULL root cause of \*\*\`T-03\`\*\* (All Script stale purple highlight): inspect \`\_bind_as_pool_card\`, \`\_layout_as_visible_cards\`, \`\_set_as_active_card\` (\`L12087\`), and the exact Next/Prev/keyboard-shortcut dispatch paths (\`on_next_box\`, \`on_prev_box\`, \`\_focus_continuous_box\`).
> \
> &#x20;  \- Audit the 5 remaining \`winfo_ismapped()\` calls (\`L10778\`, \`L13756\`, \`L13767\`, \`L13770\`, \`L23597\`) for T-01-class unmapped/withdrawn visibility bugs.
> \
> &#x20;  \- Audit \`T-08a\` open sub-item (main-window startup off-screen: \`\_deferred_restore()\`, \`sanitize_window_geometry\`) and \`T-08b\` (\~960px snap-half Save/Revert clipping).
> \
> 4\. \*\*Wave 3 — Dead Code Verification (Conservative Policy — Opsi b):\*\*
> \
> &#x20;  \- Verify the \*\*12 production \`UNVERIFIED-DEAD\` methods\*\* listed in \`01_ast_static_report.md\` §4 (\`core/xuat_cleanup.py:110\`, \`core/font_manager.py:223\`, \`core/xunity_sync.py:188\`, \`misora.py:1626, 10632, 10640, 10681, 10689, 12514, 16906, 20768, 21424\`) PLUS check any \*\*public top-level functions\*\* (not starting with \`\_\`, which the local AST script skipped).
> \
> &#x20;  \- Check dynamic Tk callbacks (\`command=\`, \`.bind\`, \`.after\`, \`.protocol\`, \`getattr\`, \`hasattr\`, duck-typing) and \`tests/\*\*\` before upgrading any symbol from \`UNVERIFIED-DEAD\` to \`VERIFIED-UNREFERENCED\`. Distinguish harmless dead code from bug-prone/misleading dead code.
> \
>
> \
> \## 4. Mandatory Output Format Per Finding
> \
> \- \*\*ID & Title:\*\* \`[SCAN-XXX] \<Short factual title>\`
> \
> \- \*\*Wave & Assessed Severity:\*\* Wave 0 / Wave 1 / Wave 2 / Wave 3 — justify severity by real impact, likelihood, reachability, and recoverability
> \
> \- \*\*Evidence Label:\*\* \`SOURCE-OBSERVED + NEEDS-REPRO\` | \`REPORTED + NEEDS-REPRO\` | \`UNVERIFIED-DEAD\` | \`VERIFIED-UNREFERENCED\`
> \
> \- \*\*Location:\*\* \`\<path>:\<start>-\<end>\` (\`\<Symbol>\`)
> \
> \- \*\*Verbatim Snippet:\*\* 2–8 exact lines from \`8affb7c5\`
> \
> \- \*\*Failure Mechanism & Minimal Verification Probe:\*\* exact trigger + how to prove it fails before any fix
> \
>
> \
> End with a compact deduplicated summary table and an explicit \*\*Verification Boundary\*\* (exact files/line ranges read vs not read).
> \
>
> \
> if you have trouble of mapping misora.py
> \
> there is a split part and mapping on&#x20;
> \
> D:\Reference\Misora-Reference\references\misora_parts
> \
> D:\Reference\Misora-Reference\references\misora_parts\00_INDEX_misora.md

<details><summary>2 previous messages</summary>

> I’m using the repository’s pre-meeting audit guidance because this is a strict, read-only reliability review. I’ll ground every result in the pinned commit and keep the report limited to newly supported evidence.
>
> I found a concrete T‑03 mechanism: recycled All Script cards are rebound without resetting their active/inactive colours, so an off-screen previously active pooled card can reappear purple as a different inactive box. I’m finishing the data-integrity and dead-code pass now; no files have been changed or tests run.
</details>

Audited pinned `8affb7c53b6af6047ace423c7e4d830a978eb644` (`v1.4.15`) read-only. Two new actionable findings; no source, config, test, or artifact files were changed.

## [SCAN-001] Recycled All Script cards retain stale active styling

- **Wave & assessed severity:** Wave 2 — Medium. A visible, repeatable UI-state defect in virtualized All Script; no document data is altered.
- **Evidence label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:12041-12060` (`_bind_as_pool_card`), `misora.py:12188-12220` (`_layout_as_visible_cards`)
- **Verbatim snippet:**

```python
card.bound_box_idx = box_idx
card.bound_box_uid = new_uid
self._patch_as_card_header(card, box_idx)
self._populate_as_card_body(card, box_idx)

if prev_idx != box_idx or prev_uid != new_uid:
    try:
        card.txt_body.yview_moveto(0.0)
```

- **Failure mechanism & minimal verification probe:** `_layout_as_visible_cards()` removes off-screen cards from the visible map and reuses them for newly visible boxes. `_bind_as_pool_card()` resets only identity, header/body, and inner scroll; it never calls `_apply_as_card_visual_state(..., False)`. If the recycled card was active/purple before leaving the viewport, it can render as an inactive new box while retaining purple styling. Open a multi-box story in All Script, activate a card, scroll far enough that its pool widget is reused, then inspect the newly displayed inactive card’s background/border.

## [SCAN-002] Structural paste/cut-undo loses immutable JP-key association

- **Wave & assessed severity:** Wave 1 — Medium. XUAT synchronization can silently omit a pasted or restored dialogue box. The primary story save succeeds, making the omission easy to miss; recovery is possible by manually restoring the XUAT entry.
- **Evidence label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:11433-11447` (`on_box_paste`), `misora.py:13787-13852` (`_build_xuat_batch_targets`), `misora.py:15800-15819` (`_apply_delta`)
- **Verbatim snippets:**

```python
for offset, snap in enumerate(snaps_to_apply):
    target_idx = ins_idx + offset
    self.current_doc.insert_box(target_idx, snap)
    self._modified_boxes.add(target_idx)

self.undo_journal.record(
    BoxStructuralDelta(
```

```python
orig_key = ""
if b_uid is not None:
    # Prefer document's orig_jp_map before global sync_manager cache; no positional fallback
    orig_key = orig_jp_map.get(b_uid, "") or self.sync_manager.get_jp_key(b_uid, "")
```

```python
if not orig_key:
    if b_idx >= 0:
        meta["ineligible_indices"].add(b_idx)
    if b_uid is not None:
        meta["ineligible_uids"].add(b_uid)
    continue
```

- **Failure mechanism & minimal verification probe:** Insert and undo-redo recreate records with new runtime UIDs, but neither path establishes `_original_jp_by_uid[new_uid]` or a `sync_manager.register_jp_key(new_uid, ...)` entry. The sync target builder explicitly skips boxes without an immutable JP key. Copy a Japanese source box, Paste Box → Insert, edit the pasted box’s English text, then Save with XUAT sync enabled. Verify its UID is absent from both JP-key maps and that its XUAT line is unchanged while the primary document saves.

## [SCAN-003] Twelve production methods are verified unreferenced

- **Wave & assessed severity:** Wave 3 — Low. No direct runtime fault; retained code can mislead maintainers and preserve obsolete pathways.
- **Evidence label:** `VERIFIED-UNREFERENCED`
- **Location:** `core/xunity_sync.py:188-190` (`clear_jp_keys`) and symbols below.
- **Verbatim snippet:**

```python
def clear_jp_keys(self) -> None:
    """Clear cached Japanese source keys."""
    self.jp_source_cache.clear()
```

- **Failure mechanism & minimal verification probe:** A pinned-tree search across production code, `tests/**/*.py`, and `.bat` launchers found only each declaration. Exact callback/binding/string-name checks found no `command=`, `.bind`, `.after`, `.protocol`, `getattr`, or `hasattr` dispatch reference. Minimal verification is `git grep -n <symbol> 8affb7c5 -- '*.py' '*.bat'`, which returns only its declaration.

| Symbol | Location |
|---|---|
| `CleanupAnalysis.selected_candidates` | `core/xuat_cleanup.py:110-111` |
| `FontManager.resolve_font_family` | `core/font_manager.py:223-230` |
| `XUnitySyncManager.clear_jp_keys` | `core/xunity_sync.py:188-190` |
| `_ReplaceRowProxy.winfo_viewable` | `misora.py:1626-1627` |
| `_copy_single_card_dialogue` | `misora.py:10632-10638` |
| `_card_shortcut_wrap` | `misora.py:10640-10650` |
| `_on_cont_mousewheel` | `misora.py:10681-10687` |
| `_resize_cont_canvas` | `misora.py:10689-10696` |
| `_nearest_continuous_box_to_index` | `misora.py:12514-12516` |
| `on_open_bepinex_folder` | `misora.py:16906-16908` |
| `ImportFromXUATDialog._build_section_header` | `misora.py:20768-20780` |
| `ImportFromXUATDialog._select_candidate` | `misora.py:21424-21425` |

### Deduplicated summary

| ID | Wave | Severity | Outcome |
|---|---:|---:|---|
| SCAN-001 | 2 | Medium | Concrete stale-purple root cause identified |
| SCAN-002 | 1 | Medium | Immutable JP key not carried through structural insert/restore |
| SCAN-003 | 3 | Low | 12 methods verified unreferenced |

Wave 0 produced no new finding: the existing `Tcl_AsyncDelete` teardown watch remains `SOURCE-OBSERVED + NEEDS-REPRO`. The teardown code does cancel pending jobs and signals workers, but a monolithic test reproduction is still required before attributing the interpreter-shutdown warning to one remaining lifecycle defect.

The five remaining `winfo_ismapped()` uses were reviewed. The select-box and comparison-frame calls only repeat `pack()` when mapping is unavailable; the ruler calls fall back to fixed offsets. I found no T-01-class dual-pack mechanism. T-08a geometry clamping and T-08b snap-half clipping remain manual-QA items; source inspection alone did not establish a new defect.

### Verification boundary

Read against the pinned commit: required Layer 0/1 docs; `misora.py` targeted ranges covering geometry, teardown, workers, All Script rendering/navigation, visibility checks, structural edits, undo/redo, save/XUAT sync, and cleanup dialogs; `core/story_ast.py` structural APIs; `core/xunity_sync.py`, `core/xuat_cleanup.py`, and `core/font_manager.py` relevant ranges; prior AST/priority reports; and pinned-tree cross-references including tests.

Not read in full: the remaining `misora.py` methods, all test bodies, full XUAT cleanup execution implementation, UnityPy runtime behavior, and live Windows/Tk behavior. No tests were run; the reported 516-test baseline was treated as supplied evidence.
