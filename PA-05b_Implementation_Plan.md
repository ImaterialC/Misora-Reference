# PA-05b Implementation Plan — Offline Translator Plugins & DEC-25 Supervised Subprocess Amendment (Tempered Rev 2)

**Target Baseline:** `ImaterialC/Misora-Editor` · branch `feat/pa-05b-offline-mtl-plugins` (from `main@7572f21a7c2e6e1e599c4758aa8d975ca673b574`) · Issue #40 (`#7710610334`, `#7712053472`, `#7718916477`, `#7725923694`)  
**Frozen / Out of Scope:** Custom Offline CLI (`PA-05b2`), `PA-05c` (Tier-2 writes/Restore), `PA-06`, MeCab, proprietary DLLs/binaries, `__version__ = "1.4.15.38"`, legacy PNGs (`DEC-04`), `resolve_xuat_text_roots()`, `_clearable_xuat_sets()`.

---

## 1. Environment Check Result (Windows 11)
- Verified `py -V:3.12-32` resolves to `C:\Users\Cornelia\AppData\Local\Python\pythoncore-3.12-32\python.exe` with `FILE_ATTRIBUTE_REPARSE_POINT = False` (`is_symlink=False`, `is_junction=False`) across every path component.
- **Implication:** `DEC-25` S2 strict reparse-point / symlink rejection works on standard `pymanager` 32-bit Python installs without weakening symlink checks. If a user points at a shim/junction, fail closed with an actionable diagnostic pointing to the real 32-bit `python.exe`.

---

## 2. Plugin & Supervisor Architecture

### 2.1 Static Built-in Registry (`core/mtl_plugins/`)
No dynamic third-party discovery or `importlib` scanning. Static registry behind `core/mtl_engine.py`:
- `core/mtl_plugins/__init__.py`:
  - `OFFLINE_ENGINES = ("Local / Sugoi", "Custom Offline HTTP", "ATLAS V14 (32-bit Bridge)")`.
  - `OfflinePluginRuntime`: app-owned runtime holding **authoritative live S1 consent & bound identity state** plus the persistent `AtlasSupervisor`.
  - `get_offline_plugin(engine_id)` fail-closed lookup.
  - `scrub_secrets(text, known_secrets=())`: targeted secret scrubber replacing only matched token patterns (`Bearer <tok>`, `DeepL-Auth-Key <tok>`, `dpapi:[A-Za-z0-9+/=]+`, query key params, and configured secret literals) with `[REDACTED]` — **never** passes raw stderr/error lines to `core/security.py:redact_secret()`.
- `core/mtl_plugins/http_transport.py`: Dedicated `DEC-25` S8 loopback-only HTTP transport (strictly separate from `AUDIT-002` `_validate_llm_endpoint_url()`):
  - **Pre-`urlsplit` raw validation:** reject control chars (`\x00-\x1f`, `\x7f`), whitespace, backslashes (`\`), fragments (`#`), `"@" in netloc` (userinfo), IPv6 `%` zone IDs, and port `0` / out-of-range ports.
  - **Loopback IP literals only:** accept `http://` or `https://` strictly on `127.0.0.0/8` or `[::1]` via `ipaddress.ip_address`; reject all DNS hostnames including `localhost` and `*.localhost`.
  - **Transport hardening:** `build_opener(ProxyHandler({}), _NoRedirectHandler(), HTTPSHandler(context=_get_shared_ssl_context()))`; reject all 3xx redirects; enforce overall request deadline (`time.monotonic() + timeout_sec`) across connect + chunked body reads with strict 1 MiB response byte cap before UTF-8/JSON decoding.
- `core/mtl_plugins/sugoi_plugin.py`: Preserves `"Local / Sugoi"` ID and Sugoi (`{"message": "translate", "content": text}`) + LibreTranslate (`:5000`/`translate` -> `{"q", "source", "target", "format": "text"}`) wire shapes over S8 transport, gated by live `OfflinePluginRuntime` S1 consent bound to `local_mtl_url`.
- `core/mtl_plugins/custom_http_plugin.py`: `"Custom Offline HTTP"` frozen to `POST` UTF-8 JSON `{"text", "source", "target"}` -> `{"translation": "..."}` over S8 transport, optional `Authorization: Bearer <token>`, gated by live `OfflinePluginRuntime` S1 consent bound to `custom_offline_http_url`. Explicitly fails closed before I/O if token starts with `"dpapi:"`.
- `core/mtl_plugins/atlas_supervisor.py`: App-owned persistent Win32 supervisor for `"ATLAS V14 (32-bit Bridge)"`.
- `core/mtl_plugins/atlas_worker.py`: MIT stdlib-only 32-bit Python worker (`-I -B -u`).
- `core/mtl_plugins/atlas_plugin.py`: Adapter enforcing `ja -> en`, placeholder/newline/CP932 integrity, live S1 consent, and delegating to `OfflinePluginRuntime.atlas_supervisor`.

### 2.2 `core/mtl_engine.py` Fail-Closed Dispatch & Monkeypatch-Safe Seams
- Extend `MTL_ENGINES` with `"Custom Offline HTTP"` and `"ATLAS V14 (32-bit Bridge)"`.
- **Fail-closed config ingress:** in `MTLConfig.from_dict(data)`, if `"active_engine"` is **omitted**, default to `"Google"`; if `"active_engine"` is **present** and is malformed/non-string, empty, or unknown, do **not** coerce to `"Google"` (store `""` for malformed/non-str or keep the unknown string verbatim) so `MTLEngine.translate()` and `test_connection()` fail closed with `ValueError` (zero implicit Google fallback).
- `MTLEngine(config, *, plugin_runtime=None)` and `translate(text, config=None, xuat_cache=None, *, cancel_event=None, plugin_runtime=None)`:
  1. Empty-check eligibility uses `text.strip()` only; preserve exact original leading/trailing whitespace and newlines for translation input.
  2. `PA-05a` XUAT cache gating (unchanged).
  3. Single `TagMasker.mask(text)` pass when `cfg.protect_tags` is True (with collision guard for pre-existing literal `__M_\d+__` tokens when using ATLAS).
  4. Exact engine dispatch (`"Google"`, `"DeepL"`, `"LLM / OpenAI"`, `"XUAT Cache"`, or static offline plugin registry). Unknown/malformed/unsupported `active_engine` raises `ValueError`.
  5. Offline plugins require a non-`None` `plugin_runtime` with active S1 consent matching the configured identity; **runtime-less offline calls fail closed**.
  6. Single `TagMasker.unmask(translated, tag_map)` pass.
- **Guarded kwarg forwarding (never catch-and-retry `TypeError`):** use an `inspect.signature` parameter check helper (`_call_with_supported_kwargs`) before forwarding `cancel_event` / `plugin_runtime` to `MTLEngine.__init__`, `MTLEngine.translate`, `MTLEngine.test_connection`, or `translate_async`, keeping monkeypatched test doubles without `**kwargs` (e.g., `test_v15_s01_stability_remediation.py:slow_translate`) green.

### 2.3 Supervisor Ownership, Cancellation & `req_meta` Arity Preservation
- `MisoraApp` owns one `self._mtl_plugin_runtime = OfflinePluginRuntime()` (never owned by per-request `MTLEngine` or `MtlDrawerMixin`).
- **Preserve exact `req_meta` tuple arities everywhere** (no new trailing slots that break unpackers or legacy tests):
  - F8 (`misora.py:_poll_mtl_queue`): 5-slot (or 7-slot with XUAT provenance).
  - MTL Drawer (`ui/mixins/mtl_drawer.py:_poll_mtl_drawer_queue`): 6/10-slot (`dialogue`) and 8/10-slot (`all_script`).
  - `TranslatorAssistantDialog._request_current`: exact 7-slot unpack (`path, doc_id, uid, src_hash, seq, _, source = meta`).
- **Epoch & sequence-floor invalidation:** track `self._mtl_provider_rev: int` on `MisoraApp` plus monotonic sequence floors (`_mtl_min_request_seq`, per-engine `_mtl_drawer_min_seq[eng]`, and `TranslatorAssistantDialog._req_seq` + `_preview_provider_rev`). Reject stale completions/previews whose `req_seq < floor` or whose captured provider rev != current `_mtl_provider_rev`.
- **Live `cancel_event` tracking across all dispatch sites** (guaranteeing exactly one terminal accounting event per request; cancelling on supersede, box/doc navigation, consent revocation, dialog close, or teardown):
  1. `core/mtl_engine.py: translate_async` & `MTLEngine.test_connection`
  2. `misora.py: on_translate_current_box` (`self._mtl_box_cancel_event`)
  3. `misora.py: _on_mtl_all_script_translate_all` (`self._batch_cancel`, triggered by `_cancel_mtl_all_batch()`)
  4. `ui/mixins/mtl_drawer.py: _dispatch_mtl_drawer_engine` (per-engine `self._mtl_drawer_cancel_events[eng]` stored on `app`, no new `MtlDrawerMixin` methods)
  5. `ui/mixins/mtl_drawer.py: _dispatch_mtl_all_box` (`self._mtl_all_box_cancel_events`)
  6. `ui/dialogs/mtl.py: MTLSettingsDialog._on_test_connection` (`self._test_cancel_event`)
  7. `ui/dialogs/mtl.py: TranslatorAssistantDialog` (`self._req_cancel_event` for single + Fetch All)
  8. `ui/dialogs/mtl.py: BatchTranslateDialog` (`self._cancel_event`)
- **Deterministic teardown:** `MisoraApp._teardown_app_resources()` sets all active cancel events, cancels idle timer, and calls `self._mtl_plugin_runtime.shutdown()`.

---

## 3. Win32 Launch, Job Object, NDJSON & ATLAS Integrity (`DEC-25` S1–S7, S9)

### 3.1 S1 & S2 Validation
- **S1 Live Consent:** Checked immediately before every I/O (including warm workers and `[ Test Connection ]`) against `OfflinePluginRuntime`'s committed consent/identity state.
- **S2 Binary & Path Validation:** Reject relative paths, missing/non-regular files, and any path component with `FILE_ATTRIBUTE_REPARSE_POINT`. Validate PE32 x86 header (`MZ` -> `e_lfanew` -> `PE\0\0` -> `Machine == 0x014C`, OptionalHeader Magic `0x010B`) on both `python32_exe` and `AtleCont.dll`, AND require `OptionalHeader.Subsystem == IMAGE_SUBSYSTEM_WINDOWS_CUI (3)` on `python32_exe` (rejecting GUI-subsystem `pythonw.exe`, `Subsystem == 2`).

### 3.2 S3 Native Win32 Suspended Launch + Atomic Job Object (`atlas_supervisor.py`)
- Load `kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)` with **explicit 64-bit-safe `argtypes`/`restype`** (`HANDLE`, `SIZE_T`, `LPVOID`, `DWORD`, `BOOL`, etc.) for every Win32 call.
- Create anonymous pipes for `stdin`/`stdout`/`stderr`; set `HANDLE_FLAG_INHERIT` **only** on the 3 child handles.
- Create Job Object (`CreateJobObjectW`) with `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` and no breakaway flags.
- Initialize `STARTUPINFOEXW`:
  - `StartupInfo.cb = ctypes.sizeof(STARTUPINFOEXW)`
  - `StartupInfo.dwFlags = STARTF_USESTDHANDLES` with `hStdInput`/`hStdOutput`/`hStdError` set to the 3 child pipe handles.
  - `PROC_THREAD_ATTRIBUTE_LIST` (count = 2): `PROC_THREAD_ATTRIBUTE_HANDLE_LIST` (`[child_in, child_out, child_err]`) and `PROC_THREAD_ATTRIBUTE_JOB_LIST` (`[hJob]`).
  - Keep all attribute backing buffers (`attr_buf`, handle arrays) alive in local variables until `DeleteProcThreadAttributeList` completes in `finally:`.
- Call `CreateProcessW`:
  - `dwCreationFlags = EXTENDED_STARTUPINFO_PRESENT | CREATE_SUSPENDED | CREATE_NO_WINDOW | CREATE_UNICODE_ENVIRONMENT`.
  - `bInheritHandles = True`.
  - `lpApplicationName = python32_exe`.
  - `lpCommandLine = ctypes.create_unicode_buffer(subprocess.list2cmdline([python32_exe, "-I", "-B", "-u", worker_py]))` (mutable buffer including `argv[0]` so `-I` is never consumed as `argv[0]`).
  - `lpEnvironment`: double-NUL-terminated Unicode buffer `f"SystemRoot={sys_root}\0\0"`.
  - `lpCurrentDirectory = atlas_dll_dir`.
- Post-create verification before resume: assert `IsProcessInJob(hProcess, hJob, byref(in_job))` succeeds with `in_job.value == 1`, then call `ResumeThread(hThread)` and assert return value `!= 0xFFFFFFFF`. On any error, `TerminateProcess(hProcess, 1)` and close all handles + Job Object (fail-closed). Close child pipe ends in parent immediately.

### 3.3 S4/S5/S6 Native Stdout Isolation, Deadlock-Free Reader & Scrubbed Stderr
- **Worker startup (`atlas_worker.py`, before loading `AtleCont.dll`, per Addendum #2 `#7718916477`):**
  1. `SetErrorMode(0x0001 | 0x0002)`.
  2. `proto_fd = os.dup(1)` and enforce `os.set_inheritable(proto_fd, False)`.
  3. Redirect CRT FD 1 -> FD 2 (`os.dup2(2, 1)`) **AND** redirect Win32 `STD_OUTPUT_HANDLE` (`-11`) -> `STD_ERROR_HANDLE` (`-12`) via `SetStdHandle` (isolating `MSVCR80.dll`'s separate CRT into stderr so DLL noise is captured, never corrupting `proto_fd`).
  4. Point `sys.stdout = sys.stderr` and bind NDJSON protocol writer exclusively to `os.fdopen(proto_fd, "wb", buffering=0)`.
- **DLL lifecycle (`cdecl`):** `ctypes.CDLL(dll_path, winmode=0x00000008)` -> `AtlInitEngineData(0, 2, buf1, 0, buf2) == 0` (two 30,000-byte buffers kept alive until after teardown) -> `CreateEngine(1, 1, 0, b"General") == 1` -> `TranslatePair(cp932_bytes, byref(outp), byref(tmp), byref(size)) == 0` -> decode `cp932` -> `FreeAtlasData(ptr, None, None, None)` on non-null `outp`/`tmp` -> `DestroyEngine() == 1` + `FreeLibrary`.
- **Single handle ownership & deadlock-free stdout reader (`atlas_supervisor.py`):**
  - Transfer parent pipe handles once via `msvcrt.open_osfhandle(...)` -> Python file objects (single owner; never double-close raw Win32 handles).
  - Run a **dedicated per-generation stdout reader thread** outside the supervisor state lock that enforces the **128 KiB byte cap before UTF-8/JSON decoding** and posts `(gen, frame | EOF | oversize)` to a per-generation `queue.Queue`. Request waiters poll `queue.get(timeout=0.05)` against overall deadline and `cancel_event` (zero synchronous `ReadFile` deadlock on Windows anonymous pipes; closing the Job Object unblocks the reader with EOF).
  - Run a continuous stderr drain thread storing the last 16 KiB in a ring buffer; scrub any matched secrets via `scrub_secrets()` before surfacing diagnostics.

### 3.4 S7 Two-Tier Cancellation & Idle Timer Race Guard
- Serialize ATLAS requests using a `threading.Condition` + FIFO waiter list (not a bare blocking lock):
  - **Tier-1 (Queued cancel):** Waiting callers check `cancel_event.is_set()` / deadline on `cond.wait(0.05)`, unlink themselves from the queue, and raise `CancelledError`/`TimeoutError` **without touching the active request or worker**.
  - **Tier-2 (Active cancel / timeout / protocol error):** Terminate the active worker generation (close Job Object, bump `generation`), wake reader with EOF, and fail the active request cleanly.
- **300s idle timer guard:** Cancel pending idle timer when entering `_in_flight = True`; arm a new 300s timer tagged with `(generation, idle_seq)` only when returning to `_in_flight = False`; inside the timer callback, re-verify under the supervisor lock that `not self._in_flight` and `(generation, idle_seq)` still match before shutting down.

### 3.5 S9 Text, Placeholder & CP932 Integrity (`atlas_plugin.py`)
- Reject any language pair other than `ja -> en` fail-closed.
- Preserve exact leading/trailing whitespace and `\n` line breaks (both in input and cache identity).
- **Single `TagMasker` pass & collision/marker verification:** reject literal/generated `__M_\d+__` token collisions before masking/dispatch; after span translation, verify every expected `__M_<n>__` token is present verbatim with zero missing/corrupted markers.
- **Span segmentation:** split masked text on `\n` (preserving empty lines), then split each line on `r"(__M_\d+__)"`. For each non-token span, preserve its leading/trailing whitespace and **skip non-translatable spans** (whitespace/ASCII punctuation/digits without Japanese or alphabetic text) verbatim without calling `TranslatePair`.
- **CP932 pre-encode:** normalize CP932 compatibility punctuation (`\u301c` -> `\uff5e`, `\u2014` -> `\u2015`, `\u2212` -> `\uff0d`), reject NUL (`\x00`), and run strict `.encode("cp932", errors="strict")` before `ctypes` (fail closed on unmappable characters).

---

## 4. `MTLConfig`, Migration, DPAPI & Candidate-Aware Transactional Save

### 4.1 New `MTLConfig` Fields (all safe defaults)
- `local_mtl_trusted: bool = False`, `local_mtl_trusted_url: str = ""`
- `custom_offline_http_url: str = "http://127.0.0.1:8080/translate"`, `custom_offline_http_token: str = ""`
- `custom_offline_http_trusted: bool = False`, `custom_offline_http_trusted_url: str = ""`
- `atlas_python32_path: str = ""`, `atlas_dll_dir: str = ""`
- `atlas_trusted: bool = False`, `atlas_trusted_identity: str = ""`

### 4.2 Migration & DPAPI / Session-Only Token Boundaries
- **One-time `localhost` -> `127.0.0.1` migration:** Strictly inside `MisoraApp._load_user_prefs()` on persisted `raw["mtl"]["local_mtl_url"]` (never in `MTLConfig.from_dict()`). Leaves `local_mtl_trusted = False`.
- **DPAPI & non-Windows token handling:**
  - Windows (`to_dict(secure=True)`): encrypt `custom_offline_http_token` via `protect_secret()` (fail-closed `DPAPISecurityError`), preserving untouched unreadable `"dpapi:"` blobs as-is.
  - Non-Windows: tokens entered in-session stay in memory only (`to_dict(secure=True)` writes `""` unless preserving an untouched `"dpapi:"` blob loaded from a Windows config); UI clearly shows session-only / unresolved-DPAPI status and never exposes raw `dpapi:` ciphertext as an editable token.
  - `custom_http_plugin.py` refuses to send any token starting with `"dpapi:"`.

### 4.3 Candidate-Aware Transactional Save, Selective Invalidation & Apply
- `MTLSettingsDialog._get_draft_config()` clones from `self.app.mtl_config`, preserving all unrelated fields and untouched secrets (including unreadable `dpapi:` blobs).
- Editing any provider URL/path in `MTLSettingsDialog` automatically clears that provider's S1 consent checkbox (`False`) until the user explicitly re-consents.
- **Transactional staging (`MisoraApp._save_user_prefs(..., mtl_config_override=None)`):**
  - `MTLSettingsDialog._commit_save(close_after: bool)` passes `draft` as `mtl_config_override` (falling back cleanly to stage/restore only for partial `Mock` test doubles whose `_save_user_prefs` lacks the kwarg) and checks `if ok is False:` to abort without mutating live `self.app.mtl_config` or `self.app._mtl_plugin_runtime`.
  - On commit (`ok is not False`):
    1. Publish `self.app.mtl_config = draft` and sync `self.app._mtl_plugin_runtime.sync_from_config(draft)` (stopping any warm ATLAS worker if ATLAS identity or trust changed/revoked).
    2. Bump `self.app._mtl_provider_rev += 1` and advance sequence floors (`_mtl_min_request_seq`, per-engine `_mtl_drawer_min_seq`).
    3. **Selective per-engine invalidation (`xuat_cache.invalidate_engines(self.app, changed_engines)`):** purge only drawer cache & All Script result/status/error entries for affected engines while **preserving manual user-edited scratchpads on untouched engines and valid XUAT cache choices**. (Keep existing `not prev_use_xuat and draft.use_xuat_cache` -> `xuat_cache.invalidate_external(self.app)` behavior.)
    4. Cancel active requests for affected/revoked engines and refresh dialog saved-baseline state.
- **Buttons:** Provide both **`Apply`** (saves in-place without closing, immediately unlocking `[ Test Connection ]`) and **`Save & Close`**.
- **`[ Test Connection ]`:** Requires saved/clean state (no unsaved edits) + active S1 consent in `OfflinePluginRuntime`; uses only the fixed public probe sample (`"こんにちは、騎士君！"`).

---

## 5. 125% DPI-Safe UI Layout, Grab Hygiene & Structural Gates

- **`OptionsSettingsModal` (`ui/dialogs/options_modal.py`):**
  - Keep all 5 canonical categories unchanged.
  - Wrap `category="mtl"` body in a vertical `Canvas` + `ttk.Scrollbar` scrollable container (`760x520` minsize, 125% DPI safe).
  - Label `ENABLED MTL ENGINES` clearly as **Drawer Card Visibility** (separate from S1 offline trust).
  - Preserve `_track_trace` / `_track_tooltip` cleanup.
- **`MTLSettingsDialog` (`ui/dialogs/mtl.py`):**
  - Convert middle provider form into a vertically scrollable `Canvas` + `ttk.Scrollbar` container with a **pinned bottom footer** (`Test Connection` row + `AI Prompt Settings...` / `Apply` / `Save & Close` / `Cancel`) so nothing clips at `580x520` under 125% DPI.
  - Add compact sections for **Local / Sugoi**, **Custom Offline HTTP**, and **ATLAS V14 (32-bit Bridge)** with explicit **non-sandbox process lifecycle disclosure** (runs under current user account, warm up to 300s idle, shuts down on exit).
  - Capture `self._prev_grab = parent.grab_current()` on open and restore it in `_cleanup_and_close()` after `safe_grab_release(self)`.
- **Scoped `<MouseWheel>` & `weakref` hygiene (both dialogs):**
  - Bind `<MouseWheel>` locally on the canvas/scrollable subtree (never global `bind_all`), and suppress wheel mutation on `ttk.Combobox` and `ttk.Spinbox`/`tk.Spinbox` widgets inside the scrollable body.
  - Unbind/clear widget, trace, tooltip, and callback references on close so `weakref.ref(app)() is None` holds cleanly.
- **Combobox width & Fetch All:**
  - Widen engine comboboxes (~24–26 chars) in `MTLSettingsDialog`, `TranslatorAssistantDialog`, and MTL Drawer All Script header so `"ATLAS V14 (32-bit Bridge)"` does not truncate.
  - Keep `TranslatorAssistantDialog._on_fetch_all()` at its 5 default rows: untrusted `"Local / Sugoi"` displays as disabled with zero I/O; add `"Custom Offline HTTP"` / `"ATLAS V14 (32-bit Bridge)"` rows only when actively trusted (and supported on OS).
- **Structural test gates preserved:**
  - `test_mod_04_ui_dialogs_mtl_extract.py`: all re-exports and `_resolve_translate_async` / `_resolve_mtl_engine` seams intact.
  - `test_mod_12_ui_mixins_mtl_drawer_extract.py`: `MtlDrawerMixin` stays at **exact 26 callables**, **1 `tk.StringVar(master=self)`**, **no `destroy`/`after_idle`/`after_cancel`**, and `_MTL_GLOBE_URLS == {"Google", "DeepL"}`. Derive `_mtl_drawer_enabled_engines` defaults in `misora.py:_load_user_prefs()` from `_MTL_DRAWER_ENGINE_ORDER`.
  - `test_pa05a_headless_contract.py` & `test_bugfix_w3b_audit_hardening.py`: XUAT provenance/conflict/completeness/generation gating, F8 monotonic sequence, and `AUDIT-002` LLM validation preserved untouched.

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
- `core/mtl_engine.py` — `MTL_ENGINES`, `MTLConfig` fields + fail-closed `active_engine` + DPAPI/session-only serialization, guarded kwarg forwarding, fail-closed routing, `cancel_event`/`plugin_runtime` propagation.
- `misora.py` — `self._mtl_plugin_runtime` ownership, `_teardown_app_resources()` shutdown, `_load_user_prefs()` one-time `localhost` -> `127.0.0.1` migration + `_MTL_DRAWER_ENGINE_ORDER`-derived `_mtl_drawer_enabled_engines` defaults, `_save_user_prefs(..., mtl_config_override=None)`, `_mtl_provider_rev` / `_mtl_min_request_seq`, live `cancel_event`s and dispatch propagation in `on_translate_current_box` / `_on_mtl_all_script_translate_all` / `_cancel_mtl_all_batch`.
- `ui/xuat_cache.py` — selective `invalidate_engines(app, engines)` helper preserving manual scratchpads on untouched engines and valid XUAT choices.
- `ui/mixins/mtl_drawer.py` — `_MTL_DRAWER_ENGINE_ORDER`, widened All Script engine combobox, `plugin_runtime`/`cancel_event`/sequence-floor wiring in `_dispatch_mtl_drawer_engine` and `_dispatch_mtl_all_box` (preserving exact 26 callables, 1 `tk.StringVar`, and `_MTL_GLOBE_URLS`).
- `ui/dialogs/mtl.py` — scrollable `MTLSettingsDialog` + pinned footer (`Apply` + `Save & Close` + Save-gated `Test Connection`), offline sections + auto-clearing S1 consent + non-sandbox disclosure, `previous_grab` restore, scoped wheel hygiene, widened comboboxes, live `cancel_event`s & 5-row default Fetch All in `TranslatorAssistantDialog`, `cancel_event`/`plugin_runtime` in `BatchTranslateDialog`.
- `ui/dialogs/options_modal.py` — scrollable `category="mtl"` body with scoped wheel hygiene, drawer-visibility label clarity, `_track_trace`/`_track_tooltip` & `weakref` cleanup.

---

## 7. Failure Paths & Trade-offs
- **Non-Windows ATLAS requests:** Fail closed cleanly with a platform-unsupported message; headless tests exercise the supervisor/protocol state machine via mocked process transport.
- **Unmappable Unicode / NUL in ATLAS (`cp932`):** Rejected cleanly before `ctypes` after Wave Dash/dash compatibility mapping (`U+301C`, `U+2014`, `U+2212`).
- **Worker hang / DLL crash / oversize NDJSON / unexpected EOF:** Dedicated reader thread prevents Windows anonymous-pipe `ReadFile` deadlocks; Tier-2 cancel/timeout closes the Job Object (`KILL_ON_JOB_CLOSE`), eliminating orphaned 32-bit processes while surfacing scrubbed stderr ring-buffer diagnostics.
- **Single-flight ATLAS worker trade-off:** Serializing ATLAS through one warm worker avoids concurrent DLL corruption and `213 ms` cold-init cost (`~30 ms` warm), while Condition-backed Tier-1 queued cancellation keeps UI/batch cancellation instant without disrupting active work.

---

## 8. Handoff Boundary: Smart Agent vs. Chores Agent

- **Smart Agent (Core + GUI Coding — STOP immediately after core+GUI implementation):**
  - Implement `core/mtl_plugins/*`, `core/mtl_engine.py`, `misora.py`, `ui/xuat_cache.py`, `ui/mixins/mtl_drawer.py`, `ui/dialogs/mtl.py`, `ui/dialogs/options_modal.py`.
  - Max 1 quick syntax/compile check (`python -B -W error::SyntaxWarning -m py_compile ...`), then stop and emit `[HANDOFF: READY FOR TESTING & CHORES]`.
  - Do **not** write unit tests, run full test suites, edit docs, or touch CI workflows.
- **Chores Agent (Tests, Docs, CI & QA Sweeps):**
  - Author and run `tests/test_pa05b_headless_contract.py`, register it as the 35th suite in `.github/workflows/ci-headless.yml`, and update the suite-count assertion (`34 -> 35`) in `tests/test_pa04_headless_contract.py`.
  - Run full headless test suite (including `test_mod_04`, `test_mod_12`, `test_pa04_headless_contract`, `test_pa05a_headless_contract`, `test_bugfix_w3b_audit_hardening`, `test_v15_s01_stability_remediation`), Windows 11 live-Tk/125% DPI QA, and real `ATLAS V14.0L10` integration verification.
  - Regenerate `docs/architecture/MISORA_SYMBOL_INDEX.md` (with `--check`) and update `docs/project/DECISIONS.md`, `docs/specs/TECHNICAL_SPEC.md`, `docs/project/FEATURES.md`.
