# Issue #46 Phase 1 Implementation Report — MeCab Render-Only Furigana, Dual-Backend Tokenizer & DEC-26

- **Target repo / branch:** `D:\Misora-Editor` · `feat/mecab-render-ruby-dec26` (base `main@6ec841c8f1d608d8714837f04f17455fa95794d1`)
- **Plan baseline:** `Issue46_MeCab_Ruby_Implementation_Plan.md` (Rev 3, `786c4d76`)
- **Scope:** Phase 1 core & GUI production modules only (tests, CI workflows, symbol index, and docs handed off to Phase 2)
- **Version pin:** `__version__ = "1.4.15.38"` (unchanged)

## Audit Corrections & Plan Simplifications Applied

1. **All Script pool dispatch timing (Flag 1):**
   - Verified `ui/mixins/all_script_view.py:1364–1375`: recycled cards from `free_cards` are bound via `_bind_as_pool_card(card, b_idx)` (which calls `dual.populate_pool_card_source(card, b_idx)`) **11 lines before** `cont_canvas.itemconfigure(card.win_id, state="normal", ...)`, while all free/hidden cards have `bound_box_idx = None`.
   - `DualViewController.populate_pool_card_source()` therefore gates async dispatch on `self.active and all_script and card.winfo_exists() and card.bound_box_idx == box_index` instead of `itemcget(win_id, "state") != "hidden"`, preventing newly scrolled-in cards from being silently skipped.
2. **Display-mode & fallback transitions (Flag 2):**
   - `Wakati` mode (`reading_target == "wakati"`) always renders in `tk.Text` (`txt_raw_text` / `source_text`) using `result.inline_text` even when `render_style == "ruby"`, so single-spaced word segmentation is visible by default.
   - Navigating to any cache-miss, untrusted, error, unmatched, or Box 0 state immediately switches the active body mode back to `"text"` (or `"box0"` in Dual View), ensuring the previous box's `RubyCanvasView` never lingers on screen.
3. **Runtime teardown & cache identity isolation (Flag 3):**
   - `MecabRuntime._worker_loop()` checks `self._shutting_down` atomically under `_state_lock` before enqueuing into `_completed_queue`, clears local `callback = None` in `finally:`, and `shutdown()` drains `_completed_queue` both before and after `worker.join(timeout=1.5)`. All UI async callbacks capture `weakref.ref` to avoid strong cycles.
   - Cache keys isolate `(text, resolved_backend, exe_identity, effective_dic_identity, probed_charset, reading_target)` and `sync_from_config()` clears retained probe metadata and LRU cache when `exe_identity` changes, preventing cross-backend or cross-executable leakage while preserving warm cache hits across `stop_worker()` and 120 s idle timeouts.
   - Added `MecabSupervisor.ensure_worker_ready()` so first-use cold starts run `-D` once rather than twice.
4. **Win32 pipe sizing & `-D` probe reliability (Flag 4):**
   - `_spawn_win32_process()` passes `PIPE_BUFFER_SIZE = 65536` to `CreatePipe` (preventing blocking `WriteFile` calls on 16–32 KiB chunks).
   - `-D` probe closes child stdin immediately (`close_stdin_immediately=True`) and calls `WaitForSingleObject` before `GetExitCodeProcess` (`wait_exit()`), preventing premature `STILL_ACTIVE (259)` reads on Windows.
5. **Over-engineering simplifications (Flag 5):**
   - **Chunked stdout reads without `BufferedReader`:** `_WorkerHandle._read_stdout_loop()` reads `buffering=0` pipes in `16384`-byte chunks with a local `bytearray` line splitter, and each reader thread closes its own stream in `finally:` — avoiding cross-thread `BufferedReader.close()` races while keeping warm latency low and `stop_worker()` non-blocking.
   - **Single `var_raw_text_transform` trace:** `BottomDockMixin` owns the single host trace (`_mecab_transform_trace_id`); `DualViewController` only installs its own fallback trace when `_mecab_transform_trace_id is None` (standalone tests), eliminating double synchronous `refresh_source()` calls on MeCab toggle while still handling programmatic `.set("Original")`.
   - **Safe request deduplication:** When an identical `(text, config_signature, doc, box_idx)` request is already in flight for a surface, `_refresh_raw_text_panel()` / `refresh_source()` / `populate_pool_card_source()` skip re-dispatch without bumping `gen`, avoiding stale self-cancellation.
   - **Compact index-safe okurigana stripping:** `_to_hira_units()` groups base + combining/half-width dakuten/handakuten pairs (`\u3099`, `\u309a`, `\uff9e`, `\uff9f`) into `(orig_start, orig_end, hira)` tuples without unnecessary full grapheme clustering.
   - **Minimal pool slot cleanup:** `_as_slot_gens` and `_as_slot_inflight` hold pure scalars keyed by `as_slot:<win_id>`, pruned during `_sync_pool_cards()` and cleared in `DualViewController.destroy()` with zero cross-owner `<Destroy>` bindings.
   - **Silent draft-edit spawn hold:** `_SpawnHoldActiveError` aborts in-flight multi-span loops immediately via live `consent_checker()` without spamming error toasts while editing paths in Options.

## Changed Files (13)

- **New:** `core/mecab/__init__.py`, `core/mecab/config.py`, `core/mecab/formatter.py`, `core/mecab/supervisor.py`, `core/mecab/python_backend.py`, `core/mecab/runtime.py`, `ui/ruby_layout.py`, `ui/ruby_view.py`
- **Modified:** `core/raw_text_snapshot.py`, `ui/mixins/bottom_dock.py`, `ui/dual_view.py`, `ui/dialogs/options_modal.py`, `misora.py`

## Verification Run

- Single BOM-safe syntax check (`py -3.12 -B -W error::SyntaxWarning`): `SYNTAX PASS: 13`, zero `.pyc` files generated.
- Static invariant checks: zero `Offline Plugins` in `options_modal.py`, zero ` · ` in `dual_view.py`, zero `ttk.Combobox(` in `dual_view.py` / `bottom_dock.py`, zero module-scope `import misora` in extracted modules, untouched `__init__.py`, `atlas_supervisor.py`, `all_script_view.py`, and `mtl_drawer.py`.
