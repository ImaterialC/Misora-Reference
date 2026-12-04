# Misora: Story Editor — Bug & Blocker Report

**Review date:** 2026-12-05  
**Repository:** [ImaterialC/Misora-Editor](https://github.com/ImaterialC/Misora-Editor)  
**Branch / reviewed HEAD:** `main` @ [`0fcfbc3a87673a7fbdfe8d933c0240fcd7801992`](https://github.com/ImaterialC/Misora-Editor/commit/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992)  
**Application code version:** `1.4.15.32` (`__init__.py`)  
**Review mode:** Read-only static source and test-coverage review. No repository files, branches, issues, or pull requests were changed.

## 1. Executive summary

This review identified **three new source-observed defects** in Search / Project Search and **two already-tracked project blockers**. It also found a verification-process gap: the current repository workflow set contains a Google Drive backup workflow, but no automated test workflow.

| ID | Priority | Finding | Evidence |
|---|---|---|---|
| ME-001 | P2 | Empty open text buffers are treated as missing snapshots, so search can return matches from stale disk contents | Source-observed |
| ME-002 | P2 | CSV and TSV are supported by single-file search but omitted from recursive folder/project search | Source-observed |
| ME-003 | P2 | Project-root fallback can recursively include `BepInEx/plugins/` and `BepInEx/config/` when translation folders are absent | Source-observed |
| Existing T-08b | P2 | Snapped half-screen layout still has documented overflow; manual QA is partial | Existing confirmed / partial-QA record |
| Existing T-16 | P2 | Intermittent XUAT information popup during Save remains unverified and requires reproduction | Existing report / needs-repro record |

The three new findings are justified by source control flow, but were **not reproduced in a running desktop application during this review**. They should be treated as high-confidence static findings pending a focused runtime reproduction and regression test.

## 2. New findings

### ME-001 — Empty open text buffer falls back to stale disk content

**Priority:** P2 — search correctness / unsaved-document consistency  
**Evidence:** Source-observed; runtime reproduction pending  
**Affected code:**

- [`ui/mixins/search_replace.py`, lines 278–300](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/ui/mixins/search_replace.py#L278-L300)
- [`ui/mixins/search_replace.py`, lines 420–433](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/ui/mixins/search_replace.py#L420-L433)
- [`core/search_engine.py`, lines 484–487](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/core/search_engine.py#L484-L487)
- [`core/search_engine.py`, lines 397–403](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/core/search_engine.py#L397-L403)

**What happens**

`on_start_search()` snapshots an open plain-text document whenever `plain_text` is not `None`, including the valid empty string (`""`). Later, both the UI worker path and the directory-search path retrieve that snapshot using an expression equivalent to:

```python
mem_doc = mem_docs.get(path) or mem_docs.get(resolved_path)
```

An empty string is falsey. When the stored snapshot is `""`, the lookup therefore produces `None`. `search_file()` interprets `None` as “no in-memory text supplied” and reads the file from disk instead. The search can consequently report matches from the old saved file even though the open editor buffer has been cleared.

**User impact**

Search results can disagree with the visible, unsaved document. In a destructive workflow, a user may navigate to a result that no longer exists in the current buffer or make a replacement decision based on stale content.

**Suggested reproduction**

1. Create and open a `.txt` file containing a unique token, for example `OLD_SEARCH_TOKEN`.
2. Clear the open document in the editor without saving it.
3. Search for `OLD_SEARCH_TOKEN` using Current scope. Also check Folder scope with the file open.
4. Observe whether the old token is still returned from the saved disk copy.

**Expected behavior**

An explicitly captured empty string must be treated as a valid snapshot. Search should return no match for content that is absent from the current in-memory buffer.

**Regression coverage gap**

[`tests/test_p3_s08_search_roots_focus.py`, lines 169–201](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/tests/test_p3_s08_search_roots_focus.py#L169-L201) verifies a non-empty in-memory text snapshot, but does not cover the empty-string case.

**Suggested engineering direction**

Use key-presence / explicit `is not None` logic when resolving the snapshot, rather than boolean fallback. Add a regression test where the disk file contains the token but the open buffer is empty.

---

### ME-002 — CSV and TSV are omitted from recursive folder/project search

**Priority:** P2 — inconsistent search coverage  
**Evidence:** Source-observed; runtime reproduction pending  
**Affected code:**

- [`core/search_engine.py`, lines 397–403](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/core/search_engine.py#L397-L403)
- [`core/search_engine.py`, lines 449–469](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/core/search_engine.py#L449-L469)

**What happens**

`search_file()` accepts `.txt`, `.json`, `.csv`, and `.tsv` when text search is enabled. However, `search_directory()` builds its candidate extension list using only `.txt` and `.json` for text files. The recursive file walker filters against that narrower list, so `.csv` and `.tsv` files are never passed to `search_file()` during Folder or Project search.

**User impact**

The same supported file can be searchable when opened directly but invisible to a recursive search. This can lead to incomplete project-wide results without an explicit skipped-file warning.

**Suggested reproduction**

1. Create a folder containing `sample.csv` and `sample.tsv`, each with a unique search token.
2. Run a direct search on either file, then run the same query in Folder scope.
3. Compare the results.

**Expected behavior**

The set of supported text extensions should be consistent between direct-file and recursive search, unless CSV/TSV are intentionally excluded from recursive search by a documented product contract.

**Regression coverage gap**

No current directory-search test was found that asserts CSV/TSV inclusion or intentional exclusion.

**Suggested engineering direction**

Align the extension policy used by `search_directory()` with `search_file()` and add a recursive-search test covering both `.csv` and `.tsv`.

---

### ME-003 — Project-root fallback can scan BepInEx plugins and config directories

**Priority:** P2 — Project Search scope boundary violation  
**Evidence:** Source-observed; runtime reproduction pending  
**Affected code:**

- [`ui/mixins/search_replace.py`, lines 45–80](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/ui/mixins/search_replace.py#L45-L80)
- [`core/search_engine.py`, lines 460–469](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/core/search_engine.py#L460-L469)
- [`tests/test_p3_s08_search_roots_focus.py`, lines 265–295](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/tests/test_p3_s08_search_roots_focus.py#L265-L295)

**What happens**

`_resolve_project_search_roots()` documents a critical invariant that `BepInEx/plugins/` and `BepInEx/config/` must be excluded. It first tries to return existing `Text` and `RedirectedResources` directories under known translation roots. If none of those directories exist, it falls through to the generic-directory branch and returns `[proj_dir]` for most valid directory names.

When the chosen project directory is a game root or a `BepInEx` root with no recognized translation directories, this fallback returns the broad root. `search_directory()` then walks it recursively with `os.walk()` and does not prune `plugins` or `config` from its directory list. Files below those directories can therefore enter Project Search despite the stated invariant.

**User impact**

Project Search can include unrelated plugin binaries and configuration text in its results. This expands the search outside the intended translation roots, can create noise and slow scans, and may expose unrelated local configuration strings in the result pane.

**Suggested reproduction**

1. Create a test game directory with `BepInEx/plugins/Example/plugin.unity3d` and `BepInEx/config/example.cfg`.
2. Do not create `BepInEx/Translation/en/Text`, `BepInEx/Translation/en/RedirectedResources`, or an alternate `Translation/en` root.
3. Select the game directory (or its `BepInEx` directory) as Project Root and inspect the roots returned by `_resolve_project_search_roots()`.
4. Run Project Search for content placed in a searchable file under `plugins` or `config`.

**Expected behavior**

If no recognized translation roots exist, Project Search should not silently broaden to a root that contains explicitly forbidden directories. The chosen fallback should preserve the exclusion invariant, either by declining the invalid root or by explicitly pruning forbidden subtrees.

**Regression coverage gap**

[`tests/test_p3_s08_search_roots_focus.py`, lines 265–295](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/tests/test_p3_s08_search_roots_focus.py#L265-L295) tests cases where translation `Text` and `RedirectedResources` folders exist, including the “Text only” case. It does not test the fallback when neither translation folder exists.

**Suggested engineering direction**

Add a test for the no-translation-root case and make the fallback explicitly preserve the plugins/config exclusion rule. Do not rely only on the selected root’s final directory name to enforce exclusions.

---

## 3. Existing tracked blockers (not new findings)

These items are already recorded in the repository’s active bug ledger and are included here to distinguish new audit findings from known project work.

### T-08b — Narrow / snapped-window layout overflow

**Priority:** P2  
**Repository status:** `CONFIRMED` + `PARTIAL-QA`; remains active.

The active bug ledger records overflow in snapped half-screen layouts at approximately 960px / 768px with 125% DPI. In the recorded Windows 11 two-monitor run, checks M-3/M-4/M-5 passed, while M-1/M-2 did not pass because the top header/ribbon still overflowed. The ledger says closure requires the approved fix and M-1/M-2 passing on the target environment.

Source: [`docs/project/BUGS.md`, lines 8–11](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/docs/project/BUGS.md#L8-L11).

### T-16 — Intermittent XUAT information popup during Save

**Priority:** P2  
**Repository status:** `REPORTED` + `NEEDS-REPRO`; not confirmed by the recorded source audit.

The bug ledger describes an intermittent low-character-count XUAT information popup reportedly appearing during Save. The recorded source audits examined older `v1.4.15.11` and `v1.4.15.17` baselines and did not locate the popup in the inspected Save/sync paths. A screenshot, exact popup text, and matching `misora_debug.log` excerpt are still needed. This review did not independently reproduce or confirm T-16.

Source: [`docs/project/BUGS.md`, lines 8–11](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/docs/project/BUGS.md#L8-L11).

---

## 4. Verification and release-gate blockers

### No automated test workflow is configured in the current repository tree

The current `.github/workflows/` tree contains `backup-to-gdrive.yml`, which runs on pushes and performs repository backup / Gemini index generation. No unit-test, static-check, or build workflow is present in the current `main` tree. The latest observed GitHub Actions runs were successful backup runs, not test runs.

Sources:

- [Current workflow directory](https://github.com/ImaterialC/Misora-Editor/tree/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/.github/workflows)
- [`backup-to-gdrive.yml`](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/.github/workflows/backup-to-gdrive.yml)

**Impact:** future regressions can be merged without a repository-enforced automated test result. This is a verification-process blocker, not a claim that the latest code is failing.

### Recorded test status is targeted, not a full-suite pass

`PROJECT_STATE.md` records the MOD-13 Windows 11 / Python 3.12.10 targeted gate as **196/196 PASS across 30 suites**. It also records **713 discovered tests**, explicitly warning that discovery count is not evidence that all 713 tests passed in one full-suite run. The document advises rerunning the target Windows gate before relying on a later code baseline.

Source: [`PROJECT_STATE.md`](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/PROJECT_STATE.md).

The recorded project-state snapshot is at code commit `586e77ab4c27823f79f2208566128ad644483f4d`; the currently reviewed `0fcfbc3` HEAD is a later documentation-map merge. No claim is made here that the full 713-test suite has passed.

### Historical fixture and Tk teardown debt is not a fresh failure report

`docs/project/TEST_DEBT.md` records older fixture-dependent failures/skips involving `storydata_1001005.unity3d` and a historical cross-test `Tcl_AsyncDelete` teardown abort. The same document marks these as historical observations / needing current reproduction. This review does not elevate them into new confirmed current defects.

Source: [`docs/project/TEST_DEBT.md`](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/docs/project/TEST_DEBT.md).

---

## 5. Recommended triage order

1. **ME-003:** cover the no-translation-root fallback first, because it violates the explicit Project Search exclusion boundary.
2. **ME-001:** correct empty-snapshot handling and test both Current and recursive scopes against stale disk content.
3. **ME-002:** align recursive extension selection with direct-file support and test CSV/TSV.
4. Re-run the documented Windows 11 / Python 3.12.10 targeted gate against the current code baseline, then run and record the full suite separately if the supported environment permits.
5. Add a GitHub Actions test workflow so future changes have an automated verification gate.
6. Keep T-08b and T-16 in their existing evidence states; do not close T-08b without the missing manual checks or relabel T-16 as confirmed without a reproduction.

## 6. Review scope and limitations

- Reviewed the current `main` source and project guidance through GitHub repository contents and metadata.
- Inspected SearchReplaceMixin, the core search engine, relevant existing regression tests, the active bug ledger, test-debt record, project-state snapshot, workflow tree, and recent repository activity.
- This was a **read-only static audit**. No code was edited, no GitHub issue or pull request was created, and no repository state was changed.
- **No Python/Tkinter test suite was executed as part of this review.** The new findings are source-observed and their reproduction steps are proposed test cases, not claimed test results.
- The available project documentation describes Windows 11 / Python 3.12.10 as the target verification environment. Manual UI behavior, actual file-system traversal on Windows, and the complete test suite remain to be validated there.

---

## 7. Primary references

- [Repository — current `main`](https://github.com/ImaterialC/Misora-Editor/tree/main)
- [Reviewed HEAD `0fcfbc3`](https://github.com/ImaterialC/Misora-Editor/commit/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992)
- [Project operating contract (`AGENTS.md`)](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/AGENTS.md)
- [Current project state (`PROJECT_STATE.md`)](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/PROJECT_STATE.md)
- [Active bug ledger (`docs/project/BUGS.md`)](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/docs/project/BUGS.md)
- [Test debt (`docs/project/TEST_DEBT.md`)](https://github.com/ImaterialC/Misora-Editor/blob/0fcfbc3a87673a7fbdfe8d933c0240fcd7801992/docs/project/TEST_DEBT.md)
