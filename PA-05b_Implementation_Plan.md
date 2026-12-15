# PA-05b Implementation Plan — Offline Translator Plugins & DEC-25 Supervised Subprocess Amendment

**Target Baseline:** `ImaterialC/Misora-Editor` · branch `feat/pa-05b-offline-mtl-plugins` (from `main@7572f21a7c2e6e1e599c4758aa8d975ca673b574`) · Issue #40 (`#7710610334`, `#7712053472`, `#7718916477`, `#7725923694`)  
**Frozen / Out of Scope:** Custom Offline CLI (`PA-05b2`), `PA-05c` (Tier-2 writes/Restore), `PA-06`, MeCab, proprietary DLLs/binaries, `__version__ = "1.4.15.38"`, legacy PNGs (`DEC-04`), `resolve_xuat_text_roots()`, `_clearable_xuat_sets()`.

---

## 1. Environment Check Result (Windows 11)
- Verified `py -V:3.12-32` resolves to `C:\Users\Cornelia\AppData\Local\Python\pythoncore-3.12-32\python.exe` with `reparse=False` (`is_symlink=False`, `is_junction=False`) across all path components.
- **Implication:** `DEC-25` S2 strict reparse-point / symlink rejection (`FILE_ATTRIBUTE_REPARSE_POINT`) works on standard `pymanager` 32-bit Python installs without weakening symlink checks. If a user selects a shim/junction, fail closed with an actionable message pointing to the real 32-bit `python.exe`.

---

## 2. Plugin & Supervisor Architecture

### 2.1 Static Built-in Registry (`core/mtl_plugins/`)
No dynamic third-party discovery or `importlib` scanning. Static registry behind `core/mtl_engine.py`:
- `core/mtl_plugins/__init__.py`: `OFFLINE_ENGINES` tuple (`"Local / Sugoi"`, `"Custom Offline HTTP"`, `"ATLAS V14 (32-bit Bridge)"`), `OfflinePluginRuntime` container (holds `AtlasSupervisor`), `get_offline_plugin(engine_id)` fail-closed lookup, shared S1 consent/identity helpers.
- `core/mtl_plugins/http_transport.py`: Dedicated `DEC-25` S8 loopback-only HTTP transport (strictly separate from `AUDIT-002` `_validate_llm_endpoint_url()`):
  - Accepts `http://` or `https://` with **IP literals only** (`127.0.0.0/8` or `[::1]`).
  - Rejects DNS hostnames (including `localhost` and `*.localhost`), userinfo (`user:pass@`), proxies (`urllib.request.ProxyHandler({})`), and all HTTP redirects (custom `HTTPRedirectHandler` raising immediately).
  - Enforces connect/read timeout (`cfg.timeout_sec`) and strict response byte cap (e.g., 1 MiB) via bounded `resp.read(MAX_BYTES + 1)`.
- `core/mtl_plugins/sugoi_plugin.py`: Preserves `"Local / Sugoi"` ID and existing Sugoi (`{"message": "translate", "content": text}`) + LibreTranslate (`:5000`/`translate` -> `{"q", "source", "target", "format": "text"}`) wire shapes over S8 transport, gated by live S1 consent bound to `local_mtl_url`.
- `core/mtl_plugins/custom_http_plugin.py`: `"Custom Offline HTTP"` frozen to `POST` UTF-8 JSON `{"text", "source", "target"}` -> `{"translation": "..."}` over S8 transport, optional `Authorization: Bearer <token>`, gated by live S1 consent bound to `custom_offline_http_url`. Explicitly rejects any unresolved `"dpapi:"` token string before network I/O.
- `core/mtl_plugins/atlas_supervisor.py`: App-owned persistent supervisor for `"ATLAS V14 (32-bit Bridge)"` (Win32 suspended launch, Job Object, NDJSON stdio, stderr drain, 300s idle timer, two-tier cancel).
- `core/mtl_plugins/atlas_worker.py`: MIT stdlib-only 32-bit Python worker (`-I -B`), `AtleCont.dll` `cdecl` lifecycle, native stdout isolation, strict `cp932` pre-encode.
- `core/mtl_plugins/atlas_plugin.py`: Adapter calling `OfflinePluginRuntime.atlas_supervisor.translate(...)`, handling `\n` and `__M_<n>__` preservation.

### 2.2 `core/mtl_engine.py` Dispatch & Fail-Closed Routing
- Extend `MTL_ENGINES` with `"Custom Offline HTTP"` and `"ATLAS V14 (32-bit Bridge)"`.
- `MTLEngine(config, *, plugin_runtime=None)` and `MTLEngine.translate(text, config=None, xuat_cache=None, *, cancel_event=None, plugin_runtime=None)`:
  1. `PA-05a` XUAT cache gating (unchanged).
  2. Single `TagMasker.mask(text)` pass when `cfg.protect_tags` is True.
  3. Exact engine match: `"Google"`, `"DeepL"`, `"LLM / OpenAI"`, `"XUAT Cache"`, or static offline plugin registry.
  4. **Fail closed:** unknown, malformed, unavailable, or unsupported `active_engine` raises `ValueError` — **zero fallback to Google/online engines**.
  5. Single `TagMasker.unmask(translated, tag_map)` pass.
- `translate_async(..., cancel_event=None, plugin_runtime=None)` propagates both `cancel_event` and `plugin_runtime` into `MTLEngine.translate()`. Existing positional/keyword signature stays 100% backward compatible for `test_mod_04` / `test_mod_12` monkey-patching.

### 2.3 Supervisor Ownership & Active Dispatch Sites
- `MisoraApp` owns one `self._mtl_plugin_runtime = OfflinePluginRuntime()` (never owned by per-request `MTLEngine` or `MtlDrawerMixin`).
- Propagate `plugin_runtime` + `cancel_event` across all active dispatch sites:
  1. `core/mtl_engine.py: translate_async`
  2. `misora.py: on_translate_current_box` (F8 single-box, preserves monotonic `_mtl_request_seq`)
  3. `misora.py: _on_mtl_all_script_translate_all` (passes batch `cancel_event` + `plugin_runtime`; `_cancel_mtl_all_batch()` sets `cancel_event`)
  4. `ui/mixins/mtl_drawer.py: _dispatch_mtl_drawer_engine` (uses `getattr(self, "_mtl_plugin_runtime", None)` + per-request `cancel_event`)
  5. `ui/mixins/mtl_drawer.py: _dispatch_mtl_all_box`
  6. `ui/dialogs/mtl.py: MTLSettingsDialog._on_test_connection` (cancels test `cancel_event` in `_cleanup_and_close()`)
  7. `ui/dialogs/mtl.py: TranslatorAssistantDialog` (single + Fetch All)
  8. `ui/dialogs/mtl.py: BatchTranslateDialog`
- **Deterministic teardown:** `MisoraApp._teardown_app_resources()` sets active cancel events and calls `self._mtl_plugin_runtime.shutdown()` (terminating Job Object / worker and cancelling the 300s idle timer).

---

## 3. Win32 Launch, Job Object, NDJSON & Placeholder Strategy (`DEC-25` S1–S7, S9)

1. **S1 Live Consent & Identity Binding:** Verified immediately before I/O in both the plugin adapter and `AtlasSupervisor`. Consent flags default to `False` and bind to provider identity (`local_mtl_url`, `custom_offline_http_url`, or canonical `(atlas_python32_path, atlas_dll_dir)`).
2. **S2 Binary & Path Validation:**
   - Reject relative paths, missing files, non-regular files, and any path component with `FILE_ATTRIBUTE_REPARSE_POINT` (symlinks/junctions).
   - Validate PE32 x86 header (`MZ` -> `e_lfanew` -> `PE\0\0` -> `Machine == 0x014C`) on both 32-bit `python.exe` and `AtleCont.dll`.
3. **S3 Suspended Launch + Atomic Job Object Containment (Win32 `ctypes`):**
   - Create `stdin`/`stdout`/`stderr` anonymous pipes; mark **only** the 3 child pipe handles inheritable.
   - Create Job Object (`CreateJobObjectW`) with `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` and no breakaway flags.
   - Build `STARTUPINFOEXW` with `PROC_THREAD_ATTRIBUTE_LIST` containing:
     - `PROC_THREAD_ATTRIBUTE_HANDLE_LIST` = `[child_stdin, child_stdout, child_stderr]` (strict stdio-only handle inheritance).
     - `PROC_THREAD_ATTRIBUTE_JOB_LIST` = `[hJob]` (atomic containment at creation).
   - Call `CreateProcessW` with `EXTENDED_STARTUPINFO_PRESENT | CREATE_SUSPENDED | CREATE_NO_WINDOW`, `bInheritHandles=True`, `lpApplicationName=python32_exe`, args `["-I", "-B", worker_py]`, `lpCurrentDirectory=atlas_dll_dir`, minimal `lpEnvironment` (`SystemRoot` ONLY).
   - Before `ResumeThread`: assert `IsProcessInJob(hProcess, hJob)` is True. On any error, `TerminateProcess` + close all handles + close Job (fail-closed). Close child-side pipe handles in parent immediately.
4. **S4/S5/S6 Native Stdout Isolation, Versioned NDJSON, Bounded Redacted Stderr:**
   - In `atlas_worker.py` startup (before DLL load): `SetErrorMode(0x0001 | 0x0002)`, `proto_fd = os.dup(1)`, redirect fd 1 -> `os.devnull` (`os.dup2`) so native DLL/CRT stdout noise cannot corrupt NDJSON framing.
   - `AtleCont.dll` `cdecl` lifecycle: `ctypes.CDLL(dll_path, winmode=0x00000008)` -> `AtlInitEngineData(0, 2, buf1, 0, buf2) == 0` (keep two 30,000-byte buffers alive until after teardown) -> `CreateEngine(1, 1, 0, b"General") == 1` -> `TranslatePair(cp932_bytes, byref(outp), byref(tmp), byref(size)) == 0` -> decode `cp932` -> `FreeAtlasData(ptr, None, None, None)` on non-null `outp`/`tmp` -> `DestroyEngine() == 1` + `FreeLibrary`.
   - Versioned single-line NDJSON (`{"v": 1, "id": <int>, "op": "hello"|"translate"|"shutdown", ...}`) with strict byte caps (64 KiB request / 128 KiB response).
   - Continuous daemon thread draining `stderr` into a bounded ring buffer (16 KiB) with `redact_secret()` applied.
5. **S7 Two-Tier Cancellation & 300s Idle Timer:**
   - Serialized single-flight execution queue inside `AtlasSupervisor` with monotonic `generation` counter and 300s idle timer.
   - **Tier 1 (Queued cancel):** If `cancel_event` is set while waiting for the worker lock/queue, abort that request immediately without disturbing active work.
   - **Tier 2 (Active cancel / timeout / protocol error):** Terminate worker generation (close Job Object / `TerminateProcess`), bump generation, fail the active request cleanly; next consented request spawns a fresh worker.
6. **S9 Newline & `__M_<n>__` Placeholder Preservation (Zero Double-Masking):**
   - `MTLEngine.translate()` performs the single `TagMasker.mask()` pass.
   - Before calling ATLAS `TranslatePair`, split masked text by `\n` (preserving empty lines), then split each line on `r"(__M_\d+__)"`.
   - Translate only non-empty plain text spans after strict `span.encode("cp932")` validation (reject unmappable chars cleanly before `ctypes`), then rejoin verbatim `__M_<n>__` tokens and `\n` in exact order.

---

## 4. `MTLConfig`, Migration, DPAPI & Transactional Save

### 4.1 New `MTLConfig` Fields (all safe defaults)
- `local_mtl_trusted: bool = False`, `local_mtl_trusted_url: str = ""`
- `custom_offline_http_url: str = "http://127.0.0.1:8080/translate"`, `custom_offline_http_token: str = ""`
- `custom_offline_http_trusted: bool = False`, `custom_offline_http_trusted_url: str = ""`
- `atlas_python32_path: str = ""`, `atlas_dll_dir: str = ""`
- `atlas_trusted: bool = False`, `atlas_trusted_identity: str = ""`

### 4.2 Migration & DPAPI Rules
- **One-time `localhost` -> `127.0.0.1` migration:** Executed strictly inside `MisoraApp._load_user_prefs()` on persisted `raw["mtl"]["local_mtl_url"]` (never inside `MTLConfig.from_dict()`). Leaves `local_mtl_trusted = False`.
- **DPAPI / Non-Windows token handling:**
  - Windows (`to_dict(secure=True)`): encrypt `custom_offline_http_token` via `protect_secret()` (fail-closed `DPAPISecurityError`).
  - Non-Windows (`sys.platform != "win32"`): never write plaintext `custom_offline_http_token` to disk (`to_dict(secure=True)` writes `""` unless preserving an already-encrypted `"dpapi:..."` string); token remains session-only in memory.
  - `custom_offline_plugin.py` refuses to send any token starting with `"dpapi:"`.

### 4.3 Transactional Save & Provider Revision
- `MTLSettingsDialog._get_draft_config()` clones from `self.app.mtl_config` (preserving all unrelated fields and untouched secrets).
- `MTLSettingsDialog._on_save()`:
  1. Stage `draft` on `self.app.mtl_config`, call `ok = self.app._save_user_prefs()`.
  2. If `not ok`: **rollback** `self.app.mtl_config = prev_cfg`, report failure, and keep dialog open.
  3. If `ok`: bump `self.app._mtl_provider_rev += 1`, bump `_mtl_request_seq` / `_mtl_min_request_seq`, call `xuat_cache.invalidate_external(self.app)`, cancel active All Script batch if engine/config changed, shut down ATLAS worker if ATLAS identity or trust changed, then close dialog.
- **`[ Test Connection ]`:** Disabled/blocked when dialog has unsaved edits or when selected offline provider lacks active saved S1 consent; sends only the fixed public probe sample (`"こんにちは、騎士君！"`).

---

## 5. 125% DPI-Safe UI Layout & Structural Gate Preservation

- **`OptionsSettingsModal` (`ui/dialogs/options_modal.py`):**
  - Keep all 5 canonical categories unchanged.
  - Wrap `category="mtl"` body in a vertical `Canvas` + `ttk.Scrollbar` scrollable frame so content never clips at `760x520` minsize under 125% DPI.
  - Clarify `ENABLED MTL ENGINES` heading as drawer card visibility (distinct from S1 offline trust).
  - Preserve `_track_trace` / `_track_tooltip` cleanup and theme role registration.
- **`MTLSettingsDialog` (`ui/dialogs/mtl.py`):**
  - Convert middle provider form into a vertically scrollable `Canvas` + `ttk.Scrollbar` container with a **pinned bottom footer** (`Test Connection` row + `AI Prompt Settings...` / `Save & Apply` / `Cancel`) so nothing clips at `580x520` under 125% DPI.
  - Add compact sections for **Local / Sugoi** (S1 consent checkbox + loopback IP hint), **Custom Offline HTTP** (loopback URL, Bearer token with Show toggle, non-Windows session-only note, S1 consent), and **ATLAS V14 (32-bit Bridge)** (32-bit `python.exe` picker, ATLAS DLL folder picker, S1 consent, and explicit **non-sandbox process lifecycle disclosure**: runs under current user account, stays warm 300s idle, shuts down on exit).
- **Structural gates preserved:**
  - `test_mod_04_ui_dialogs_mtl_extract.py`: keep all re-exports and `_resolve_translate_async` / `_resolve_mtl_engine` seams intact.
  - `test_mod_12_ui_mixins_mtl_drawer_extract.py`: keep `MtlDrawerMixin` at **exact 26 callables**, **1 `tk.StringVar(master=self)`**, and **no `destroy`/`after_idle`/`after_cancel`**. Update `_MTL_DRAWER_ENGINE_ORDER` to include the 2 new offline engines (default `False` in `_mtl_drawer_enabled_engines`).
  - `test_pa05a_headless_contract.py` & `test_bugfix_w3b_audit_hardening.py`: XUAT gating, F8 monotonic sequence, and `AUDIT-002` LLM validation remain untouched.

---

## 6. Impacted Files

### New Files (Core)
- `core/mtl_plugins/__init__.py`
- `core/mtl_plugins/http_transport.py`
- `core/mtl_plugins/sugoi_plugin.py`
- `core/mtl_plugins/custom_http_plugin.py`
- `core/mtl_plugins/atlas_supervisor.py`
- `core/mtl_plugins/atlas_worker.py`
- `core/mtl_plugins/atlas_plugin.py`

### Modified Files (Core + GUI)
- `core/mtl_engine.py` — `MTL_ENGINES`, `MTLConfig` fields + DPAPI/session-only serialization, fail-closed routing, `cancel_event`/`plugin_runtime` propagation.
- `misora.py` — `self._mtl_plugin_runtime` ownership, `_teardown_app_resources()` shutdown, `_load_user_prefs()` one-time `localhost` -> `127.0.0.1` migration + `_mtl_drawer_enabled_engines` defaults, `_mtl_provider_rev`, dispatch propagation in `on_translate_current_box` / `_on_mtl_all_script_translate_all` / `_cancel_mtl_all_batch`.
- `ui/mixins/mtl_drawer.py` — `_MTL_DRAWER_ENGINE_ORDER`, `plugin_runtime`/`cancel_event` propagation in `_dispatch_mtl_drawer_engine` and `_dispatch_mtl_all_box` (preserving 26 callables).
- `ui/dialogs/mtl.py` — scrollable `MTLSettingsDialog` + pinned footer, offline sections + S1 consent + non-sandbox disclosure, transactional `_on_save()`, Save-gated `[ Test Connection ]`, `cancel_event`/`plugin_runtime` in `TranslatorAssistantDialog` and `BatchTranslateDialog`.
- `ui/dialogs/options_modal.py` — scrollable `category="mtl"` body, drawer-visibility label clarity, `_track_trace`/`_track_tooltip` hygiene.

---

## 7. Failure Paths & Trade-offs
- **Non-Windows ATLAS requests:** Fail closed cleanly with a platform-unsupported message (Win32 ctypes/PE32 x86 required); headless tests mock the supervisor/process layer.
- **Unmappable Unicode in ATLAS (`cp932`):** Pre-encode check rejects unmappable characters cleanly before `ctypes` with a clear error rather than silently corrupting bytes.
- **Worker hang / DLL crash / unexpected EOF:** Tier-2 timeout/cancel kills the entire Job Object (`KILL_ON_JOB_CLOSE`), preventing orphaned 32-bit Python processes; stderr ring buffer surfaces redacted diagnostics.
- **Trade-off (single-flight ATLAS worker):** Serializing ATLAS requests through one warm 32-bit worker avoids concurrent DLL state corruption and `213 ms` cold-init overhead (`~30 ms` warm), while Tier-1 queued cancellation keeps UI/batch cancellation instant.

---

## 8. Handoff Boundary: Smart Agent vs. Chores Agent

- **Smart Agent (Core + GUI Coding — STOP immediately after core+GUI implementation):**
  - Implement `core/mtl_plugins/*`, `core/mtl_engine.py`, `misora.py`, `ui/mixins/mtl_drawer.py`, `ui/dialogs/mtl.py`, `ui/dialogs/options_modal.py`.
  - Max 1 quick syntax/compile check (`python -B -W error::SyntaxWarning -m py_compile ...`), then stop and emit `[HANDOFF: READY FOR TESTING & CHORES]`.
  - Do **not** write unit tests, run full test suites, edit docs, or touch CI workflows.
- **Chores Agent (Tests, Docs, CI & QA Sweeps):**
  - Author and run `tests/test_pa05b_headless_contract.py` and register it as the 35th suite in `.github/workflows/ci-headless.yml`.
  - Run full headless test suite (including `test_mod_04`, `test_mod_12`, `test_pa05a_headless_contract`, `test_bugfix_w3b_audit_hardening`), Windows 11 live-Tk/125% DPI QA, and real `ATLAS V14.0L10` integration verification.
  - Regenerate `docs/architecture/MISORA_SYMBOL_INDEX.md` (with `--check`) and update `docs/project/DECISIONS.md`, `docs/specs/TECHNICAL_SPEC.md`, `docs/project/FEATURES.md`.
