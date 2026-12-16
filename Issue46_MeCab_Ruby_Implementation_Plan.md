# Issue #46 Implementation Plan — MeCab Render-Only Furigana (True Above-Kanji Ruby), Dual-Backend Tokenizer & DEC-26 (Rev 2 — Tempered)

**Target Baseline:** `ImaterialC/Misora-Editor` · branch `feat/mecab-render-ruby-dec26` (from `main@6ec841c8f1d608d8714837f04f17455fa95794d1`)  
**Authoritative Governance:** Issue #46 Stage 1 Synthesis (`#issuecomment-7761850776`), Stage 1.5 Spike + `DEC-26` Contract Lock (`#issuecomment-7762801798`, `PROJECT-LEAD-GO`), and Rev 2 Plan Temper Review (closing 8 verified plan defects & contract locks)  
**Internal Version Pin:** `__version__ = "1.4.15.38"` (**unchanged**)  
**Frozen / Out of Scope:** `PA-05b2` (Custom Offline CLI), `PA-05c` (Tier-2 backup writes/Restore), `PA-06` (4-scope Find & Replace), `Q-18` (Game-style Dialogue Preview Ruby), `core/mtl_plugins/atlas_supervisor.py` (untouched), `AllScriptViewMixin` (`55`-callable lock), `MtlDrawerMixin` (`26`-callable lock), legacy PNGs (`DEC-04`), third-party binaries/dictionaries (`mecab.exe`, `libmecab.dll`, `dic/ipadic`), and `requirements.txt` additions.

---

## Goal Description

Upgrade Misora's existing `PA-02a` / `PA-02b` render-only `MeCab` display hook (`core/raw_text_snapshot.py:_mecab_transform`, `ui/mixins/bottom_dock.py:btn_raw_text_mecab`, `ui/dual_view.py`) from a synchronous per-call `-Owakati` stub into a modular, 100% clean-room MIT, **render-only** Japanese furigana & tokenization subsystem governed by **`DEC-26`**:

1. **Dual-Backend Tokenizer (`core/mecab/`):**
   - **Primary:** Supervised persistent `mecab.exe` worker on Windows (native/WoW64, no 32-bit Python needed) enforcing `DEC-26` S1/S2/S3 (explicit opt-in consent bound to canonical non-reparse `exe_path|dic_dir`, native Win32 suspended `CreateProcessW` + `STARTUPINFOEXW` `HANDLE_LIST`/`JOB_LIST` + `IsProcessInJob`, Tier-1 queued-only cancel with in-flight frame retention, `120 s` guarded idle timer, deterministic teardown).
   - **Secondary Optional Fallback:** Thread-safe serialized, cached in-process 64-bit Python (`fugashi` / `MeCab`) when already installed in the user's Python 3.12 environment, routed strictly off the UI thread via `MecabRuntime`.
   - **Formatting & Integrity:** Single-pass tag/newline splitting protecting empty `[rub:]...[/rub]` and all `TagMasker` tags/placeholders (never feeding `__M_<n>__` into MeCab), explicit `\r\n|\r|\n` splitting (including inside multiline `[rub:...]`), verbatim horizontal whitespace / non-CP932 passthrough, strict surface-text concatenation parity, symmetric kana normalization for conservative okurigana stem stripping (including SMP CJK `U+20000–U+2FA1F`), Kanji-only ruby suppression, and all 4 reading targets (`Hiragana`, `Katakana`, `Romaji`, `Wakati`).
2. **True Above-Kanji Ruby (`ui/ruby_layout.py`, `ui/ruby_view.py`) & UI Integration:**
   - Single lightweight `tk.Canvas` renderer (`RubyCanvasView`) backed by pure, zero-Tk layout/hit-test math (`ui/ruby_layout.py`) using `tkfont.Font.measure()` / `Font.metrics()` (no `window_create`, no DPI double-scaling, WCAG AA >= 4.5 contrast, scoped local `<MouseWheel>`, debounced resize, token-box range selection + clean JP `Ctrl+C` + right-click context menu).
   - Mounted as a sibling widget in `Dialogue + Dual` Source (`ui/dual_view.py`) and Bottom Dock `Raw Text` (`ui/mixins/bottom_dock.py`) via safe `pack()`/`pack_forget()` while keeping `source_text` and `txt_raw_text` permanently alive and populated.
   - `All Script + Dual` remains strictly **Inline Parentheses (`tk.Text`)** in v1 for `DEC-08` 60 FPS pool stability and zero `AllScriptViewMixin` edits, keyed by physical pool slot (`card.win_id`) + per-slot generation + `bound_box_uid`/doc identity checks.
   - Cohesive `MeCab Furigana (Render-Only)` section inside scrollable `Options -> MTL & XUAT Settings` (exact 5 `CATEGORIES` preserved; transactional Save via `mecab_config_override`; additive top-level `"mecab"` config block isolated from `"mtl"`).

---

## Verified Local Windows 11 Spike & Environment Findings

Verified read-only against `D:\Reference\Misora-Reference\T++\3rdParty\MeCab` (`#issuecomment-7762801798`) and live local Python 3.12 (`fugashi` inflected probe):

| Empirical Finding | Implementation Constraint Locked |
|---|---|
| `bin\mecab.exe` is PE32 x86 (`0x014C`) CUI; `bin\libmecab.dll` is PE32 x86 (`0x014C`) DLL with **GUI** subsystem header | PE validation allows `0x014C` (x86) and `0x8664` (x64); `mecab.exe` requires CUI (`3`) & non-DLL; adjacent `libmecab.dll` requires `IMAGE_FILE_DLL` + matching machine architecture, **not** CUI. |
| Reference bundle contains both `bin\mecabrc` and `etc\mecabrc` | When `dic_dir` is empty, probe `exe_path.parent / "mecabrc"` then `exe_path.parent.parent / "etc" / "mecabrc"`, validating non-reparse on both the selected `mecabrc` and the `-D`-reported `filename:` dictionary path. |
| `mecab.exe -D` returned **exit code `1`** with valid metadata (`charset: UTF-8`, `filename: ...`, 9-col IPADic) and empty stderr | `-D` probe MUST accept exit code `0` or `1` whenever valid `charset:` metadata is parsed. |
| `dic\ipadic\dicrc` says `config-charset = SHIFT-JIS`, while `-D` and live stdio use **`UTF-8`** | Runtime codec detection MUST trust `mecab.exe -D` `charset:`, NEVER `dicrc` `config-charset`. Map `SHIFT-JIS`/`sjis` strictly to `cp932`. |
| Persistent stdio framing: zero 4 KiB CRT buffering hangs; blank line -> `EOS\r\n`; literal `EOS` -> `EOS\t名詞,...` + `EOS\r\n`; 30 KB line with `-b 65536` -> 4,000 token rows + `EOS` | Use buffered/chunked stdout reads (never unbuffered `FileIO.readline()`), bare `line.rstrip(b"\r\n") == b"EOS"` framing, chunked plain runs in `formatter.py`, and raised line/token/frame caps for 30–32 KB worst case. |
| Warm latency `p50 = 0.513 ms`, `p95 = 0.755 ms`; cold start `~33.19 ms` | Cache-first sync hit (`0 ms`) + non-blocking async miss (`MecabRuntime`) + Tier-1 queued-only cancel (let active ~0.5 ms frame complete and discard stale result rather than killing the warm worker). |
| Live `fugashi` (`UnidicFeatures26`, `食べた美しかった`): `col[6]` = `lForm` (`タベル`/`ウツクシイ`, uninflected lemma!), `col[17]` = `kana` (`タベ`/`ウツクシカッ`, inflected!), `col[9]` = `pron` (`タベ`/`ウツクシカッ`) | Extract inflected `kana` (named `.kana` attribute or UniDic-26 `col[17]` / UniDic-29 `col[20]`, fallback `pron` `col[9]`) with quote-aware CSV parsing; NEVER read `col[6]` (`lForm`) for furigana. IPADic (`9` cols) extracts `col[7]` (`yomi`). |

---

## User Review Required

> [!IMPORTANT]
> **Explicit Non-Sandbox Disclosure & Tier-1 Cancel Divergence (`DEC-26`):**
> 1. Windows Job Object supervision (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`) provides **process lifecycle containment only — it is not a security sandbox**. This disclosure will appear verbatim in the Options UI (`MeCab Furigana (Render-Only)`), `docs/project/DECISIONS.md` (`DEC-26`), and `docs/specs/TECHNICAL_SPEC.md`.
> 2. **Intentional `DEC-26` S3 Divergence from `DEC-25` (ATLAS):** Unlike ATLAS (`atlas_supervisor.py`, where requests take seconds and justify Tier-2 worker kills on navigation), warm `mecab.exe` frames take `~0.5 ms`. Therefore `MecabSupervisor` uses **Tier-1 queued-only cancellation**: cancelling a queued job skips it without killing the worker, while a frame already written to stdin is allowed to complete naturally and its stale result is discarded via generation gating. Worker eviction occurs strictly on timeout (`~2.0 s` warm / `~5.0 s` cold), EOF, oversize limit breach, protocol/decode error, explicit stop (toggle OFF / draft path edit / consent revoke / target change), `120 s` idle timer, or `shutdown()`.

> [!NOTE]
> **Handoff Boundary & CI Suite-Count Locks:** **Phase 1 (Smart Agent)** delivers all core and GUI implementation files cleanly without modifying tests, CI workflows, or docs; **Phase 2 (Testing & Chores Handoff)** owns `tests/test_mecab_ruby_headless_contract.py` (36th suite), updating the pinned `35 -> 36` suite-count assertions in `tests/test_pa04_headless_contract.py:491` and `tests/test_pa05b_headless_contract.py:770`, `.github/workflows/ci-headless.yml`, documentation (`DECISIONS.md`, `TECHNICAL_SPEC.md`, `FEATURES.md`, `ARCHITECTURE.md`), `tools/generate_symbol_index.py`, and the local Windows 11 live `MeCab` + `fugashi` + 125% DPI Light/Dark QA gate.

---

## Architecture & Dataflow

```mermaid
flowchart LR
    subgraph UI["UI Thread (Tk — Zero Sync Subprocess/Import I/O)"]
        BD["BottomDockMixin\n(Raw Text tab + MeCab toggle)\n[Visible-Only Dispatch]"]
        DV["DualViewController\n(Dialogue Source + All Script pool)\n[Slot-Keyed win_id + uid Guard]"]
        OPT["OptionsSettingsModal\n(MTL & XUAT -> MeCab Furigana)\n[Transactional Save + Gated Test]"]
        RC["ui/ruby_view.py\nRubyCanvasView (tk.Canvas)"]
        RL["ui/ruby_layout.py\nPure Layout & Hit-Test Math"]
        TX["tk.Text\n(txt_raw_text / source_text / pool cards)"]
    end

    subgraph RT["App-Owned core/mecab/runtime.py"]
        MR["MecabRuntime\n• Live S1 Consent\n• Bounded LRU Cache (512)\n  keyed by (text, eff_dic, charset, target)\n• Visible-Surface Async Queue\n• Deduplicated Error State"]
    end

    subgraph FMT["core/mecab/formatter.py"]
        SP["Tag / Empty [rub:] / Explicit EOL /\nWhitespace / CP932 Chunker"]
        PAR["Quote-Aware Feature Parser\n+ Surface-Parity & Symmetric Okurigana\n+ Hiragana / Katakana / Hepburn Romaji / Wakati"]
    end

    subgraph BE["Backends (Off UI Thread)"]
        SUP["core/mecab/supervisor.py\nMecabSupervisor (Win32 Job Object)\nBuffered Stdout · Continuous Stderr Drain\nTier-1 Queued Cancel · 120s Idle Timer"]
        PYB["core/mecab/python_backend.py\nLock-Serialized Cached fugashi / MeCab\n(UniDic-26 col[17] / 29 col[20] / pron col[9] / IPADic col[7])"]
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
| **Phase 2B — Docs & Symbol Index** | **Chores / Docs Agent** | Add `DEC-26` (including explicit Tier-1 queued-only cancel divergence & non-sandbox disclosure) to `docs/project/DECISIONS.md`; update `docs/specs/TECHNICAL_SPEC.md`, `docs/project/FEATURES.md`, `docs/architecture/ARCHITECTURE.md`; run `tools/generate_symbol_index.py` + `--check`; verify `PROJECT_STATE.md <= 15,360` B. |
| **Phase 2C — Live Windows 11 QA Gate** | **Local Windows QA** | Verify live `D:\Reference\Misora-Reference\T++\3rdParty\MeCab` (`mecab.exe` + `dic\ipadic`, both explicit `-d` and `mecabrc` discovery) and live `fugashi` (inflected verbs e.g. `食べた美しかった`), `0` orphan processes after toggle OFF / draft path edit / teardown, `weakref.ref(app)() is None`, 100% & 125% DPI Light/Dark screenshots (`Dialogue + Dual`, `Raw Text`, `All Script + Dual`, `Options -> MeCab`), and archive walkthrough + screenshots in `D:\Reference\Misora-Reference\`. |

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
  - Returns `""` if `exe_path` is empty/non-string.
  - Uses `os.path.normcase(os.path.normpath(...))` **without** resolving symlinks (`Path.resolve()` forbidden so S2 reparse checks remain authoritative). Returns `f"{norm_exe}|{norm_dic}"`.
- `@dataclass class MecabConfig`:
  - `backend: str = "auto"`
  - `exe_path: str = ""`
  - `dic_dir: str = ""`
  - `trusted: bool = False`
  - `trusted_identity: str = ""`
  - `render_style: str = "ruby"`
  - `reading_target: str = "hiragana"`
  - Property `current_identity -> str` and `is_exe_trusted -> bool` (`bool(self.trusted and self.current_identity and self.trusted_identity == self.current_identity)`).
  - **Total `from_dict(data: Any) -> MecabConfig`:** NEVER raises on `None`, non-`dict`, wrong field types (e.g., `int`/`list`/`bool` where `str` expected, non-`bool` for `trusted`), missing keys, or unknown enums — coerces safely to fail-closed defaults and clears `trusted` whenever `trusted_identity != current_identity` or `exe_path` is empty.
  - `to_dict()` emits additive top-level `"mecab"` JSON payload for `misora_config.json`, completely isolated from `"mtl"`.
- Frozen result models:
  - `MecabToken(surface: str, reading: str = "", has_ruby: bool = False, is_protected: bool = False, is_newline: bool = False)`
  - `MecabResult(tokens: Tuple[MecabToken, ...], inline_text: str, clean_text: str, backend_used: str, reading_target: str, error: Optional[str] = None)`

#### [NEW] [formatter.py](file:///d:/Misora-Editor/core/mecab/formatter.py)
- **Single-Pass Tag, Empty `[rub:]`, Explicit EOL & Whitespace Splitter (`split_protected_spans`):**
  - Uses a dedicated compiled regex combining empty-tolerant `\[rub:[^\]]*\](?:.*?)\[/rub\]` (fixing `TagMasker.TOKEN_REGEX`'s `[^\]]+` omission of empty `[rub:]...[/rub]`) with all `core/ngui_tags.py` tag/placeholder patterns (`{playername}`, `{\d+}`, `[size=...]`, `[/size]`, `<size=...>`, `</size>`, hex colors/gradients, `[c]`, `[/c]`, `[b]/[i]/[u]/[s]/[sub]/[sup]`, `[-]`, `[/]`, `[url=...]`, `[/url]`, literal `\\n`), **never** calling `TagMasker.mask()` and **never** sending `__M_<n>__` into MeCab.
  - **Explicit EOL splitting (`\r\n|\r|\n`, NEVER `str.splitlines()`):** Applied to the entire input *including* multiline `[rub:...]...[/rub]` spans so every physical line break becomes its own `MecabToken(surface=eol, is_newline=True)` and no protected/plain token ever embeds raw `\r` or `\n`.
  - **Verbatim Horizontal Whitespace & Control Passthrough:** Plain spans are sub-split around `\x00` and MeCab-stripped horizontal whitespace (`[ \t\u00a0\u200b\u3000]+` or any ASCII/Unicode whitespace that MeCab strips) so those characters pass through verbatim as plain `MecabToken`s without entering IPC.
  - **CP932 Non-Encodable Passthrough:** When active runtime charset is `"cp932"`, plain sub-runs are further sub-split around characters failing `.encode("cp932", errors="strict")`, passing emoji/unmappable characters through verbatim while tokenizing encodable runs cleanly.
  - **Oversized Plain Run Chunking (`MAX_CHUNK_BYTES = 16384`):** Any single plain sub-run whose encoded byte length exceeds `16384` bytes (well inside `MAX_INPUT_BYTES = 32768` and `-b 65536`) is chunked deterministically at sentence punctuation (`。`, `！`, `？`, `、`, `.`, `,`) or character boundaries before calling `tokenize_line()`.
- **Quote-Aware Feature Parsing & UniDic/IPADic Column Mapping (`parse_feature_csv`, `extract_reading_from_features`):**
  - Parses raw MeCab CSV feature strings via `next(csv.reader([feature_str]))` (quote-aware, handling quoted commas in dictionary entries).
  - Reading extraction priority:
    1. If a backend provides an explicit pre-extracted reading string (e.g., `fugashi`'s named `getattr(node.feature, "kana", None)`), use it if non-empty and not `"*"`.
    2. **IPADic (`len(cols) <= 10` and `len(cols) >= 8`):** `cols[7]` (`yomi`).
    3. **UniDic-26 (`len(cols) == 26`):** `cols[17]` (inflected `kana`), fallback `cols[9]` (`pron`).
    4. **UniDic-29 (`len(cols) == 29`):** `cols[20]` (inflected `kana`), fallback `cols[9]` (`pron`).
    5. **UniDic-17 (`len(cols) == 17` or other `len(cols) >= 10`):** `cols[9]` (`pron` — NEVER `cols[6]`, which is uninflected `lForm`!).
- **Strict Surface-Text Parity (`align_surface_tokens`):**
  - Sequentially aligns every returned `(surface, reading)` against the exact plain chunk sent; emits any backend-dropped whitespace verbatim; fails closed on any non-whitespace mismatch by emitting the chunk verbatim. Guarantees `"".join(t.surface for t in result.tokens) == original_text` unconditionally.
- **Kanji Filtering & Symmetric Okurigana Stem Stripping (`split_okurigana_token`):**
  - Kanji regex covers BMP CJK (`\u4e00-\u9fff`, `\u3400-\u4dbf`, `\uf900-\ufaff`) **and** SMP CJK Extensions B–G / Compatibility Ideographs Supplement (`\U00020000-\U0002fa1f`), plus `々`/`〆`/`ヶ` inside kanji-containing tokens.
  - Pure Hiragana, pure Katakana, ASCII, digits, whitespace, and punctuation -> `has_ruby=False, reading=""`.
  - **Symmetric kana normalization:** Convert both reading kana and surface kana (including half-width katakana via NFKC/kana table) to Hiragana before comparing prefix/suffix characters so mixed Katakana+Kanji or Hiragana+Kanji tokens strip matching leading prefixes (`お届け` -> `お` + `届[とど]` + `け`) and trailing okurigana (`新しい` -> `新[あたら]` + `しい`, `食べた` -> `食[た]` + `べ` + `た`, `美しかった` -> `美[うつく]` + `しかっ` + `た`), preserving >= 1 stem char and >= 1 reading char (conservative: medial kana inside a kanji stem stays intact with full reading).
- **4 Reading Targets (`convert_reading`, `format_inline_tokens`):**
  - `"hiragana"`: Katakana -> Hiragana.
  - `"katakana"`: Hiragana -> Katakana.
  - `"romaji"`: Clean-room MIT Hepburn romanizer with explicit edge cases:
    - Monographs & yoon digraphs (`きゃ`->`kya`, `しゃ`->`sha`, `ちゃ`->`cha`, `じょ`->`jo`, `ふぁ`->`fa`, `てぃ`->`ti`, `ゔぁ`->`va`).
    - *Sokuon* `っ`/`ッ`: before `ch`-onset (`ちゃ`/`ち`/`ちゅ`/`ちょ`) emits `t` (`まっちゃ` -> `matcha`, `こっち` -> `kotchi`); before any other consonant doubles that consonant (`きって` -> `kitte`, `ざっし` -> `zasshi`); trailing or pre-vowel/isolated `っ`/`ッ` emits `'` (glottal stop, e.g., `あっ` -> `a'`, never crashes or leaks raw `っ`).
    - Prolonged sound mark `ー`: repeats immediately preceding vowel (`a`/`i`/`u`/`e`/`o`), or emits `-` if no preceding vowel exists.
    - Syllabic `ん`/`ン`: emits `n'` before vowels (`a/i/u/e/o`) or `y`, else `n`.
  - `"wakati"`: Word-spacing mode; `has_ruby=False` on all tokens; `inline_text` joins tokenized morphemes within plain runs with single spaces while preserving NGUI tags and `\r\n|\r|\n` verbatim.
  - For `"hiragana"`/`"katakana"`/`"romaji"`, `format_inline_tokens()` emits `f"{tok.surface}({tok.reading})"` when `tok.has_ruby and tok.reading`, else `tok.surface`.

#### [NEW] [supervisor.py](file:///d:/Misora-Editor/core/mecab/supervisor.py)
Self-contained Win32 supervised process host strictly following `DEC-26` S1/S2/S3 (zero imports from or edits to `core/mtl_plugins/atlas_supervisor.py`):
- **Constants (Sized for Verified 30–32 KB Worst Case):**
  - `DEFAULT_IDLE_TIMEOUT_SEC = 120.0`
  - `DEFAULT_WARM_TIMEOUT_SEC = 2.0`, `DEFAULT_COLD_TIMEOUT_SEC = 5.0`
  - `MECAB_BUFFER_SIZE = 65536`
  - `MAX_INPUT_BYTES = 32768`
  - `MAX_LINE_BYTES = 65536`
  - `MAX_TOKENS_PER_LINE = 16384`
  - `MAX_FRAME_BYTES = 2 * 1024 * 1024` (2 MiB)
  - `MAX_STDERR_BYTES = 16384`
- **S2 Pre-Normalization Path & PE Validation:**
  - `validate_no_reparse_points(raw_path: str | Path, label: str) -> Path`: validates the **raw** path and every raw ancestor component (BEFORE any `os.path.normpath` collapse!) rejecting relative paths, `..` traversal components, `is_symlink()`, and `FILE_ATTRIBUTE_REPARSE_POINT`.
  - `inspect_pe_binary(path: Path, *, expect_dll: bool, require_cui: bool) -> int`: parses `MZ` -> `e_lfanew` -> `PE\0\0`, accepts x86 (`0x014C` / `0x010B`) and x64 (`0x8664` / `0x020B`), checks `IMAGE_FILE_DLL` and optional CUI (`3`) subsystem, returns `machine`.
  - `validate_mecab_paths(exe_path: str, dic_dir: str = "") -> Tuple[Path, Optional[Path], str]`:
    - Validates raw `exe_path` (non-reparse file, PE CUI non-DLL).
    - If adjacent `exe_path.parent / "libmecab.dll"` exists, validates raw path non-reparse, `IMAGE_FILE_DLL`, matching `machine`, **without** requiring CUI (Spike finding #1).
    - If `dic_dir` non-empty: validates raw `dic_dir` (non-reparse dir) + `dic_dir / "sys.dic"` (non-reparse file); sets `rc_arg = "NUL"`.
    - If `dic_dir` empty: checks `exe_path.parent / "mecabrc"` first, then `exe_path.parent.parent / "etc" / "mecabrc"`; validates the discovered `mecabrc` as non-reparse (`validate_no_reparse_points`); fails closed if neither exists.
- **S3 Native Win32 Launcher (`_spawn_win32_mecab_process`):**
  - `CreatePipe` x3 (only child ends `HANDLE_FLAG_INHERIT`), `CreateJobObjectW` + `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, `STARTUPINFOEXW` (`HANDLE_LIST` + atomic `PROC_THREAD_ATTRIBUTE_JOB_LIST`), `CreateProcessW(..., EXTENDED_STARTUPINFO_PRESENT | CREATE_SUSPENDED | CREATE_NO_WINDOW | CREATE_UNICODE_ENVIRONMENT, ...)`, `lpCurrentDirectory = str(exe_path.parent)`, minimal env `f"SystemRoot={sys_root}\0\0"`, verify `IsProcessInJob` before `ResumeThread`, leak-free handle/FD/stream unwind on startup errors, single handle ownership via `msvcrt.open_osfhandle`.
  - **Pipe Buffering & Continuous Stderr Drain:**
    - `stdin_file = os.fdopen(fd_in, "wb", buffering=0)` (unbuffered writes so every line flushes immediately).
    - `stdout_file = os.fdopen(fd_out, "rb", buffering=16384)` (buffered reads in the stdout reader thread, avoiding 1-syscall-per-byte `FileIO.readline()` overhead and preserving the ~0.5 ms warm frame budget!).
    - `stderr_file = os.fdopen(fd_err, "rb", buffering=0)` drained continuously in its reader thread until EOF even after the 16 KiB ring buffer fills (evicting oldest chunks from the deque so the child never deadlocks on a full pipe buffer).
- **Empirical `-D` Probe & Dictionary Reparse Gate (`probe_dictionary_metadata`):**
  - Fixed argv `[str(exe_p), "-r", rc_arg, *(["-d", str(dic_p)] if dic_p else []), "-D"]` under the same Win32 Job Object launcher.
  - Accepts exit code **`0` or `1`** when stdout contains a valid `charset:` line (Spike Trap #1).
  - Maps `charset:` strictly: `utf-8`/`utf8` -> `"utf-8"`, `shift-jis`/`shift_jis`/`sjis`/`cp932`/`ms932` -> `"cp932"`, `euc-jp`/`eucjp` -> `"euc-jp"` (never trusts `dicrc` `config-charset`, Spike Trap #2).
  - Parses `filename:` from `-D` stdout (the effective dictionary file loaded by MeCab) and validates it with `validate_no_reparse_points()` (rejecting symlink/junction redirects inside `mecabrc`!). Returns `MecabProbeMetadata(charset, effective_dic_file)`.
- **Persistent Worker (`MecabSupervisor`) & Tier-1 Queued-Only Cancellation:**
  - Fixed argv `[str(exe_p), "-r", rc_arg, *(["-d", str(dic_p)] if dic_p else []), "-b", "65536"]`.
  - `tokenize_line()` explicitly rejects any line containing `\r`, `\n`, or `\x00` OR exceeding `MAX_INPUT_BYTES` before writing to stdin.
  - Per-generation stdout reader thread collects `(surface, feature_tuple)` rows until bare `line.rstrip(b"\r\n") == b"EOS"` (never matching `"EOS\t..."`), enforcing `MAX_LINE_BYTES`, `MAX_TOKENS_PER_LINE`, and `MAX_FRAME_BYTES`.
  - **Tier-1 Queued-Only Cancellation (Intentional `DEC-26` S3 Divergence from ATLAS):**
    - Waiters waiting in `self._waiters` check `cancel_event.is_set()` and unlink themselves without touching the active worker (`RequestCancelledError`).
    - Once a line is written to stdin, the supervisor does **not** kill the worker on `cancel_event`; it lets the ~0.5 ms frame complete cleanly so the warm worker stays synchronized and avoids ~33 ms respawn churn during rapid box navigation (caller discards stale result by generation).
    - Evicts/kills the worker strictly on: wall-clock timeout (`~2.0 s` warm / `~5.0 s` cold), EOF, oversize breach, protocol/decode error, `stop_worker()`, `120 s` idle timer, or `shutdown()`.
  - Guarded **120 s** idle-shutdown timer tagged by `(generation, idle_seq)`.
  - Injectable `spawner` and `prober` callables for cross-platform headless unit tests.

#### [NEW] [python_backend.py](file:///d:/Misora-Editor/core/mecab/python_backend.py)
- Optional in-process 64-bit Python fallback (`fugashi` preferred, then `MeCab`), zero `requirements.txt` additions.
- **Thread-Safe Serialization:** Holds a `threading.RLock` (`self._lock`) protecting BOTH lazy tagger initialization AND every `tokenize_line()` call (since the underlying C++ `MeCab::Tagger` is not thread-safe across concurrent async render and Options `[ Test ]` threads).
- `tokenize_line(line: str)` rejects raw `\r`, `\n`, or `\x00` fail-closed.
- `detect_python_backend() -> Tuple[bool, str]` uses `importlib.util.find_spec` without constructing a tagger for cheap Options UI status display.
- For `fugashi`: returns `(node.surface, reading_or_none, feature_tuple)` extracting named `getattr(node.feature, "kana", None)` (inflected reading on UniDic-26/29) plus quote-aware CSV fallback for `GenericTagger` / `MeCab` (`mecab-python3`).

#### [NEW] [runtime.py](file:///d:/Misora-Editor/core/mecab/runtime.py)
App-owned `MecabRuntime`:
- Owns committed `MecabConfig`, authoritative live S1 consent (`_exe_trusted`, `_exe_trusted_identity`), `MecabSupervisor`, `PythonMecabBackend`, bounded LRU cache (`OrderedDict`, `maxsize=512`), and deduplicated error tracker (`_last_error_key`).
- **Cache Key Identity:** Keyed by `(text, backend_mode, effective_dic_identity, probed_charset, reading_target)` — incorporating the `-D`-probed effective dictionary path and runtime charset so editing `mecabrc` or switching dictionaries never serves stale cache entries.
- **Backend Dispatch Decision Table (`_resolve_backend`):**

| Configured `backend` | `exe_path` set & S1-trusted | Python (`fugashi`/`MeCab`) installed | Runtime Behavior |
|---|---|---|---|
| `"auto"` | Yes | Any | Supervised `mecab.exe` (fail closed with deduplicated error if worker errors) |
| `"auto"` | No | Yes | Lock-serialized cached in-process Python (`fugashi` / `MeCab`) |
| `"auto"` | No | No | Render-only passthrough + deduplicated status hint |
| `"mecab_exe"` | Yes | Any | Supervised `mecab.exe` (strict) |
| `"mecab_exe"` | No | Any | Fail closed (passthrough + consent/config error; **never** falls back to Python) |
| `"python"` | Any | Yes | Lock-serialized cached in-process Python (no S1 exe consent needed) |
| `"python"` | Any | No | Fail closed (passthrough + `"fugashi/MeCab not installed"` error) |

- **Live S1 Consent & Lifecycle:**
  - `sync_from_config(cfg: MecabConfig)`: updates live consent/identity under lock; immediately calls `supervisor.stop_worker(...)` if consent revoked, identity changed, or backend switched to `"python"`; clears LRU cache and resets deduplicated error state when effective tokenization parameters change.
  - `stop_worker(reason="")`: stops any running `mecab.exe` worker process **without** mutating committed S1 consent (used by MeCab toggle OFF and Options draft path edit!).
  - `shutdown()`: sets shutdown flag, cancels queued async jobs, shuts down `MecabSupervisor` and `PythonMecabBackend`, clears LRU cache.
- **Cache-First Sync + Visible-Only Non-Blocking Async Dispatch:**
  - `get_cached(text: str, *, reading_target: Optional[str] = None) -> Optional[MecabResult]`: O(1) UI-thread cache hit.
  - `request_async(slot_key: str, text: str, generation: int, on_complete: Callable[[int, str, MecabResult], None]) -> None`:
    - Stores latest pending request per `slot_key` (`"raw_text"`, `"dual_source"`, or physical All Script pool slot `f"as_slot:{win_id}"`), overwriting any superseded queued job for that same slot (Tier-1 queued cancel) and waking the single lazily-spawned daemon worker thread.
    - Posts `(slot_key, generation, text, MecabResult)` to a `queue.Queue`; host runs on-demand `app.after(15, app._poll_mecab_queue)` ONLY while `has_pending_work()` is True (**zero idle background pollers**).
  - `test_configuration(cancel_event: Optional[threading.Event] = None) -> Tuple[bool, str]`: Save-gated diagnostic probe running `"新しい物語が始まる"` + `"食べた"` against the committed runtime config and returning `(ok, summary_with_backend_charset_ms_and_sample)`.

#### [NEW] [__init__.py](file:///d:/Misora-Editor/core/mecab/__init__.py)
Clean re-exports of `BACKEND_MODES`, `RENDER_STYLES`, `READING_TARGETS`, `MecabConfig`, `MecabToken`, `MecabResult`, `MecabRuntime`, `canonical_mecab_identity`.

---

### 2. Raw Text Snapshot Compatibility Seam

#### [MODIFY] [raw_text_snapshot.py](file:///d:/Misora-Editor/core/raw_text_snapshot.py)
- Preserve `transform_raw_text(text, context=None, transform="Original") -> str`, `_TRANSFORMS["MeCab"]` override precedence, and module-scope `import importlib` (`tests/test_pa02a_headless_contract.py:234`).
- Update `_mecab_transform(text, context)`:
  - **Strict No UI-Thread Sync Fallback:** If `"mecab_runtime"` is present in `context`:
    - Query `cached = runtime.get_cached(text)` if `runtime is not None`.
    - Return `cached.inline_text` on cache hit, or return `text` immediately on cache miss (**NEVER** fall through to synchronous `importlib.import_module("MeCab")`!).
  - Only when `"mecab_runtime"` is **absent** from `context` (standalone callers & `test_pa02a_headless_contract.py:234`), execute the existing safe `importlib.import_module("MeCab")` fallback returning `text` on `ImportError` / exception.

---

### 3. True Above-Kanji Ruby Layout & Canvas Widget (`ui/ruby_layout.py`, `ui/ruby_view.py`)

Zero module-scope `import misora`. Zero `window_create` / per-token child widgets.

#### [NEW] [ruby_layout.py](file:///d:/Misora-Editor/ui/ruby_layout.py)
Pure Python (zero `tkinter` import) for 100% headless unit testability:
- `RubyLayoutMetrics`, `PositionedToken`, `RubyLayoutResult` frozen dataclasses.
- `compute_ruby_layout(tokens, max_width, measure_base, measure_ruby, metrics) -> RubyLayoutResult`:
  - Uniform line pitch (`ruby_linespace + ruby_gap + base_linespace` when any token has ruby, else `base_linespace`).
  - Centers base and ruby horizontally inside `cell_w = max(base_w, ruby_w)`.
  - Clean token-boundary wrapping; single oversized token placed on its own line without infinite loops; preserves consecutive explicit `\n` blank lines.
- `hit_test_token(layout, x, y) -> Optional[int]`: exact bbox hit test + same-line nearest-token fallback for smooth drag selection.
- `extract_selected_surface(layout, start_idx, end_idx) -> str`: contiguous clean Japanese surface text (preserving `\n`, zero ruby leakage).
- `extract_selected_inline(layout, start_idx, end_idx) -> str`: contiguous `漢字(かんじ)` inline furigana format.

#### [NEW] [ruby_view.py](file:///d:/Misora-Editor/ui/ruby_view.py)
Thin `tk.Frame` wrapping one `tk.Canvas` + vertical `ttk.Scrollbar`:
- Pure `tkfont.Font.measure()` / `Font.metrics()` (ruby size `max(7, round(base_size * 0.58))`, zero manual `×1.25` DPI scaling).
- WCAG AA >= 4.5 `ruby_fg` via `ui.theme_utils._ensure_wcag_fg()`.
- Debounced `<Configure>` relayout (`25 ms`), scoped local `<MouseWheel>` strictly on `self.canvas` (never `bind_all`).
- Token-box range selection (`<Button-1>`, `<B1-Motion>`, `<Shift-Button-1>`, `Ctrl+A`), clean JP `Ctrl+C` via `app.safe_clipboard_set`, right-click context menu (`Copy Selected`, `Copy Clean JP`, `Copy Token`, `Copy Inline Furigana`).
- Deterministic `destroy()` releasing `_resize_after_id`, context menu, canvas bindings, `_base_font`, `_ruby_font`, and host callbacks (`weakref.ref(app)() is None`).

---

### 4. Bottom Dock & Dual View Sibling Integration

#### [MODIFY] [bottom_dock.py](file:///d:/Misora-Editor/ui/mixins/bottom_dock.py)
- Preserve `self.txt_raw_text`, `self.btn_raw_text_mecab` (`text="MeCab"`), `self.cmb_raw_text_transform = self.btn_raw_text_mecab`, zero `ttk.Combobox(` (`test_pa02b_headless_contract.py:190-192`).
- Store `self._raw_text_scroll = raw_text_scroll` and mount sibling `self.raw_text_ruby_view = RubyCanvasView(self.raw_text_body, ...)` (initially unpacked).
- **Inject `"mecab_runtime": getattr(self, "_mecab_runtime", None)`** into `context` whenever calling `transform_raw_text(...)` so UI thread never hits sync `importlib`.
- **Stop worker on any transition to `"Original"`:** Both `_toggle_raw_text_mecab()` and a write trace / `_on_mecab_transform_changed()` path stop the worker (`runtime.stop_worker(reason="MeCab disabled")`) whenever `var_raw_text_transform` transitions to `"Original"`.
- **Visible-Surface Dispatch Gating:** In `_refresh_raw_text_panel()`:
  - Keep `self.txt_raw_text` permanently alive and populated.
  - Preserve custom `_TRANSFORMS["MeCab"]` overrides verbatim.
  - Check surface visibility: `raw_tab_visible = (getattr(self, "_bottom_tab", "raw") == "raw_text" and not getattr(self, "_bottom_dock_collapsed", False) and not dual_active)`.
  - On cache hit -> render synchronously (`raw_text_ruby_view.set_tokens` in Ruby mode, `txt_raw_text` in Inline/Wakati mode).
  - On cache miss -> render plain text immediately and dispatch `runtime.request_async("raw_text", ...)` **ONLY when `raw_tab_visible` is True** (surface error via deduplicated non-blocking toast/status if `result.error`).
- Re-theme `self.raw_text_ruby_view` in `_update_bottom_tab_styles()`.

#### [MODIFY] [dual_view.py](file:///d:/Misora-Editor/ui/dual_view.py)
- Preserve zero `ttk.Combobox(` / `ttk.Button(` in Dual header (`test_pa02b_headless_contract.py:170-171`), **never introduce `"  ·  "` anywhere in `ui/dual_view.py`** (`test_pa02b_headless_contract.py:211`), and keep `self.source_text` permanently alive & populated (`test_pa02b_live_tk.py`).
- Mount sibling `self.source_ruby_view = RubyCanvasView(self.source_body_row, ...)` (initially unpacked).
- **Inject `"mecab_runtime": getattr(app, "_mecab_runtime", None)`** into `context` in `_format_original()`.
- **Stop worker on `var_raw_text_transform -> "Original"`:** In `_on_transform_changed()`, when `var_raw_text_transform` becomes `"Original"`, call `runtime.stop_worker(reason="MeCab disabled")` immediately.
- **Safe `pack()` Restore Order & Box 0 Isolation (`_set_source_body_mode`):**
  - Never call `self.source_scroll_x.pack(..., before=self.source_text)` when `self.source_text` is unpacked (`TclError` guard!).
  - **Box 0 (`is_box0=True`):** Always unpack `source_ruby_view` and `source_scroll_x`, pack `source_text` (`side="left", fill="both", expand=True`) with `wrap="word"`. (Box 0 never shows `RubyCanvasView` or horizontal scrollbar.)
  - **Ruby mode (`MeCab` ON, not Box 0, `render_style == "ruby"`, `reading_target != "wakati"`, snapshot available, no custom `_TRANSFORMS["MeCab"]`):** Unpack `source_text` and `source_scroll_x`, pack `source_ruby_view` (`fill="both", expand=True`).
  - **Normal / Inline / Wakati dialogue mode:** Unpack `source_ruby_view`; if `source_scroll_x` is not packed, unpack `source_text` first (if packed), pack `source_scroll_x` (`side="bottom", fill="x"`), then pack `source_text` (`side="left", fill="both", expand=True`) with `wrap="none"`.
- **Visible-Surface Dispatch Gating:**
  - `Dialogue + Dual` Source dispatches `runtime.request_async("dual_source", ...)` ONLY when `self.active and not all_script`.
- **`All Script + Dual` Physical Pool-Slot Keying (`populate_pool_card_source`):**
  - Strictly **Inline Parentheses (`tk.Text`)** in v1; zero edits to `ui/mixins/all_script_view.py`.
  - Key async requests by **physical pool slot**: `slot_key = f"as_slot:{card.win_id if card.win_id is not None else id(card)}"` with per-slot monotonic counter `self._as_slot_gens[slot_key] += 1`.
  - Dispatch ONLY when `self.active and all_script` and `MeCab` is ON (and no custom `_TRANSFORMS["MeCab"]`) on cache miss.
  - Async callback writes to `card.txt_source` ONLY if: `not self.destroyed`, `self.active`, `all_script`, `MeCab` still ON, `card.winfo_exists()`, `self._as_slot_gens.get(slot_key) == gen`, `card.bound_box_idx == box_index`, `card.bound_box_uid == expected_uid`, and `getattr(app, "current_doc", None) is expected_doc`.
- Theme `self.source_ruby_view` in `apply_theme()`; destroy and null `self.source_ruby_view` and clear `_as_slot_gens` in `destroy()`.

---

### 5. Options Modal (`ui/dialogs/options_modal.py`)

#### [MODIFY] [options_modal.py](file:///d:/Misora-Editor/ui/dialogs/options_modal.py)
- Keep exact 5 `CATEGORIES` (`test_pa02b_headless_contract.py:322-331`) and **NEVER** include `"Offline Plugins"` (`test_pa02b_headless_contract.py:366`).
- Inside `_build_mtl_xuat(self, parent)` (scrollable canvas + `_bind_scoped_mousewheel`), add one cohesive `ttk.LabelFrame(body, text="MeCab Furigana (Render-Only)", padding=(8, 6))`:
  - **Backend** (`ttk.Combobox`, `state="readonly"`) + inline Python detection badge (`fugashi detected` / `MeCab detected` / `Python backend not installed`).
  - **Render Style** & **Reading Target** (`ttk.Combobox`, `state="readonly"`).
  - **`mecab.exe` Path** (`ttk.Entry` + `[ Browse... ]` with `self.window.lift()` + `[ Clear ]`).
  - **Dictionary Dir (Optional)** (`ttk.Entry` + `[ Browse... ]` with `self.window.lift()` + `[ Clear ]`).
  - **S1 Explicit Opt-In Trust Checkbox:** `"I trust this local mecab.exe & dictionary to run as a supervised background worker (DEC-26)"`.
    - **Draft Path Edit Behavior:** Editing draft `exe_path` or `dic_dir` immediately unchecks the draft trust checkbox (`False`), disables `[ Test ]`, cancels any in-flight `[ Test ]`, and calls `app._mecab_runtime.stop_worker(reason="MeCab draft path edited")` **without** revoking committed `app.mecab_config` consent prior to Save.
  - **Explicit Non-Sandbox Disclosure Label:** `"Note: Windows Job Object supervision provides process lifecycle containment only — it is not a security sandbox."`
  - **Actions & Feedback Row:** `[ Save MeCab Settings ]` (`style="Pink.TButton"`), Save-gated `[ Test ]` (`style="Small.TButton"`, disabled while draft != committed config, while a test is running, or when `backend == "mecab_exe"` and not trusted), and status label (`status_ok` / `status_error` / `fg_muted`).
- **Transactional Save (`_save_mecab_settings`):**
  1. Cancel any in-flight `[ Test ]` and bump `self._mecab_test_seq`.
  2. Build `candidate = MecabConfig(...)` (setting `trusted_identity = candidate.current_identity if candidate.trusted and candidate.current_identity else ""`).
  3. Call `saved = app._save_user_prefs(silent=True, mecab_config_override=candidate)`.
  4. **ONLY if `saved is True`:** commit `app.mecab_config = candidate`, call `app._on_mecab_config_committed()`, update `[ Test ]` button state, and show toast. If `saved is False`, keep prior committed `app.mecab_config` intact and show `status_error` feedback (zero split-brain!).
- **Gated Async `[ Test ]` (`_test_mecab_settings`):**
  - Verifies draft == committed config; disables `[ Test ]`; creates `cancel_event = threading.Event()` & bumps `self._mecab_test_seq`; runs `app._mecab_runtime.test_configuration(cancel_event=cancel_event)` on a daemon thread; polls via `self._mecab_test_after_id`; cancels `cancel_event` and `after_cancel` in `_clear_page()`, `close()`, `_save_mecab_settings()`, and on any draft edit.
- Call `self._bind_scoped_mousewheel(canvas, body)` *after* building the MeCab section; clean up all MeCab vars, traces, tooltips, and widget refs in `_clear_page()` and `close()`.

---

### 6. Host Wiring (`misora.py`)

#### [MODIFY] [misora.py](file:///d:/Misora-Editor/misora.py)
- **Initialization (`__init__`, ~line 521):**
  - `self.mecab_config: MecabConfig = MecabConfig()`
  - `self._mecab_runtime: MecabRuntime = MecabRuntime()`
  - `self._mecab_poll_job: Optional[str] = None`
  - `self._mecab_raw_text_gen: int = 0`
  - `self._mecab_last_surfaced_error: Optional[str] = None`
- **Config Persistence (`_load_user_prefs` / `_save_user_prefs`):**
  - Load additive top-level `raw.get("mecab")` via total `MecabConfig.from_dict(...)` and immediately call `self._mecab_runtime.sync_from_config(self.mecab_config)`. (Isolated from `"mtl"`, zero `MTLConfig` changes, zero XUAT cache invalidation.)
  - Extend `_save_user_prefs(self, silent: bool = False, *, mtl_config_override: Optional[MTLConfig] = None, mecab_config_override: Optional[MecabConfig] = None) -> bool` to serialize `"mecab": (mecab_config_override or self.mecab_config).to_dict()` transactionally.
- **On-Demand Async Queue Poller & Deduplicated Error Surfacing:**
  - `_schedule_mecab_poll()` / `_poll_mecab_queue()`: drains completed items on UI thread, invokes callbacks, surfaces deduplicated `result.error` once via non-blocking `self.show_toast(..., is_error=True)` / `self.set_status(..., is_error=True)` (resetting `_mecab_last_surfaced_error = None` on success, config commit, or toggle), and re-schedules `self.after(15, self._poll_mecab_queue)` ONLY while `self._mecab_runtime.has_pending_work()` is True.
- **Committed Config Hook (`_on_mecab_config_committed`):**
  - Resets `_mecab_last_surfaced_error = None`, calls `self._mecab_runtime.sync_from_config(self.mecab_config)`, refreshes `BottomDockMixin._refresh_raw_text_panel()` (which refreshes `DualViewController`), and calls `dual._sync_pool_cards()` if Dual + All Script is active.
- **Teardown (`_teardown_app_resources`, ~line 1188):**
  - Destroy `raw_text_ruby_view` if present and null reference.
  - Add `"_mecab_poll_job"` to the `job_attr` cleanup tuple.
  - Call `mecab_rt.shutdown()` deterministically alongside `self._mtl_plugin_runtime.shutdown()`.

---

## Preserved Invariants & Regression Watchlist

| Existing Contract Test / Lock | Exact Guard in This Plan |
|---|---|
| `tests/test_pa02a_headless_contract.py:234` (`patch("core.raw_text_snapshot.importlib.import_module", side_effect=ImportError)`) | Keep `import importlib` at module scope in `core/raw_text_snapshot.py`; standalone callers without `"mecab_runtime"` still use `importlib.import_module` and return input on `ImportError`; UI callers inject `"mecab_runtime"` so cache misses NEVER invoke sync `importlib`. |
| `tests/test_pa02a_headless_contract.py:567`, `test_pa03`, `test_pa04`, `test_pa05b` (`__version__ = "1.4.15.38"`) | `__init__.py` untouched (`1.4.15.38`). |
| `tests/test_pa02b_headless_contract.py:170,190-192,211` | Zero `ttk.Combobox(` in `ui/dual_view.py` or `ui/mixins/bottom_dock.py`; keep `text="MeCab"` and `self.cmb_raw_text_transform = self.btn_raw_text_mecab`; keep `"  ·  "` out of `ui/dual_view.py`. |
| `tests/test_pa02b_headless_contract.py:322-331,366` | Exact 5 `CATEGORIES` in `OptionsSettingsModal`; never write `"Offline Plugins"` in `options_modal.py`. |
| `tests/test_pa02b_live_tk.py:153-248,589-673` | `txt_raw_text` and `DualViewController.source_text` stay alive & populated; Box 0 never shows `RubyCanvasView` or `source_scroll_x`; safe `pack()` restore avoids `pack(before=unpacked)`. |
| `tests/test_mod_10_ui_mixins_all_script_view_extract.py` (`55` callables) | `ui/mixins/all_script_view.py` is **untouched**; `All Script + Dual` stays Inline Parentheses keyed by `card.win_id` + `bound_box_uid` inside `DualViewController`. |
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
   - `MecabConfig`: total `from_dict()` on malformed/non-dict/wrong-type inputs, `canonical_mecab_identity` (non-resolving), live S1 consent fail-closed checks, transactional save failure preserving committed config.
   - `formatter.py`: NGUI tags + empty `[rub:]...[/rub]` + multiline `[rub:...\n...]` + explicit `\r\n|\r|\n` splitting (zero `__M_<n>__` sent to backend), verbatim horizontal whitespace & `\x00` passthrough, strict surface-text parity, CP932 non-encodable passthrough, oversized plain-run chunking (>16 KB), quote-aware CSV parsing, UniDic-26 `col[17]` / UniDic-29 `col[20]` / `pron` `col[9]` (never `col[6]` `lForm`!) & IPADic `col[7]`, symmetric kana okurigana (`新しい`, `食べた`, `美しかった`, `お届け`) + SMP CJK `U+20000–U+2FA1F`, Kanji-only suppression, and all 4 targets (including Hepburn `まっちゃ` -> `matcha`, trailing `あっ` -> `a'`, `ー`, `ん` before vowel/y).
   - `supervisor.py`: pre-normalization raw reparse validation, `bin/mecabrc` + `etc/mecabrc` fallback discovery, `-D` `filename:` reparse validation, `-D` exit `0`/`1`, strict `cp932` mapping for `SHIFT-JIS`/`sjis`, buffered stdout & continuous stderr drain past 16 KiB, `tokenize_line()` rejecting `\r`/`\n`/`\x00`, Tier-1 queued cancel preserving warm worker + in-flight frame completion, timeout/EOF/oversize eviction, 120 s idle timer race guard, and **real Windows Job Object grandchild kill test** (`@unittest.skipUnless(sys.platform == "win32", ...)`).
   - `python_backend.py` & `runtime.py`: lock-serialized concurrent `tokenize_line()`, cache key including effective dic + probed charset, UI-thread cache miss returning original text immediately without sync `importlib`, visible-surface gating, pool-slot (`win_id` + `bound_box_uid`) stale-discard, deduplicated error state, `stop_worker()` on `"Original"` & draft path edit without revoking committed consent, and deterministic `shutdown()`.
   - `ui/ruby_layout.py`: pure headless layout math, centering, wrapping, oversized token guard, blank lines, `hit_test_token`, `extract_selected_surface`, `extract_selected_inline`.
   - Governance & architecture locks: zero module-scope `import misora`, `atlas_supervisor.py` untouched, `__version__ = "1.4.15.38"`, `DEC-26` + `"not a security sandbox"` + Tier-1 cancel note in `DECISIONS.md` and `TECHNICAL_SPEC.md`, exact 36 CI suites in `.github/workflows/ci-headless.yml`.
2. Run all 36 headless suites + zero-`.pyc` check + N-4 symbol index parity:
```powershell
py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py
py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py --check
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_mecab_ruby_headless_contract tests.test_pa02a_headless_contract tests.test_pa02b_headless_contract tests.test_pa04_headless_contract tests.test_pa05b_headless_contract tests.test_mod_10_ui_mixins_all_script_view_extract tests.test_mod_12_ui_mixins_mtl_drawer_extract
```

### Phase 2C — Manual & Live Windows 11 Verification (Handoff Scope)
1. **Live Supervised `mecab.exe` QA (`D:\Reference\Misora-Reference\T++\3rdParty\MeCab`):**
   - Test both explicit `bin\mecab.exe` + `dic\ipadic` AND blank `dic_dir` (`bin\mecabrc` / `etc\mecabrc` discovery).
   - Verify `[ Test ]` is disabled while unsaved/untrusted/in-flight, draft path edit clears draft trust & stops running worker without revoking committed consent if modal is cancelled, and after S1 trust + `[ Save MeCab Settings ]`, `[ Test ]` reports UTF-8 IPADic with warm latency `< 2 ms`.
   - Verify True Above-Kanji Ruby in Bottom Dock `Raw Text` and `Dialogue + Dual`, Box 0 clean restore (no RubyCanvas / no `source_scroll_x`), clean JP `Ctrl+C` + right-click context menu, smooth 60 FPS `All Script + Dual` Inline Parentheses, `0` orphan `mecab.exe` processes on toggle OFF / teardown, and `weakref.ref(app)() is None`.
2. **Live Python Fallback (`fugashi`) QA:**
   - Switch Backend to `Python (fugashi / MeCab)`, save, click `[ Test ]`, and verify inflected UniDic readings (`食べた` -> `食(た)べた`, `美しかった` -> `美(うつく)しかった`) across all 4 targets.
3. **100% & 125% DPI Light/Dark Visual QA:**
   - Capture Light/Dark 125% DPI screenshots of `Dialogue + Dual` (Ruby), Bottom Dock `Raw Text` (Ruby), `All Script + Dual` (Inline), and `Options -> MTL & XUAT Settings -> MeCab Furigana`; archive walkthrough + screenshots in `D:\Reference\Misora-Reference\`.
