VERDICT: CHANGES REQUIRED

BLOCKERS
1. Windows git-binary planting — Draft §2.A.1 spawns bare `git` with `cwd=repository_root`. CreateProcess/`shutil.which` search the caller's CWD before PATH, so `riri split .` run from inside a hostile repo executes a planted `git.exe`/`git.cmd`. Resolve git to an absolute path once; reject any binary resolving beneath `repository_root`.
2. Env/config redirection — §2.A.1 overrides only `core.fsmonitor`. Inherited `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_CONFIG_COUNT/KEY/VALUE`, `GIT_CONFIG_PARAMETERS` silently retarget `ls-files`/`check-ignore` → fail-open ignore verdicts. Strip all `GIT_*`; add `--no-optional-locks --no-pager`, `GIT_TERMINAL_PROMPT=0`. Do NOT null `GIT_CONFIG_GLOBAL` (spec §5 requires global-exclude fidelity); never inject `safe.directory` — keep exit-128→fallback.
3. Fallback untracked fail-open — §2.C applies the untracked guard only in `git_cli` mode. With git absent/128/timeout, untracked private files (not ignored, not in `SENSITIVE_NAMES`) are included by default and permanently committed (spec §5/§8 leak row). Fallback must label candidates `tracked_unknown` and require explicit opt-in before Gate 5 generation.
4. Negation/pruning inversion — §2.B.6 "inspect carefully" when `!negation` exists under an ignored directory re-includes files Git keeps excluded (Git never descends excluded parents; gitignore(5)) → leak. Prune on the directory's own last-match; descendant negations are void. Also casefold patterns on case-insensitive filesystems (`core.ignorecase`), else `*.LOG` misses `debug.log`.
5. Name-only self-exclusion — §2.B.3 excludes any directory merely containing `.ai-code-splitter-root.json`/`handoff-manifest.json`, unlike `engine._is_root_owned`/`_owned_part_dir` (tool_id + version validation) → legitimate fixtures/foreign files silently dropped; legacy owned `*_part` packs are not pruned → self-ingestion. Reuse content-validated ownership, bounded marker reads; never glob `*_part`.
6. check-ignore contract unpinned — §2.A.1: batch exit 1 = "none ignored", not error; `-v -z` emits NUL quadruples and negated (`!`) matches are printed yet mean NOT ignored; `--non-matching` is required for a total map; handoff visibility needs `--no-index` plus directory-and-child probes, else already-tracked handoff files mask matching rules (false "visible", spec §6.1).
7. Parity break — §2.D projects parts via `estimator.py` SAMPLE_BYTES sampling; Gate 5 splits exact bytes → previews diverge (spec §7 parity). Use exact streaming line/byte/EOL counts for split targets (≤64 MiB); defer raw/lf SHA-256 to Gates 4–5 (spec §4.3, §6 step 4 already own hashing).

RISKS
- Sparse-checkout/deleted tracked paths appear in `ls-files` but not on disk: intersect with walk; record `missing_from_worktree`.
- 10 s per-chunk git timeout × N chunks can exceed the 30 s scan budget: one shared monotonic deadline; never mix partial git results with fallback.
- `SECRET_PATTERNS.findall` materializes matches: per-file byte/match caps, chunk overlap ≥ max pattern span, `_is_binary` skip, strict UTF-8 path decode (fail-closed).
- Stage/prev prefix pruning is name-based: emit rollups; also cover `.riri-purge-stage-*`, `*_part.tmp-*`, `.backup-*` (`_is_interrupted_part_stage`).
- Prune `handoff_root` by canonical casefolded path equality, not string prefix.

CONCRETE FIXES
- Lock argv: sources `git --no-optional-locks --no-pager -c core.fsmonitor=false -c core.untrackedCache=false check-ignore --stdin -v -z --non-matching` (index-aware); visibility (same prefix) `check-ignore --no-index -v -z -- <handoff_rel> <handoff_rel>/handoff-manifest.json`; `ls-files -z`; `communicate()` with shared deadline; 128→fallback, 1→none-ignored.
- Exit table: dry-run 0 = plan (truncation ⇒ `inventory_complete=false` + reasons), 3 = `requires_confirmation` (parity with `--confirm-existing`), 2 = policy/ignore-conflict/hard-cap breach without override; Gate 5 `split` mirrors 3 absent a confirmation flag.
- Fallback parser: deeper `.gitignore` overrides shallower, last match wins, excluded-parent negation void, FS-aware casefolding, unsupported syntax ⇒ exclude scope; generation gated on opt-in.
- Gate 3 stays hash-free; exact counts only. Answer to Q5: defer dual hashing.