# Issue #46 Implementation Plan — MeCab Render-Only Furigana (True Above-Kanji Ruby), Dual-Backend Tokenizer & DEC-26

**Target Baseline:** `ImaterialC/Misora-Editor` · branch `feat/mecab-render-ruby-dec26` (from `main@6ec841c8f1d608d8714837f04f17455fa95794d1`)  
**Authoritative Governance:** Issue #46 Stage 1 Synthesis (`#issuecomment-7761850776`) and Stage 1.5 Spike + `DEC-26` Contract Lock (`#issuecomment-7762801798`, `PROJECT-LEAD-GO`)  
**Internal Version Pin:** `__version__ = "1.4.15.38"` (**unchanged**)  
**Frozen / Out of Scope:** `PA-05b2` (Custom Offline CLI), `PA-05c` (Tier-2 backup writes/Restore), `PA-06` (4-scope Find & Replace), `Q-18` (Game-style Dialogue Preview Ruby), `core/mtl_plugins/atlas_supervisor.py` (untouched), `AllScriptViewMixin` (`55`-callable lock), `MtlDrawerMixin` (`26`-callable lock), legacy PNGs (`DEC-04`), third-party binaries/dictionaries (`mecab.exe`, `libmecab.dll`, `dic/ipadic`), and `requirements.txt` additions.

---

## Goal Description

Upgrade Misora's existing `PA-02a` / `PA-02b` render-only `MeCab` display hook (`core/raw_text_snapshot.py:_mecab_transform`, `ui/mixins/bottom_dock.py:btn_raw_text_mecab`, `ui/dual_view.py`) from a synchronous per-call `-Owakati` stub into a modular, 100% clean-room MIT, **render-only** Japanese furigana & tokenization subsystem governed by **`DEC-26`**:

1. **Dual-Backend Tokenizer (`core/mecab/`):**
   - **Primary:** Supervised persistent `mecab.exe` worker on Windows (native/WoW64, no 32-bit Python needed) enforcing `DEC-26` S1/S2/S3 (explicit opt-in consent bound to canonical non-reparse `exe_path|dic_dir`, native Win32 suspended `CreateProcessW` + `STARTUPINFOEXW` `HANDLE_LIST`/`JOB_LIST` + `IsProcessInJob`, `120 s` guarded idle timer, deterministic teardown).
   - **Secondary Optional Fallback:** Cached in-process 64-bit Python (`fugashi` / `MeCab`) when already installed in the user's Python 3.12 environment, routed off the UI thread via `MecabRuntime`.
   - **Formatting & Integrity:** Single-pass tag/newline splitting reusing `core/ngui_tags.py:TagMasker.TOKEN_REGEX` (never feeding `__M_<n>__` into MeCab), strict surface-text concatenation parity, non-CP932 passthrough in CP932 mode, conservative okurigana stem stripping (`新しい` -> `新[あたら]しい`), Kanji-only ruby suppression, and all 4 reading targets (`Hiragana`, `Katakana`, `Romaji`, `Wakati`).
2. **True Above-Kanji Ruby (`ui/ruby_layout.py`, `ui/ruby_view.py`) & UI Integration:**
   - Single lightweight `tk.Canvas` renderer (`RubyCanvasView`) backed by pure, zero-Tk layout/hit-test math (`ui/ruby_layout.py`) using `tkfont.Font.measure()` / `Font.metrics()` (no `window_create`, no DPI double-scaling, WCAG AA >= 4.5 contrast, scoped local `<MouseWheel>`, debounced resize, token-box range selection + clean JP `Ctrl+C` + right-click context menu).
   - Mounted as a sibling widget in `Dialogue + Dual` Source (`ui/dual_view.py`) and Bottom Dock `Raw Text` (`ui/mixins/bottom_dock.py`) via `pack()`/`pack_forget()` while keeping `source_text` and `txt_raw_text` permanently alive and populated.
   - `All Script + Dual` remains strictly **Inline Parentheses (`tk.Text`)** in v1 for `DEC-08` 60 FPS pool stability and zero `AllScriptViewMixin` edits.
   - Cohesive `MeCab Furigana (Render-Only)` section inside scrollable `Options -> MTL & XUAT Settings` (exact 5 `CATEGORIES` preserved; additive top-level `"mecab"` config block isolated from `"mtl"`).

---

## Verified Local Windows 11 Spike & Environment Findings

Verified read-only against `D:\Reference\Misora-Reference\T++\3rdParty\MeCab` (`#issuecomment-7762801798`) and local Python 3.12:

| Empirical Finding | Implementation Constraint Locked |
|---|---|
| `bin\mecab.exe` is PE32 x86 (`0x014C`) CUI; `bin\libmecab.dll` is PE32 x86 (`0x014C`) DLL with **GUI** subsystem header | PE validation allows `0x014C` (x86) and `0x8664` (x64); `mecab.exe` requires CUI (`3`) & non-DLL; adjacent `libmecab.dll` requires `IMAGE_FILE_DLL` + matching machine architecture, **not** CUI. |
| `mecab.exe -D` returned **exit code `1`** with valid metadata (`charset: UTF-8`, 9-col IPADic) and empty stderr | `-D` probe MUST accept exit code `0` or `1` whenever valid `charset:` metadata is parsed. |
| `dic\ipadic\dicrc` says `config-charset = SHIFT-JIS`, while `-D` and live stdio use **`UTF-8`** | Runtime codec detection MUST trust `mecab.exe -D` `charset:`, NEVER `dicrc` `config-charset`. |
| Persistent stdio framing: zero 4 KiB CRT buffering hangs; blank line -> `EOS\r\n`; literal `EOS` -> `EOS\t名詞,...` + `EOS\r\n`; 30 KB line with `-b 65536` -> exact round-trip | Frame terminator check requires bare `line.rstrip(b"\r\n") == b"EOS"` (no `\t`), preventing premature frame termination on literal `"EOS"` input. |
| Warm latency `p50 = 0.513 ms`, `p95 = 0.755 ms`; cold start `~33.19 ms` | Cache-first sync hit (`0 ms`) + non-blocking async miss (`MecabRuntime`) keeps Tk responsive on cold start and fast box navigation. |
| Local `fugashi` (`UnidicFeatures26`, 26 cols) exposes `kana` at `col[6]` (`アタラシイ`) vs `pron` at `col[9]` (`アタラシー`) | UniDic (`17`/`26`/`29` cols) extracts `kana` (`col[6]` / `.kana`), NOT `pron`, so furigana matches orthographic readings (`新しい` -> `あたらしい`, particle `は` -> `は`). IPADic (`9` cols) extracts `yomi` (`col[7]`). |

---

## User Review Required

> [!IMPORTANT]
> **Explicit Non-Sandbox Disclosure (`DEC-26`):** Windows Job Object supervision (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`) provides **process lifecycle containment only — it is not a security sandbox**. This disclosure will appear verbatim in the Options UI (`MeCab Furigana (Render-Only)`), `docs/project/DECISIONS.md` (`DEC-26`), and `docs/specs/TECHNICAL_SPEC.md`.

> [!NOTE]
> **Handoff Boundary & CI Suite-Count Locks:** Per the requested execution split, **Phase 1 (Smart Agent)** completes all core and GUI implementation files cleanly without touching tests, CI workflows, or docs; **Phase 2 (Testing & Chores Handoff)** owns `tests/test_mecab_ruby_headless_contract.py` (36th suite), updating the pinned `35 -> 36` suite-count assertions in `tests/test_pa04_headless_contract.py:491` and `tests/test_pa05b_headless_contract.py:770`, `.github/workflows/ci-headless.yml`, documentation (`DECISIONS.md`, `TECHNICAL_SPEC.md`, `FEATURES.md`, `ARCHITECTURE.md`), `tools/generate_symbol_index.py`, and the local Windows 11 live `MeCab` + `fugashi` + 125% DPI Light/Dark QA gate.

---

## Architecture & Dataflow

```mermaid
flowchart LR
    subgraph UI["UI Thread (Tk)"]
        BD["BottomDockMixin\n(Raw Text tab + MeCab toggle)"]
        DV["DualViewController\n(Dialogue Source + All Script cards)"]
        OPT["OptionsSettingsModal\n(MTL & XUAT -> MeCab Furigana)"]
        RC["ui/ruby_view.py\nRubyCanvasView (tk.Canvas)"]
        RL["ui/ruby_layout.py\nPure Layout & Hit-Test Math"]
        TX["tk.Text\n(txt_raw_text / source_text / pool cards)"]
    end

    subgraph RT["App-Owned core/mecab/runtime.py"]
        MR["MecabRuntime\n• Live S1 Consent\n• Bounded LRU Cache (512)\n• Latest-Box-Wins Async Dispatch"]
    end

    subgraph FMT["core/mecab/formatter.py"]
        SP["Tag & Newline Splitter\n(TagMasker.TOKEN_REGEX)"]
        PAR["Surface-Parity & Okurigana\n+ Hiragana / Katakana / Romaji / Wakati"]
    end

    subgraph BE["Backends (Off UI Thread)"]
        SUP["core/mecab/supervisor.py\nMecabSupervisor (Win32 Job Object)\nPersistent mecab.exe -b 65536 (120s idle)"]
        PYB["core/mecab/python_backend.py\nCached fugashi / MeCab\n(UniDic 17/26/29 & IPADic 9)"]
    end

    BD --> MR
    DV --> MR
    OPT --> MR
    MR -->|"Cache Hit (0 ms)"| RC
    MR -->|"Cache Hit (Inline/Wakati)"| TX
    MR -->|"Cache Miss (Async)"| SP
    SP --> SUP
    SP --> PYB
    SUP --> PAR
    PYB --> PAR
    PAR -->|"Queue + on-demand after()"| MR
    RC --- RL
```

---

## Execution & Handoff Split

| Phase | Owner | Exact Scope |
|---|---|---|
| **Phase 1 — Core & GUI Implementation** | **Smart Agent** | Create `core/mecab/{__init__,config,formatter,supervisor,python_backend,runtime}.py`, `ui/ruby_layout.py`, `ui/ruby_view.py`; integrate `core/raw_text_snapshot.py`, `ui/mixins/bottom_dock.py`, `ui/dual_view.py`, `ui/dialogs/options_modal.py`, `misora.py`. Run 1 quick BOM-safe syntax check (`py -3.12 -B -W error::SyntaxWarning`), then stop with `[HANDOFF: READY FOR TESTING & CHORES]`. |
| **Phase 2A — Headless Tests & CI Registration** | **Chores / Test Agent** | Add `tests/test_mecab_ruby_headless_contract.py` (36th suite), register in `.github/workflows/ci-headless.yml` Step D, update `35 -> 36` suite count pins in `tests/test_pa04_headless_contract.py` & `tests/test_pa05b_headless_contract.py`, run all 36 headless suites + zero-`.pyc` check. |
| **Phase 2B — Docs & Symbol Index** | **Chores / Docs Agent** | Add `DEC-26` to `docs/project/DECISIONS.md`; update `docs/specs/TECHNICAL_SPEC.md`, `docs/project/FEATURES.md`, `docs/architecture/ARCHITECTURE.md`; run `tools/generate_symbol_index.py` + `--check`; verify `PROJECT_STATE.md <= 15,360` B. |
| **Phase 2C — Live Windows 11 QA Gate** | **Local Windows QA** | Verify live `D:\Reference\Misora-Reference\T++\3rdParty\MeCab` (`mecab.exe` + `dic\ipadic`) and live `fugashi`, `0` orphan processes after toggle OFF / teardown, `weakref.ref(app)() is None`, 100% & 125% DPI Light/Dark screenshots (`Dialogue + Dual`, `Raw Text`, `All Script + Dual`, `Options -> MeCab`), and archive walkthrough + screenshots in `D:\Reference\Misora-Reference\`. |

---

## Proposed Changes (Phase 1 — Core & GUI Scope)

### 1. Dual-Backend Tokenizer Package (`core/mecab/`)

Zero module-scope `import misora`. Zero edits to `core/mtl_plugins/atlas_supervisor.py`.

#### [NEW] [config.py](file:///d:/Misora-Editor/core/mecab/config.py)
- Constants:
  - `BACKEND_MODES = ("auto", "mecab_exe", "python")` with UI labels (`"Auto (mecab.exe -> Python)"`, `"mecab.exe (Supervised)"`, `"Python (fugashi / MeCab)"`).
  - `RENDER_STYLES = ("ruby", "inline")` with UI labels (`"Above-Kanji Ruby"`, `"Inline Parentheses"`).
  - `READING_TARGETS = ("hiragana", "katakana", "romaji", "wakati")` with UI labels (`"Hiragana"`, `"Katakana"`, `"Romaji"`, `"Wakati"`).
- `canonical_mecab_identity(exe_path: str, dic_dir: str = "") -> str`:
  - Trims inputs; returns `""` if `exe_path` is empty.
  - Uses `os.path.normcase(os.path.normpath(...))` **without** resolving symlinks (`Path.resolve()` forbidden so reparse validation stays authoritative). Returns `f"{norm_exe}|{norm_dic}"`.
- `@dataclass class MecabConfig`:
  - `backend: str = "auto"`
  - `exe_path: str = ""`
  - `dic_dir: str = ""`
  - `trusted: bool = False`
  - `trusted_identity: str = ""`
  - `render_style: str = "ruby"`
  - `reading_target: str = "hiragana"`
  - Property `current_identity -> str` and `is_exe_trusted -> bool` (`bool(self.trusted and self.current_identity and self.trusted_identity == self.current_identity)`).
  - `from_dict(data)` (fail-closed defaults for invalid enums; clears `trusted` if `trusted_identity != current_identity`) and `to_dict()` for additive top-level `"mecab"` JSON persistence in `misora_config.json`.
- Frozen result models:
  - `MecabToken(surface: str, reading: str = "", has_ruby: bool = False, is_protected: bool = False, is_newline: bool = False)`
  - `MecabResult(tokens: Tuple[MecabToken, ...], inline_text: str, clean_text: str, backend_used: str, reading_target: str, error: Optional[str] = None)`

#### [NEW] [formatter.py](file:///d:/Misora-Editor/core/mecab/formatter.py)
- **Single-Pass Tag & Newline Splitter (`split_protected_spans`):**
  - Uses `core/ngui_tags.py:TagMasker.TOKEN_REGEX.finditer(text)` to segment text into ordered `("newline" | "protected" | "text", span_str)` spans.
  - Physical line breaks (`\r\n`, `\n`) -> `kind="newline"`.
  - All NGUI tags (`[b]`, `[-]`, `[rub:...]...[/rub]`, `[size=...]`, colors/gradients, `{playername}`, `{0}`, literal `\\n`) -> `kind="protected"` (emitted verbatim, **never** tokenized and **never** replaced with `__M_<n>__`).
  - Plain `"text"` spans are further split on ASCII horizontal whitespace runs (`[ \t]+`) and NUL (`\x00`) so ASCII spaces/tabs are preserved verbatim (preventing MeCab's default space stripping from violating surface parity).
  - When active worker charset is CP932/Shift_JIS, plain spans are sub-split around characters unencodable in `cp932` (`non-CP932 passthrough`), emitting unencodable characters (e.g., emoji, rare CJK) verbatim without IPC error.
- **Feature-Column Extraction (`extract_reading_from_features`):**
  - Supports IPADic (`9` columns -> `cols[7]`) and UniDic (`17`, `26`, `29` columns -> `cols[6]` `kana`).
  - Rejects empty/`"*"` readings; normalizes half-width katakana if encountered.
- **Strict Surface-Text Parity (`align_surface_tokens`):**
  - Verifies sequential cursor alignment of returned morpheme surfaces against the sent plain sub-run (skipping only whitespace if a backend drops it, never non-whitespace).
  - If any mismatch occurs, fails closed by emitting the original plain sub-run verbatim (`"".join(t.surface for t in result.tokens) == original_text` holds unconditionally).
- **Kanji Filtering & Conservative Okurigana Stem Stripping (`split_okurigana_token`):**
  - Kanji regex: `[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff]` (plus `々`/`〆`/`ヶ` only when paired with kanji or inside a kanji word).
  - Pure Hiragana, pure Katakana, ASCII, digits, whitespace, and punctuation -> `has_ruby=False, reading=""`.
  - Mixed Kanji+Kana tokens (e.g. `新しい`/`あたらしい`, `食べる`/`たべる`, `お届け`/`おとどけ`):
    1. Convert reading to Hiragana for matching.
    2. Strip matching leading kana prefix -> plain `MecabToken(prefix)`.
    3. Strip matching trailing okurigana suffix (keeping >= 1 stem char and >= 1 reading char) -> plain `MecabToken(suffix)`.
    4. Emit middle kanji stem as `MecabToken(stem, reading=converted_reading, has_ruby=True)` (conservative: if medial kana remains inside the stem, keep stem intact so readings are never misaligned).
- **4 Reading Targets (`convert_reading`, `format_inline_tokens`):**
  - `"hiragana"`: Katakana (`U+30A1..U+30F6`) -> Hiragana (`U+3041..U+3096`).
  - `"katakana"`: Hiragana -> Katakana.
  - `"romaji"`: Clean-room MIT Hepburn romanizer (monographs, yoon digraphs `きゃ`/`しゃ`/`ちゃ`/`じょ`/`ふぁ`/`てぃ`/`ゔぁ`, *sokuon* `っ`/`ッ` consonant doubling including `t` before `ch`, syllabic `ん` with `n'` before vowels/y, and prolonged sound mark `ー`).
  - `"wakati"`: Word-spacing mode; `has_ruby=False` on all tokens; `inline_text` joins tokenized morphemes inside plain runs with single spaces while preserving NGUI tags and `\n` verbatim.
  - For `"hiragana"`/`"katakana"`/`"romaji"`, `format_inline_tokens()` emits `f"{tok.surface}({tok.reading})"` when `tok.has_ruby and tok.reading`, else `tok.surface`.

#### [NEW] [supervisor.py](file:///d:/Misora-Editor/core/mecab/supervisor.py)
Self-contained Win32 supervised process host strictly following `DEC-26` S1/S2/S3 (zero imports from or edits to `core/mtl_plugins/atlas_supervisor.py`):
- **Constants:** `DEFAULT_IDLE_TIMEOUT_SEC = 120.0`, `MECAB_BUFFER_SIZE = 65536`, `MAX_INPUT_BYTES = 32768`, `MAX_LINE_BYTES = 16384`, `MAX_FRAME_BYTES = 524288`, `MAX_TOKENS_PER_LINE = 8192`, `MAX_STDERR_BYTES = 16384`.
- **S2 Validation:**
  - `validate_no_reparse_points(path: Path, label: str) -> Path`: rejects relative paths, `is_symlink()`, and `FILE_ATTRIBUTE_REPARSE_POINT` across `path` and all parents.
  - `inspect_pe_binary(path: Path, *, expect_dll: bool, require_cui: bool) -> int`: parses `MZ` -> `e_lfanew` -> `PE\0\0`, accepts x86 (`0x014C` / `0x010B`) and x64 (`0x8664` / `0x020B`), checks `IMAGE_FILE_DLL` and optional CUI (`3`) subsystem, returns `machine`.
  - `validate_mecab_paths(exe_path: str, dic_dir: str = "") -> Tuple[Path, Optional[Path], str]`:
    - Validates `exe_path` (non-reparse file, PE CUI non-DLL).
    - If adjacent `exe_path.parent / "libmecab.dll"` exists, validates non-reparse, `IMAGE_FILE_DLL`, matching `machine`, **without** requiring CUI (Spike finding #1).
    - If `dic_dir` non-empty: validates non-reparse directory + non-reparse `sys.dic`; sets `rc_arg = "NUL"`.
    - If `dic_dir` empty: validates non-reparse sibling `exe_path.parent / "mecabrc"`; sets `rc_arg = str(mecabrc_path)`.
- **S3 Native Win32 Launcher (`_spawn_win32_mecab_process`):**
  - `CreatePipe` x3 (only child ends `HANDLE_FLAG_INHERIT`), `CreateJobObjectW` + `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, `STARTUPINFOEXW` (`HANDLE_LIST` + atomic `PROC_THREAD_ATTRIBUTE_JOB_LIST`), `CreateProcessW(..., EXTENDED_STARTUPINFO_PRESENT | CREATE_SUSPENDED | CREATE_NO_WINDOW | CREATE_UNICODE_ENVIRONMENT, ...)`, `lpCurrentDirectory = str(exe_path.parent)`, minimal env `f"SystemRoot={sys_root}\0\0"`, verify `IsProcessInJob` before `ResumeThread`, leak-free handle/FD/stream unwind on startup errors, single handle ownership via `msvcrt.open_osfhandle` -> `os.fdopen(..., buffering=0)`.
- **Empirical `-D` Probe (`probe_dictionary_metadata`):**
  - Fixed argv `[str(exe_p), "-r", rc_arg, *(["-d", str(dic_p)] if dic_p else []), "-D"]` under the same Win32 Job Object launcher.
  - Accepts exit code **`0` or `1`** when stdout contains a valid `charset:` line (Spike Trap #1).
  - Maps `charset:` -> Python codec (`utf-8`, `cp932`, `euc-jp`; never reads `dicrc` `config-charset`, Spike Trap #2).
- **Persistent Worker (`MecabSupervisor`):**
  - Fixed argv `[str(exe_p), "-r", rc_arg, *(["-d", str(dic_p)] if dic_p else []), "-b", "65536"]`.
  - Per-generation stdout reader thread collecting `(surface, feature_tuple)` rows until bare `b"EOS"` (never matching `"EOS\t..."`) with bounded line/frame/token caps; bounded 16 KiB stderr ring buffer.
  - Condition-backed FIFO request serialization, `cancel_event` + wall-clock deadline polling (`queue.get(timeout=0.05)`), fail-closed worker eviction on timeout/EOF/oversize/protocol error.
  - Guarded **120 s** idle-shutdown timer tagged by `(generation, idle_seq)`.
  - `stop_worker(reason)` and `shutdown()`.
  - Injectable `spawner` and `prober` callables for cross-platform headless unit tests.

#### [NEW] [python_backend.py](file:///d:/Misora-Editor/core/mecab/python_backend.py)
- Optional in-process 64-bit Python fallback (`fugashi` preferred, then `MeCab`), zero `requirements.txt` additions.
- Thread-safe cached tagger singleton (`threading.RLock`, built once on first use, cleared on `shutdown()`).
- `detect_python_backend() -> Tuple[bool, str]` (uses `importlib.util.find_spec` without constructing a tagger for cheap Options UI status display).
- `tokenize_line(line: str) -> List[Tuple[str, Tuple[str, ...]]]`:
  - For `fugashi`: iterates `tagger(line)`, extracts `(node.surface, tuple(node.feature))` (or falls back to `feature_raw.split(",")` for `GenericTagger`).
  - For `MeCab` (`mecab-python3`): calls `tagger.parse(line)`, parses `<surface>\t<features>` rows until `EOS`.

#### [NEW] [runtime.py](file:///d:/Misora-Editor/core/mecab/runtime.py)
App-owned `MecabRuntime`:
- Owns committed `MecabConfig`, authoritative live S1 consent (`_exe_trusted`, `_exe_trusted_identity`), `MecabSupervisor`, `PythonMecabBackend`, and bounded LRU cache (`OrderedDict`, `maxsize=512`, keyed by `(text, backend_cache_key, reading_target)`).
- **Backend Dispatch Decision Table (`_resolve_backend`):**

| Configured `backend` | `exe_path` set & S1-trusted | Python (`fugashi`/`MeCab`) installed | Runtime Behavior |
|---|---|---|---|
| `"auto"` | Yes | Any | Supervised `mecab.exe` (fail closed with diagnostic if worker errors) |
| `"auto"` | No | Yes | Cached in-process Python (`fugashi` / `MeCab`) |
| `"auto"` | No | No | Render-only passthrough + non-intrusive status hint |
| `"mecab_exe"` | Yes | Any | Supervised `mecab.exe` (strict) |
| `"mecab_exe"` | No | Any | Fail closed (passthrough + consent/config error; **never** falls back to Python) |
| `"python"` | Any | Yes | Cached in-process Python (no S1 exe consent needed) |
| `"python"` | Any | No | Fail closed (passthrough + `"fugashi/MeCab not installed"` error) |

- **Live S1 Consent & Lifecycle:**
  - `sync_from_config(cfg: MecabConfig)`: updates live consent/identity under lock; immediately calls `supervisor.stop_worker(...)` if consent revoked, identity changed, or backend switched to `"python"`; clears LRU cache when effective tokenization parameters change.
  - `require_exe_consent(cfg: MecabConfig)`: verified before every spawn and warm request (fail closed).
  - `stop_worker(reason="")`: immediately terminates `mecab.exe` when user toggles `MeCab` OFF (`DEC-26` S3).
  - `shutdown()`: sets shutdown flag, cancels pending async jobs, shuts down `MecabSupervisor` and `PythonMecabBackend`, clears LRU cache.
- **Cache-First Sync + Non-Blocking Async Dispatch:**
  - `get_cached(text: str, *, reading_target: Optional[str] = None) -> Optional[MecabResult]`: O(1) UI-thread cache hit.
  - `tokenize_sync(text: str, *, cancel_event=None, timeout_sec=5.0) -> MecabResult`: executes full tokenization + formatting (off UI thread).
  - `request_async(surface_id: str, text: str, generation: int, on_complete: Callable[[int, str, MecabResult], None]) -> None`:
    - Keeps latest pending request per `surface_id` (`"raw_text"`, `"dual_source"`, plus bounded per-card key `f"as_card:{idx}"`) processed by a single daemon worker thread woken via `threading.Condition` (only spawned lazily on first async miss, exited cleanly on `shutdown()`).
    - Results posted to a `queue.Queue`; host schedules on-demand `app.after(15, app._poll_mecab_queue)` ONLY while `in_flight > 0` (**zero idle background pollers**).
  - `test_configuration() -> Tuple[bool, str]`: Save-gated diagnostic probe running `"新しい物語が始まる"` against the committed runtime config and returning `(ok, summary_with_backend_charset_ms_and_sample)`.

#### [NEW] [__init__.py](file:///d:/Misora-Editor/core/mecab/__init__.py)
Clean re-exports of `BACKEND_MODES`, `RENDER_STYLES`, `READING_TARGETS`, `MecabConfig`, `MecabToken`, `MecabResult`, `MecabRuntime`, `canonical_mecab_identity`.

---

### 2. Raw Text Snapshot Compatibility Seam

#### [MODIFY] [raw_text_snapshot.py](file:///d:/Misora-Editor/core/raw_text_snapshot.py)
- Preserve `transform_raw_text(text, context=None, transform="Original") -> str`, `_TRANSFORMS["MeCab"]` override precedence, and module-scope `import importlib` (required by `tests/test_pa02a_headless_contract.py:234` which patches `core.raw_text_snapshot.importlib.import_module`).
- Update `_mecab_transform(text, context)`:
  1. If `context` contains a `"mecab_runtime"` with a cached hit (`runtime.get_cached(text)`), return `cached.inline_text` immediately.
  2. Otherwise, preserve the existing safe `importlib.import_module("MeCab")` fallback returning `text` on `ImportError` / any exception so standalone callers and `test_pa02a_headless_contract.py` pass unchanged.

---

### 3. True Above-Kanji Ruby Layout & Canvas Widget (`ui/ruby_layout.py`, `ui/ruby_view.py`)

Zero module-scope `import misora`. Zero `window_create` / per-token child widgets.

#### [NEW] [ruby_layout.py](file:///d:/Misora-Editor/ui/ruby_layout.py)
Pure Python (zero `tkinter` import) for 100% headless unit testability:
- `RubyLayoutMetrics`, `PositionedToken`, `RubyLayoutResult` frozen dataclasses.
- `compute_ruby_layout(tokens, max_width, measure_base, measure_ruby, metrics) -> RubyLayoutResult`:
  - Computes uniform line pitch (`ruby_linespace + ruby_gap + base_linespace` when any token has ruby, else `base_linespace`) for crisp vertical rhythm.
  - Centers base and ruby horizontally inside `cell_w = max(base_w, ruby_w)`.
  - Wraps cleanly at token boundaries; places single oversized tokens on their own line without infinite loops; preserves consecutive explicit `\n` blank lines.
- `hit_test_token(layout: RubyLayoutResult, x: float, y: float) -> Optional[int]`: exact bounding-box hit test with same-line nearest-token fallback for smooth mouse drag selection.
- `extract_selected_surface(layout: RubyLayoutResult, start_idx: int, end_idx: int) -> str`: contiguous clean Japanese surface text (preserving `\n`, zero ruby leakage).
- `extract_selected_inline(layout: RubyLayoutResult, start_idx: int, end_idx: int) -> str`: contiguous `漢字(かんじ)` inline furigana string.

#### [NEW] [ruby_view.py](file:///d:/Misora-Editor/ui/ruby_view.py)
Thin `tk.Frame` wrapping one `tk.Canvas` + vertical `ttk.Scrollbar`:
- `RubyCanvasView(parent, *, clipboard_fn=None, on_status=None)`:
  - Builds `tkfont.Font` instances for base text (matching dialogue font family/size/weight) and ruby text (`max(7, round(base_size * 0.58))`), relying purely on `Font.measure()` and `Font.metrics()` (no manual `×1.25` DPI scaling).
  - `apply_theme(bg, fg, ruby_fg, select_bg, select_fg, border_col, base_font_tuple)`: computes WCAG AA >= 4.5 `ruby_fg` via `ui.theme_utils._ensure_wcag_fg()`, applies theme colors, recreates/updates `tkfont.Font` metrics, and triggers relayout.
  - `set_tokens(tokens: Tuple[MecabToken, ...], *, clean_text: str = "")` and `set_plain_text(text: str)` (used immediately on cache miss for zero flicker).
  - Debounced `<Configure>` relayout (`25 ms`, tracked in `self._resize_after_id`).
  - Scoped local `<MouseWheel>` binding strictly on `self.canvas` (never `bind_all`).
  - **Selection & Copy Ergonomics (Decision 2-4 A):**
    - `<Button-1>`: focuses canvas, sets anchor & single-token selection (or clears on background).
    - `<B1-Motion>`: updates range `[anchor .. hover_idx]`, redraws selection highlight rects behind text.
    - `<Shift-Button-1>`: extends range from anchor.
    - `<Control-a>` / `<Control-A>`: selects all non-newline tokens.
    - `<Control-c>` / `<Control-C>`: copies selected clean surface text (or full box clean text if nothing selected) via `clipboard_fn` (`app.safe_clipboard_set`), never leaking ruby.
    - `<Button-3>`: themed `tk.Menu` with `Copy Selected`, `Copy Clean JP`, `Copy Token`, `Copy Inline Furigana`.
  - `destroy()`: cancels `_resize_after_id`, destroys context menu, unbinds canvas events, clears items, nulls `_base_font`, `_ruby_font`, `_clipboard_fn`, `_on_status`, and calls `super().destroy()` (`weakref.ref(app)() is None` safe).

---

### 4. Bottom Dock & Dual View Sibling Integration

#### [MODIFY] [bottom_dock.py](file:///d:/Misora-Editor/ui/mixins/bottom_dock.py)
- Preserve `self.txt_raw_text`, `self.btn_raw_text_mecab` (`text="MeCab"`), `self.cmb_raw_text_transform = self.btn_raw_text_mecab`, zero `ttk.Combobox(` (`test_pa02b_headless_contract.py:190-192`).
- Store `self._raw_text_scroll = raw_text_scroll` and instantiate sibling `self.raw_text_ruby_view = RubyCanvasView(self.raw_text_body, clipboard_fn=getattr(self, "safe_clipboard_set", None), on_status=getattr(self, "show_toast", None))` (initially unpacked).
- In `_toggle_raw_text_mecab()`:
  - When toggling OFF (`"Original"`), immediately call `runtime.stop_worker(reason="MeCab toggled OFF")` (`DEC-26` S3).
- In `_sync_raw_text_mecab_button()`:
  - Keep exact `text="MeCab"`, `relief="sunken"/"flat"`, `bg=active_bg/panel_bg` (`test_pa02b_live_tk.py:155-168`), while enriching tooltip text with active reading target & render style when ON.
- In `_update_bottom_tab_styles()`:
  - Also apply readonly tint, WCAG contrast colors, and dialogue font to `self.raw_text_ruby_view`.
- In `_refresh_raw_text_panel()`:
  - Keep `self.txt_raw_text` permanently alive and populated.
  - Determine if custom `_TRANSFORMS["MeCab"]` is registered (`"MeCab" in raw_text_snapshot._TRANSFORMS`): if so, preserve legacy custom-transform behavior verbatim.
  - When `MeCab` is ON, `original is not None`, not `is_box0_active`, and `mecab_runtime` is present:
    - Bump `self._mecab_raw_text_gen += 1`.
    - Check `cached = runtime.get_cached(raw_clean)`:
      - If `render_style == "ruby"` and `reading_target != "wakati"`:
        - Swap visibility: `pack_forget()` `txt_raw_text` + `_raw_text_scroll`, pack `raw_text_ruby_view`.
        - If `cached`: render `cached.tokens` immediately; also populate `txt_raw_text` with `cached.inline_text`.
        - If miss: render plain text in `raw_text_ruby_view` immediately + `runtime.request_async("raw_text", raw_clean, gen, callback)` (when ready and gen/toggle still match, update `raw_text_ruby_view` and `txt_raw_text`).
      - Else (`"inline"` or `"wakati"`):
        - Show `txt_raw_text` + `_raw_text_scroll`, hide `raw_text_ruby_view`.
        - If `cached`: populate `txt_raw_text` with `cached.inline_text`.
        - If miss: populate `txt_raw_text` with `raw_clean` + `runtime.request_async(...)` to update on arrival.
  - When `MeCab` is OFF (or Box 0 / unavailable snapshot): ensure `raw_text_ruby_view` is hidden and `txt_raw_text` + `_raw_text_scroll` are packed.

#### [MODIFY] [dual_view.py](file:///d:/Misora-Editor/ui/dual_view.py)
- Preserve zero `ttk.Combobox(` / `ttk.Button(` in Dual header (`test_pa02b_headless_contract.py:170-171`) and keep `self.source_text` permanently alive & populated (`test_pa02b_live_tk.py`).
- Instantiate sibling `self.source_ruby_view = RubyCanvasView(self.source_body_row, clipboard_fn=getattr(app, "safe_clipboard_set", None), on_status=getattr(app, "show_toast", None))` (initially unpacked).
- In `refresh_source()`:
  - Keep `self.source_text` updated identically (preserving `_sync_box_heights()`, Box 0 metadata, and `test_pa02b_live_tk.py`).
  - When `MeCab` is ON, `not is_box0`, `original is not None`, no custom `_TRANSFORMS["MeCab"]`, `render_style == "ruby"`, and `reading_target != "wakati"`:
    - Hide `self.source_text` + `self.source_scroll_x`, pack `self.source_ruby_view` (`fill="both", expand=True`).
    - Cache hit -> immediate `source_ruby_view.set_tokens(cached.tokens)` + populate `source_text` with `cached.inline_text`.
    - Cache miss -> immediate plain render + `runtime.request_async("dual_source", raw_clean, gen, callback)`.
  - Otherwise -> hide `self.source_ruby_view`, restore `self.source_scroll_x` + `self.source_text` (exact Box 0 / dialogue packing preserved), and for Inline/Wakati cache miss, dispatch async update to `self.source_text`.
- In `populate_pool_card_source(card, box_index)` (`All Script + Dual`, **strictly Inline Parentheses `tk.Text` in v1**):
  - Never create a `RubyCanvasView` in pool cards; zero edits to `ui/mixins/all_script_view.py`.
  - When `MeCab` is ON (and no custom `_TRANSFORMS["MeCab"]`):
    - Cache hit -> populate `card.txt_source` immediately with `cached.inline_text`.
    - Cache miss -> populate `card.txt_source` immediately with `raw_clean` (60 FPS non-blocking!) and dispatch async request for `f"as_card:{box_index}"`; callback checks `not self.destroyed`, `self.active`, `card.winfo_exists()`, `getattr(card, "bound_box_idx", None) == box_index`, and `MeCab` still ON before updating `card.txt_source`.
- In `apply_theme()`: also theme `self.source_ruby_view`.
- In `destroy()`: destroy `self.source_ruby_view` and null reference.

---

### 5. Options Modal (`ui/dialogs/options_modal.py`)

#### [MODIFY] [options_modal.py](file:///d:/Misora-Editor/ui/dialogs/options_modal.py)
- Keep exact 5 `CATEGORIES` (`test_pa02b_headless_contract.py:322-331`).
- **NEVER** include the banned string `"Offline Plugins"` anywhere in `options_modal.py` (`test_pa02b_headless_contract.py:366`).
- Inside `_build_mtl_xuat(self, parent)` (already inside scrollable `tk.Canvas` + `_bind_scoped_mousewheel` for `760x520 @ 125% DPI`), add one cohesive `ttk.LabelFrame(body, text="MeCab Furigana (Render-Only)", padding=(8, 6))`:
  - **Row 0 — Backend:** `ttk.Combobox` (`Auto (mecab.exe -> Python)`, `mecab.exe (Supervised)`, `Python (fugashi / MeCab)`, `state="readonly"`) + inline Python status badge (`fugashi detected` / `MeCab detected` / `Python backend not installed`).
  - **Row 1 — Render Style & Reading Target:** side-by-side readonly `ttk.Combobox` controls (`Above-Kanji Ruby` / `Inline Parentheses` and `Hiragana` / `Katakana` / `Romaji` / `Wakati`).
  - **Row 2 — `mecab.exe` Path:** `ttk.Entry` + `[ Browse... ]` (`filedialog.askopenfilename`, `self.window.lift()`) + `[ Clear ]`.
  - **Row 3 — Dictionary Dir (Optional):** `ttk.Entry` + `[ Browse... ]` (`filedialog.askdirectory`, `self.window.lift()`) + `[ Clear ]`.
  - **Row 4 — S1 Explicit Opt-In Trust:** `ttk.Checkbutton` (`"I trust this local mecab.exe & dictionary to run as a supervised background worker (DEC-26)"`) initialized `True` ONLY when saved `cfg.is_exe_trusted` matches current identity.
    - **Auto-clear trace:** editing `exe_path` or `dic_dir` immediately unchecks the S1 trust checkbox (`False`) and marks draft dirty (disabling `[ Test ]` until saved).
  - **Row 5 — Non-Sandbox Disclosure:** muted wrapped label: `"Note: Windows Job Object supervision provides process lifecycle containment only — it is not a security sandbox."`
  - **Row 6 — Actions & Feedback:** `[ Save MeCab Settings ]` (`style="Pink.TButton"`), Save-gated `[ Test ]` (`style="Small.TButton"`, disabled when draft != committed config or when `backend == "mecab_exe"` and not trusted), and status feedback label (`status_ok` / `status_error` / `fg_muted`).
- **Save & Test Flow:**
  - `_save_mecab_settings()`: commits `MecabConfig` to `app.mecab_config`, calls `app._on_mecab_config_saved()` (which calls `app._mecab_runtime.sync_from_config(...)`, saves `misora_config.json` via `app._save_user_prefs(silent=True)`, refreshes Bottom Dock & Dual View & All Script pool cards), re-enables `[ Test ]`, and shows toast.
  - `_test_mecab_settings()`: verifies draft matches committed config (Save-gated), cancels any prior test worker, runs `app._mecab_runtime.test_configuration()` on a daemon thread, polls via modal-local `after()` (cleaned up on `_clear_page()` / `close()`), and renders result (`OK: mecab.exe (UTF-8, 0.8 ms) -> 新(あたら)しい物語(ものがたり)が始(はじ)まる` or actionable error).
- **Teardown & Mousewheel:**
  - Call `self._bind_scoped_mousewheel(canvas, body)` *after* building the MeCab section so every child widget gets safe wheel routing (and `TCombobox` wheel scrolling stays blocked).
  - Track all MeCab vars via `_track_trace()`, tooltips via `_track_tooltip()`, and clean up all MeCab refs + cancel any running test thread/after-id in `_clear_page()` and `close()`.

---

### 6. Host Wiring (`misora.py`)

#### [MODIFY] [misora.py](file:///d:/Misora-Editor/misora.py)
- **Initialization (`__init__`, ~line 521):**
  - `self.mecab_config: MecabConfig = MecabConfig()`
  - `self._mecab_runtime: MecabRuntime = MecabRuntime()`
  - `self._mecab_poll_job: Optional[str] = None`
  - `self._mecab_raw_text_gen: int = 0`
- **Config Persistence (`_load_user_prefs` / `_save_user_prefs`):**
  - Load additive top-level `raw.get("mecab")` via `MecabConfig.from_dict(...)` and immediately call `self._mecab_runtime.sync_from_config(self.mecab_config)`. (Completely isolated from `"mtl"`, zero `MTLConfig` changes, zero XUAT cache invalidation!)
  - Save `"mecab": self.mecab_config.to_dict()` in `_save_user_prefs()`.
- **On-Demand Async Queue Poller (`_schedule_mecab_poll`, `_poll_mecab_queue`):**
  - Drains `self._mecab_runtime` completion queue on UI thread, invokes surface callbacks, and re-schedules `self.after(15, self._poll_mecab_queue)` ONLY while `self._mecab_runtime.has_pending_work()` is True (zero idle pollers!).
- **Config Change Hook (`_on_mecab_config_saved`):**
  - Calls `self._mecab_runtime.sync_from_config(self.mecab_config)`, saves prefs, calls `self._refresh_raw_text_panel()` (which also refreshes `DualViewController`), and calls `dual._sync_pool_cards()` if Dual + All Script is active.
- **Teardown (`_teardown_app_resources`, ~line 1188):**
  - Destroy `raw_text_ruby_view` if present and null reference.
  - Cancel `_mecab_poll_job` (add `"_mecab_poll_job"` to the `job_attr` cleanup tuple at line 1199).
  - Call `mecab_rt.shutdown()` deterministically (right alongside `self._mtl_plugin_runtime.shutdown()`).

---

## Preserved Invariants & Regression Watchlist

| Existing Contract Test / Lock | Exact Guard in This Plan |
|---|---|
| `tests/test_pa02a_headless_contract.py:234` (`patch("core.raw_text_snapshot.importlib.import_module", side_effect=ImportError)`) | Keep `import importlib` at module scope in `core/raw_text_snapshot.py`; standalone `_mecab_transform` still invokes `importlib.import_module` and returns input unchanged on `ImportError`. |
| `tests/test_pa02a_headless_contract.py:567`, `test_pa03`, `test_pa04`, `test_pa05b` (`__version__ = "1.4.15.38"`) | `__init__.py` untouched (`1.4.15.38`). |
| `tests/test_pa02b_headless_contract.py:170,190-192` | Zero `ttk.Combobox(` in `ui/dual_view.py` or `ui/mixins/bottom_dock.py`; keep `text="MeCab"` and `self.cmb_raw_text_transform = self.btn_raw_text_mecab`. |
| `tests/test_pa02b_headless_contract.py:322-331,366` | Exact 5 `CATEGORIES` in `OptionsSettingsModal`; never write `"Offline Plugins"` in `options_modal.py`. |
| `tests/test_pa02b_live_tk.py:153-248,589-673` | `txt_raw_text` and `DualViewController.source_text` stay alive & populated; `btn_raw_text_mecab` keeps `"MeCab"` label & `flat`/`sunken` toggle styling. |
| `tests/test_mod_10_ui_mixins_all_script_view_extract.py` (`55` callables) | `ui/mixins/all_script_view.py` is **untouched**; `All Script + Dual` stays Inline Parentheses inside `DualViewController.populate_pool_card_source()`. |
| `tests/test_mod_12_ui_mixins_mtl_drawer_extract.py` (`26` callables) | `ui/mixins/mtl_drawer.py` is **untouched**. |
| `tests/test_pa05b_headless_contract.py` (`core/mtl_plugins/`) | `core/mtl_plugins/atlas_supervisor.py` and `core/mtl_engine.py` are **untouched**; MeCab never enters `OFFLINE_ENGINES` or `MTLConfig`. |
| `tests/test_pa04_headless_contract.py:491` & `tests/test_pa05b_headless_contract.py:770` (`35` CI suites) | Updated cleanly `35 -> 36` in Phase 2A when registering `tests.test_mecab_ruby_headless_contract`. |
| `weakref.ref(app)() is None` & zero idle pollers | On-demand `_mecab_poll_job`, `RubyCanvasView.destroy()` releases `tkfont.Font` & callbacks, `MecabRuntime.shutdown()` kills worker & joins/stops threads cleanly. |

---

## Verification Plan

### Phase 1 Quick Verification (Smart Agent — Max 1 Syntax Check)
Run once after core & GUI implementation is complete (zero `.pyc`, zero test/chore execution):
```powershell
py -3.12 -B -W error::SyntaxWarning -c "import codecs; from pathlib import Path; files=['core/mecab/__init__.py','core/mecab/config.py','core/mecab/formatter.py','core/mecab/supervisor.py','core/mecab/python_backend.py','core/mecab/runtime.py','core/raw_text_snapshot.py','ui/ruby_layout.py','ui/ruby_view.py','ui/mixins/bottom_dock.py','ui/dual_view.py','ui/dialogs/options_modal.py','misora.py']; [compile(codecs.decode(Path(f).read_bytes(),'utf-8-sig'),f,'exec') for f in files]; print('SYNTAX PASS:', len(files))"
```

### Phase 2A — Automated Headless Tests & CI Gate (Handoff Scope)
1. Author `tests/test_mecab_ruby_headless_contract.py` (36th suite) covering:
   - `MecabConfig` schema, `canonical_mecab_identity` (non-resolving), live S1 consent fail-closed checks, and path-edit auto-clear.
   - `formatter.py`: NGUI tag/placeholder/newline protection (zero `__M_<n>__` sent to backend), exact surface-text parity (including spaces, tabs, literal `"EOS"`, consecutive `\n`), non-CP932 passthrough, IPADic `9`-col & UniDic `17`/`26`/`29`-col reading extraction, okurigana stem stripping (`新しい` -> `新[あたら]しい`, `お届け` -> `お` + `届[とど]` + `け`), Kanji-only suppression, and all 4 targets (`Hiragana`, `Katakana`, `Romaji` + sokuon doubling, `Wakati`).
   - `supervisor.py`: S2 non-reparse & PE x86/x64 CUI + GUI-subsystem DLL checks, `-D` probe accepting exit code `0` or `1` and ignoring `dicrc` `config-charset`, fake persistent `mecab.exe` worker (`EOS` framing, literal `EOS` input, oversize/EOF/timeout eviction, 120 s idle timer race guard), and **real Windows Job Object grandchild kill test** (`@unittest.skipUnless(sys.platform == "win32", ...)`).
   - `python_backend.py` & `runtime.py`: backend selection matrix (`auto`/`mecab_exe`/`python`), LRU cache hits, latest-box-wins generation gating, immediate `stop_worker()` on toggle OFF, and deterministic `shutdown()`.
   - `ui/ruby_layout.py`: pure headless layout math (centering when `ruby_w > base_w` vs `base_w > ruby_w`, token wrapping, oversized token guard, blank lines, `hit_test_token`, `extract_selected_surface` clean JP, `extract_selected_inline`).
   - Governance & architecture locks: zero module-scope `import misora`, `atlas_supervisor.py` untouched, `__version__ = "1.4.15.38"`, `DEC-26` + `"not a security sandbox"` in `DECISIONS.md` and `TECHNICAL_SPEC.md`, exact 36 CI suites in `.github/workflows/ci-headless.yml`.
2. Run all 36 headless suites + zero-`.pyc` check + N-4 symbol index parity:
```powershell
py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py
py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py --check
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_mecab_ruby_headless_contract tests.test_pa02a_headless_contract tests.test_pa02b_headless_contract tests.test_pa04_headless_contract tests.test_pa05b_headless_contract tests.test_mod_10_ui_mixins_all_script_view_extract tests.test_mod_12_ui_mixins_mtl_drawer_extract
```
(Followed by the full 36-suite Step D command from `.github/workflows/ci-headless.yml`.)

### Phase 2C — Manual & Live Windows 11 Verification (Handoff Scope)
1. **Live Supervised `mecab.exe` QA (`D:\Reference\Misora-Reference\T++\3rdParty\MeCab`):**
   - Configure `bin\mecab.exe` + `dic\ipadic` in `Options -> MTL & XUAT Settings -> MeCab Furigana (Render-Only)`.
   - Verify `[ Test ]` is disabled while unsaved or untrusted, trust auto-clears on path edit, and after checking S1 trust + `[ Save MeCab Settings ]`, `[ Test ]` reports UTF-8 IPADic with warm latency `< 2 ms`.
   - Toggle `MeCab` ON in Bottom Dock `Raw Text` and `Dialogue + Dual`: verify True Above-Kanji Ruby renders cleanly over Kanji (with okurigana unannotated and NGUI tags intact), token drag selection + `Ctrl+C` copies clean Japanese (zero ruby leakage), and right-click context menu works.
   - Switch to `All Script + Dual`: verify smooth 60 FPS inline parentheses (`漢字(かんじ)`) rendering.
   - Toggle `MeCab` OFF and close app: verify `0` orphan `mecab.exe` processes in Task Manager / `tasklist` and `weakref.ref(app)() is None`.
2. **Live Python Fallback (`fugashi`) QA:**
   - Switch Backend to `Python (fugashi / MeCab)`, save, click `[ Test ]`, and verify UniDic 26-col `kana` readings render cleanly across all 4 targets (`Hiragana`, `Katakana`, `Romaji`, `Wakati`).
3. **100% & 125% DPI Light/Dark Visual QA:**
   - Capture screenshots of `Dialogue + Dual` (Ruby), Bottom Dock `Raw Text` (Ruby), `All Script + Dual` (Inline), and `Options -> MTL & XUAT Settings -> MeCab Furigana` in Light and Dark themes at 125% DPI; archive screenshots and `Issue46_MeCab_Ruby_Walkthrough.md` in `D:\Reference\Misora-Reference\`.
