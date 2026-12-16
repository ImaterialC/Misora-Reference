# Issue #46 Implementation Plan — MeCab Render-Only Furigana (True Above-Kanji Ruby), Dual-Backend Tokenizer & DEC-26 (Rev 3 — Final Pre-Code Lock)

**Target Baseline:** `ImaterialC/Misora-Editor` · branch `feat/mecab-render-ruby-dec26` (from `main@6ec841c8f1d608d8714837f04f17455fa95794d1`)  
**Authoritative Governance:** Issue #46 Stage 1 Synthesis (`#issuecomment-7761850776`), Stage 1.5 Spike + `DEC-26` Contract Lock (`#issuecomment-7762801798`, `PROJECT-LEAD-GO`), Rev 2 Temper Review (`43e508b`), and Rev 3 P0/P1 Pre-Code Closure  
**Internal Version Pin:** `__version__ = "1.4.15.38"` (**unchanged**)  
**Frozen / Out of Scope:** `PA-05b2` (Custom Offline CLI), `PA-05c` (Tier-2 backup writes/Restore), `PA-06` (4-scope Find & Replace), `Q-18` (Game-style Dialogue Preview Ruby), `core/mtl_plugins/atlas_supervisor.py` (untouched), `AllScriptViewMixin` (`55`-callable lock), `MtlDrawerMixin` (`26`-callable lock), legacy PNGs (`DEC-04`), third-party binaries/dictionaries (`mecab.exe`, `libmecab.dll`, `dic/ipadic`), and `requirements.txt` additions.

---

## Goal Description

Upgrade Misora's existing `PA-02a` / `PA-02b` render-only `MeCab` display hook (`core/raw_text_snapshot.py:_mecab_transform`, `ui/mixins/bottom_dock.py:btn_raw_text_mecab`, `ui/dual_view.py`) from a synchronous per-call `-Owakati` stub into a modular, 100% clean-room MIT, **render-only** Japanese furigana & tokenization subsystem governed by **`DEC-26`**:

1. **Dual-Backend Tokenizer (`core/mecab/`):**
   - **Primary:** Supervised persistent `mecab.exe` worker on Windows (native/WoW64, no 32-bit Python needed) enforcing `DEC-26` S1/S2/S3: explicit opt-in consent bound to canonical non-reparse `exe_path|dic_dir` with live `consent_checker` re-verification across every probe/spawn/write boundary, draft-edit spawn hold, native Win32 suspended `CreateProcessW` + `STARTUPINFOEXW` `HANDLE_LIST`/`JOB_LIST` + `IsProcessInJob`, tracked cancellable `-D` probe, Tier-1 queued-only cancel with in-flight frame retention, `120 s` guarded idle timer, and non-blocking leak-free teardown.
   - **Secondary Optional Fallback:** Lock-serialized, cached in-process 64-bit Python (`fugashi` / `MeCab`) when already installed in the user's Python 3.12 environment, routed strictly off the UI thread via `MecabRuntime`.
   - **Formatting & Integrity:** Single-pass tag/newline splitter derived directly from live `core/ngui_tags.py:TagMasker.TOKEN_REGEX` (widening only `[rub:...]`), explicit `\r\n|\r|\n` splitting (including multiline `[rub:...]`), verbatim horizontal/Unicode whitespace & control passthrough, non-CP932 passthrough, strict surface-text concatenation parity, index-tracked symmetric kana normalization for conservative okurigana stem stripping (including SMP CJK Ext B–F `U+20000–U+2FA1F`), Kanji-only ruby suppression, and all 4 reading targets (`Hiragana`, `Katakana`, `Romaji`, `Wakati`).
2. **True Above-Kanji Ruby (`ui/ruby_layout.py`, `ui/ruby_view.py`) & UI Integration:**
   - Single lightweight `tk.Canvas` renderer (`RubyCanvasView`, initialized with `width=1, height=1`) backed by pure, zero-Tk layout/hit-test math (`ui/ruby_layout.py`) using `tkfont.Font.measure()` / `Font.metrics()` (accepting both tuples and Tcl font strings, memoized `apply_theme()`, no `window_create`, no DPI double-scaling, WCAG AA >= 4.5 contrast, smart scoped `<MouseWheel>` that propagates when unscrollable, debounced resize, token-box range selection + clean JP `Ctrl+C` + right-click context menu).
   - Mounted as a sibling widget in `Dialogue + Dual` Source (`ui/dual_view.py`) and Bottom Dock `Raw Text` (`ui/mixins/bottom_dock.py`) via safe `_set_source_body_mode()` / `pack()`/`pack_forget()` while keeping `source_text` and `txt_raw_text` permanently alive and populated.
   - `All Script + Dual` remains strictly **Inline Parentheses (`tk.Text`)** in v1 for `DEC-08` 60 FPS pool stability and zero `AllScriptViewMixin` edits, keyed by physical pool slot (`card.win_id`) + per-slot generation + `bound_box_uid`/doc/visibility checks.
   - Cohesive `MeCab Furigana (Render-Only)` section inside scrollable `Options -> MTL & XUAT Settings` (exact 5 `CATEGORIES` preserved; transactional Save via `mecab_config_override`; draft-edit spawn hold; pure-Python `[ Test ]` worker; additive top-level `"mecab"` config block isolated from `"mtl"`).

---

## Verified Local Windows 11 Spike & Environment Findings

Verified read-only against `D:\Reference\Misora-Reference\T++\3rdParty\MeCab` (`#issuecomment-7762801798`) and live local Python 3.12 (`fugashi` inflected probe):

| Empirical Finding | Implementation Constraint Locked |
|---|---|
| `bin\mecab.exe` is PE32 x86 (`0x014C`) CUI; `bin\libmecab.dll` is PE32 x86 (`0x014C`) DLL with **GUI** subsystem header | PE validation allows `0x014C` (x86) and `0x8664` (x64); `mecab.exe` requires CUI (`3`) & non-DLL; adjacent `libmecab.dll` requires `IMAGE_FILE_DLL` + matching machine architecture, **not** CUI. |
| Reference bundle contains `bin\mecabrc` (`dicdir = $(rcpath)\..\dic\ipadic`) and `etc\mecabrc` | When `dic_dir` is empty, probe `exe_path.parent / "mecabrc"` then `exe_path.parent.parent / "etc" / "mecabrc"`. Reject raw `..` on user-supplied paths, while validating `-D` `filename:` expansions (including `..\` segments & `userdic`) segment-by-segment before stepping over `..` AND on the resolved target. |
| `mecab.exe -D` returned **exit code `1`** with valid metadata (`charset: UTF-8`, `filename: ...`, 9-col IPADic) and empty stderr | `-D` probe reads raw bytes, parses ASCII `charset:` first, decodes `filename:` lines safely (`utf-8`/`cp932`/`mbcs`), and accepts exit code `0` or `1` when valid `charset:` metadata is present. |
| `dic\ipadic\dicrc` says `config-charset = SHIFT-JIS`, while `-D` and live stdio use **`UTF-8`** | Runtime codec detection MUST trust `mecab.exe -D` `charset:`, NEVER `dicrc` `config-charset`. Map `SHIFT-JIS`/`sjis` strictly to `cp932`. |
| Persistent stdio framing: zero 4 KiB CRT buffering hangs; blank line -> `EOS\r\n`; literal `EOS` -> `EOS\t名詞,...` + `EOS\r\n`; 30 KB line with `-b 65536` -> 4,000 token rows + `EOS` | Use buffered/chunked stdout reads (never unbuffered `FileIO.readline()`), bare `line.rstrip(b"\r\n") == b"EOS"` framing, chunked plain runs in `formatter.py`, and raised line/token/frame caps for 30–32 KB worst case. |
| Warm latency `p50 = 0.513 ms`, `p95 = 0.755 ms`; cold start `~33.19 ms` | Cache-first sync hit (`0 ms`) + non-blocking async miss (`MecabRuntime`) + Tier-1 queued-only cancel (let active ~0.5 ms frame complete and discard stale result rather than killing the warm worker). |
| Live `fugashi` (`UnidicFeatures26`, `食べた美しかった`): `col[6]` = `lForm` (`タベル`/`ウツクシイ`, uninflected lemma!), `col[17]` = `kana` (`タベ`/`ウツクシカッ`, inflected!), `col[9]` = `pron` (`タベ`/`ウツクシカッ`) | Extract inflected `kana` (named `.kana` attribute or UniDic-26 `col[17]` / UniDic-29 `col[20]`, fallback `pron` `col[9]`) with quote-aware CSV parsing + `.split(",")` fail-safe; NEVER read `col[6]` (`lForm`). IPADic (`9` cols) extracts `col[7]` (`yomi`). |

---

## User Review Required

> [!IMPORTANT]
> **Explicit Non-Sandbox Disclosure & Tier-1 Cancel Divergence (`DEC-26`):**
> 1. Windows Job Object supervision (`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`) provides **process lifecycle containment only — it is not a security sandbox**. This disclosure will appear verbatim in the Options UI (`MeCab Furigana (Render-Only)`), `docs/project/DECISIONS.md` (`DEC-26`), and `docs/specs/TECHNICAL_SPEC.md`.
> 2. **Intentional `DEC-26` S3 Divergence from `DEC-25` (ATLAS):** Unlike ATLAS (`atlas_supervisor.py`, where requests take seconds and justify Tier-2 worker kills on navigation), warm `mecab.exe` frames take `~0.5 ms`. Therefore `MecabSupervisor` uses **Tier-1 queued-only cancellation**: cancelling a queued job skips it without killing the worker, while a frame already written to stdin is allowed to complete naturally and its stale result is discarded via generation gating. Worker eviction occurs strictly on timeout (`~2.0 s` warm / `~5.0 s` cold), EOF, oversize limit breach, protocol/decode error, explicit `stop_worker()` (toggle OFF / draft path edit / consent revoke / target change), `120 s` idle timer, or `shutdown()`.

> [!NOTE]
> **Handoff Boundary & CI Suite-Count Locks:** **Phase 1 (Smart Agent)** delivers all core and GUI implementation files cleanly without modifying tests, CI workflows, or docs; **Phase 2 (Testing & Chores Handoff)** owns `tests/test_mecab_ruby_headless_contract.py` (36th suite), updating the pinned `35 -> 36` suite-count assertions in `tests/test_pa04_headless_contract.py:491` and `tests/test_pa05b_headless_contract.py:770`, `.github/workflows/ci-headless.yml`, documentation (`DECISIONS.md`, `TECHNICAL_SPEC.md`, `FEATURES.md`, `ARCHITECTURE.md`), `tools/generate_symbol_index.py`, and the local Windows 11 live `MeCab` + `fugashi` + 125% DPI Light/Dark QA gate.

---

## Architecture & Dataflow

```mermaid
flowchart LR
    subgraph UI["UI Thread (Tk — Zero Sync Subprocess/Import I/O)"]
        BD["BottomDockMixin\n(Raw Text tab + MeCab toggle)\n[Visible-Only + Expand Refresh]"]
        DV["DualViewController\n(Dialogue Source + All Script pool)\n[Slot-Keyed win_id + uid + Visible Guard]"]
        OPT["OptionsSettingsModal\n(MTL & XUAT -> MeCab Furigana)\n[Transactional Save + Spawn Hold + Pure Test]"]
        RC["ui/ruby_view.py\nRubyCanvasView (Canvas 1x1)"]
        RL["ui/ruby_layout.py\nPure Layout & Hit-Test Math"]
        TX["tk.Text\n(txt_raw_text / source_text / pool cards)"]
    end

    subgraph RT["App-Owned core/mecab/runtime.py"]
        MR["MecabRuntime\n• Live S1 consent_checker + Spawn Hold\n• Bounded LRU Cache (512)\n  retains (eff_dic, charset) across idle/stop\n• has_pending_work() (queued+inflight+undrained)\n• Deduplicated Error State"]
    end

    subgraph FMT["core/mecab/formatter.py"]
        SP["Live TagMasker-Derived Regex + Empty [rub:]\nExplicit EOL · Unicode WS/Ctrl · CP932 Chunker"]
        PAR["Quote-Aware CSV (+split fallback)\n+ Surface-Parity & Span-Tracked Okurigana\n+ Hiragana / Katakana / Hepburn Romaji / Wakati"]
    end

    subgraph BE["Backends (Off UI Thread)"]
        SUP["core/mecab/supervisor.py\nMecabSupervisor (Win32 Job Object)\nTracked -D Probe · Live S1 Rechecks\nBuffered Stdout · Continuous Stderr Drain\nTier-1 Queued Cancel · 120s Idle Timer"]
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
    PAR -->|"Queue + Single On-Demand after()"| MR
    RC --- RL
```

---

## Execution & Handoff Split

| Phase | Owner | Exact Scope |
|---|---|---|
| **Phase 1 — Core & GUI Implementation** | **Smart Agent** | Create `core/mecab/{__init__,config,formatter,supervisor,python_backend,runtime}.py`, `ui/ruby_layout.py`, `ui/ruby_view.py`; integrate `core/raw_text_snapshot.py`, `ui/mixins/bottom_dock.py`, `ui/dual_view.py`, `ui/dialogs/options_modal.py`, `misora.py`. Run 1 quick BOM-safe syntax check (`py -3.12 -B -W error::SyntaxWarning`), then stop with `[HANDOFF: READY FOR TESTING & CHORES]`. |
| **Phase 2A — Headless Tests & CI Registration** | **Chores / Test Agent** | Add `tests/test_mecab_ruby_headless_contract.py` (36th suite, including spawn-race & in-flight-destroy `weakref` regressions), register in `.github/workflows/ci-headless.yml` Step D, update `35 -> 36` suite count pins in `tests/test_pa04_headless_contract.py` & `tests/test_pa05b_headless_contract.py`, run focused smoke check + full 36-suite CI sweep + zero-`.pyc` check. |
| **Phase 2B — Docs & Symbol Index** | **Chores / Docs Agent** | Add `DEC-26` (including explicit Tier-1 queued-only cancel divergence & non-sandbox disclosure) to `docs/project/DECISIONS.md`; update `docs/specs/TECHNICAL_SPEC.md`, `docs/project/FEATURES.md`, `docs/architecture/ARCHITECTURE.md`; run `tools/generate_symbol_index.py` + `--check`; verify `PROJECT_STATE.md <= 15,360` B. |
| **Phase 2C — Live Windows 11 QA Gate** | **Local Windows QA** | Verify live `D:\Reference\Misora-Reference\T++\3rdParty\MeCab` (`mecab.exe` + `dic\ipadic`, both explicit `-d` and `bin\mecabrc` `$(rcpath)\..\dic\ipadic` discovery) and live `fugashi` (inflected verbs e.g. `食べた美しかった`), `0` orphan processes after toggle OFF / draft path edit / teardown, `weakref.ref(app)() is None`, 100% & 125% DPI Light/Dark screenshots (`Dialogue + Dual`, `Raw Text`, `All Script + Dual`, `Options -> MeCab`), and archive walkthrough + screenshots in `D:\Reference\Misora-Reference\`. |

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
  - `backend: str = "auto"`, `exe_path: str = ""`, `dic_dir: str = ""`, `trusted: bool = False`, `trusted_identity: str = ""`, `render_style: str = "ruby"`, `reading_target: str = "hiragana"`.
  - Property `current_identity -> str`, `is_exe_trusted -> bool`, and `config_signature -> Tuple[Any, ...]` (for surface dedup & stale-result invalidation).
  - **Total `from_dict(data: Any) -> MecabConfig`:** NEVER raises on `None`, non-`dict`, wrong field types (`int`/`list`/`bool` for strings, non-`bool` for `trusted`), missing keys, or unknown enums — coerces safely to fail-closed defaults and clears `trusted` whenever `trusted_identity != current_identity` or `exe_path` is empty.
  - `to_dict()` emits additive top-level `"mecab"` JSON payload for `misora_config.json`, completely isolated from `"mtl"`.
- Frozen result models:
  - `MecabToken(surface: str, reading: str = "", has_ruby: bool = False, is_protected: bool = False, is_newline: bool = False)`
  - `MecabResult(tokens: Tuple[MecabToken, ...], inline_text: str, clean_text: str, backend_used: str, reading_target: str, error: Optional[str] = None)`
    - **Invariant:** `clean_text` is ALWAYS identical to the original input text verbatim (`clean_text == original_text == "".join(t.surface for t in tokens)`).

#### [NEW] [formatter.py](file:///d:/Misora-Editor/core/mecab/formatter.py)
- **Single-Pass Tag Regex Derived Directly from Live `TagMasker.TOKEN_REGEX` (`split_protected_spans`):**
  - Derives its compiled tag/placeholder regex directly from `core.ngui_tags.TagMasker.TOKEN_REGEX.pattern` (preserving `[c]RRGGBB[/c]`, `[c]RRGGBB`, `[/c]`, `[c]`, literal `\\n`, `{playername}`, `{\d+}`, size/color/gradient/style/url tags verbatim) while widening ONLY `r"\[rub:[^\]]+\]"` -> `r"\[rub:[^\]]*\]"` (asserting replacement occurred) so empty `[rub:]...[/rub]` is also protected. **Never** calls `TagMasker.mask()` and **never** sends `__M_<n>__` into MeCab.
  - **Explicit EOL Splitting (`\r\n|\r|\n`, NEVER `str.splitlines()`):** Applied across the entire input *including* inside multiline `[rub:...]...[/rub]` spans so every physical line break becomes its own `MecabToken(surface=eol, is_newline=True)` and zero tokens embed raw `\r` or `\n`.
  - **Verbatim Unicode Whitespace & Control Splitting:** After `\r\n|\r|\n`, split remaining plain text around any character where `ch.isspace() or ord(ch) < 0x20 or ch in ("\u200b", "\ufeff")` (`\x00`, ASCII `' '`/`\t`, `\u00a0`, `\u3000`, `\u200b`, `\ufeff`, `\v`, `\f`, `\u0085`, `\u2028`, `\u2029`) and emit those runs verbatim as plain `MecabToken`s without entering IPC.
  - **CP932 Non-Encodable Passthrough:** When active runtime charset is `"cp932"`, sub-split plain runs around characters failing `.encode("cp932", errors="strict")`, passing emoji/unmappable characters through verbatim.
  - **Oversized Plain Run Chunking (`MAX_CHUNK_BYTES = 16384`):** Chunk any plain sub-run exceeding `16384` encoded bytes at sentence punctuation (`。`, `！`, `？`, `、`, `.`, `,`) or character boundaries before calling `tokenize_line()`.
- **Quote-Aware CSV Parsing with Fail-Safe Fallback (`parse_feature_csv`, `extract_reading_from_features`):**
  - Parse raw MeCab feature strings via `next(csv.reader([feature_str]))`; on `csv.Error` (malformed quotes in custom dictionaries), fall back safely to `feature_str.split(",")` instead of crashing.
  - Reading extraction priority:
    1. Explicit named reading from backend (e.g., `fugashi`'s `getattr(node.feature, "kana", None)`) when non-empty and not `"*"`.
    2. **IPADic (`len(cols) <= 10` and `len(cols) >= 8`):** `cols[7]` (`yomi`).
    3. **UniDic-26 (`len(cols) == 26`):** `cols[17]` (inflected `kana`), fallback `cols[9]` (`pron`).
    4. **UniDic-29 (`len(cols) == 29`):** `cols[20]` (inflected `kana`), fallback `cols[9]` (`pron`).
    5. **UniDic-17 (`len(cols) == 17` or other `len(cols) >= 10`):** `cols[9]` (`pron` — NEVER `cols[6]`, which is uninflected `lForm`!).
- **Strict Surface-Text Parity (`align_surface_tokens`):**
  - Sequentially aligns every returned `(surface, reading)` against the exact plain chunk sent; emits any backend-dropped whitespace verbatim; fails closed on any non-whitespace mismatch by emitting the chunk verbatim. Guarantees `"".join(t.surface for t in result.tokens) == original_text == result.clean_text` unconditionally.
- **Kanji Filtering & Span-Tracked Symmetric Okurigana Stripping (`split_okurigana_token`):**
  - Kanji regex covers BMP CJK (`\u4e00-\u9fff`, `\u3400-\u4dbf`, `\uf900-\ufaff`) **and** SMP CJK Ext B–F & Compatibility Ideographs Supplement (`\U00020000-\U0002fa1f`), plus `々`/`〆`/`ヶ` inside kanji-containing tokens.
  - Pure Hiragana, pure Katakana, ASCII, digits, whitespace, and punctuation -> `has_ruby=False, reading=""`.
  - **Index-Tracked Symmetric Kana Normalization:** Build normalized `(orig_start, orig_end, hira_char)` unit lists for both surface and reading (explicitly combining base + combining/half-width dakuten/handakuten such as `ｶﾞ` -> `が` into one span `(i, i+2, "が")` rather than running naive `unicodedata.normalize("NFKC", ...)` directly on the string!) so stripping matching leading prefixes (`お届け` -> `お` + `届[とど]` + `け`) and trailing okurigana (`新しい` -> `新[あたら]` + `しい`, `食べた` -> `食[た]` + `べ` + `た`, `美しかった` -> `美[うつく]` + `しかっ` + `た`) NEVER suffers index skew on combining or half-width kana, while preserving >= 1 stem char and >= 1 reading char (conservative: medial kana inside a kanji stem stays intact with full reading).
- **4 Reading Targets (`convert_reading`, `format_inline_tokens`):**
  - `"hiragana"`: Katakana -> Hiragana.
  - `"katakana"`: Hiragana -> Katakana.
  - `"romaji"`: Clean-room MIT Hepburn romanizer:
    - Monographs & yoon digraphs (`きゃ`->`kya`, `しゃ`->`sha`, `ちゃ`->`cha`, `じょ`->`jo`, `ふぁ`->`fa`, `てぃ`->`ti`, `ゔぁ`->`va`).
    - *Sokuon* `っ`/`ッ`: before `ch`-onset -> `t` (`まっちゃ` -> `matcha`, `こっち` -> `kotchi`); before any other consonant -> double leading consonant (`きって` -> `kitte`, `ざっし` -> `zasshi`); trailing or pre-vowel/isolated `っ`/`ッ` -> `'` (`あっ` -> `a'`).
    - **Long-vowel convention (`ー`):** ASCII double-vowel Hepburn — repeats the immediately preceding vowel (`a`/`i`/`u`/`e`/`o` -> `aa`/`ii`/`uu`/`ee`/`oo`, e.g., `ラーメン` -> `raamen`, `ゲーム` -> `geemu`), or emits `-` if no preceding vowel exists (consistent pure-ASCII readability across all fonts).
    - Syllabic `ん`/`ン`: `n'` before vowels (`a/i/u/e/o`) or `y`, else `n`.
  - `"wakati"`: Word-spacing mode; `has_ruby=False` on all tokens; `inline_text` joins tokenized morphemes within plain runs with single spaces while preserving NGUI tags and `\r\n|\r|\n` verbatim.
  - For `"hiragana"`/`"katakana"`/`"romaji"`, `format_inline_tokens()` emits `f"{tok.surface}({tok.reading})"` when `tok.has_ruby and tok.reading`, else `tok.surface`.

#### [NEW] [supervisor.py](file:///d:/Misora-Editor/core/mecab/supervisor.py)
Self-contained Win32 supervised process host strictly following `DEC-26` S1/S2/S3 (zero imports from or edits to `core/mtl_plugins/atlas_supervisor.py`):
- **Cross-Platform Guarding:** Guard all Win32 `ctypes.windll`/`kernel32`/`wintypes`/`msvcrt` imports and launcher calls under `if sys.platform == "win32":` so `supervisor.py` imports and runs headless fake-worker tests cleanly on `ubuntu-latest` CI.
- **Constants (Sized for Verified 30–32 KB Worst Case):**
  - `DEFAULT_IDLE_TIMEOUT_SEC = 120.0`
  - `DEFAULT_WARM_TIMEOUT_SEC = 2.0`, `DEFAULT_COLD_TIMEOUT_SEC = 5.0`, `DEFAULT_PROBE_TIMEOUT_SEC = 5.0`
  - `MECAB_BUFFER_SIZE = 65536`, `MAX_INPUT_BYTES = 32768`, `MAX_LINE_BYTES = 65536`, `MAX_TOKENS_PER_LINE = 16384`, `MAX_FRAME_BYTES = 2 * 1024 * 1024`, `MAX_STDERR_BYTES = 16384`, `MAX_PROBE_STDOUT_BYTES = 65536`.
- **S2 Path & PE Validation:**
  - `validate_raw_user_path_no_reparse(raw_path: str | Path, label: str) -> Path`: for user-supplied paths (`exe_path`, `dic_dir`, discovered `mecabrc`), rejects relative paths, raw `".."` traversal components, `is_symlink()`, and `FILE_ATTRIBUTE_REPARSE_POINT` across every raw component BEFORE any `os.path.normpath`.
  - `validate_resolved_path_with_dotdot_no_reparse(raw_path: str | Path, label: str) -> Path`: specifically for `-D`-reported `filename:` paths (e.g., Windows `bin\mecabrc` expanding `$(rcpath)\..\dic\ipadic\sys.dic` and any `userdic`), validates every prefix segment sequentially BEFORE stepping over any `".."` component (catching `symlink\..\real` bypasses while allowing legitimate `bin\..\dic\ipadic\sys.dic`), AND validates the final normalized target path + all its ancestors as non-reparse!
  - `inspect_pe_binary(path: Path, *, expect_dll: bool, require_cui: bool) -> int`: accepts x86 (`0x014C` / `0x010B`) and x64 (`0x8664` / `0x020B`), checks `IMAGE_FILE_DLL` and optional CUI (`3`), returns `machine`.
  - `validate_mecab_paths(exe_path: str, dic_dir: str = "") -> Tuple[Path, Optional[Path], str]`:
    - Validates raw `exe_path` (non-reparse file, PE CUI non-DLL) + adjacent `libmecab.dll` when present (`IMAGE_FILE_DLL`, matching `machine`, NOT requiring CUI).
    - If `dic_dir` non-empty: validates raw `dic_dir` + `sys.dic`; sets `rc_arg = "NUL"`.
    - If `dic_dir` empty: probes `exe_path.parent / "mecabrc"` then `exe_path.parent.parent / "etc" / "mecabrc"`; validates discovered `mecabrc` via `validate_raw_user_path_no_reparse`; fails closed if neither exists.
- **S3 Native Win32 Launcher (`_spawn_win32_mecab_process`) & Race-Free Teardown:**
  - Quotes `CreateProcessW` `lpCommandLine` via `ctypes.create_unicode_buffer(subprocess.list2cmdline(argv))`.
  - `CreatePipe` x3 (only child ends `HANDLE_FLAG_INHERIT`), `CreateJobObjectW` + `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, `STARTUPINFOEXW` (`HANDLE_LIST` + atomic `PROC_THREAD_ATTRIBUTE_JOB_LIST`), `CreateProcessW(..., EXTENDED_STARTUPINFO_PRESENT | CREATE_SUSPENDED | CREATE_NO_WINDOW | CREATE_UNICODE_ENVIRONMENT, ...)`, `lpCurrentDirectory = str(exe_path.parent)`, minimal env `f"SystemRoot={sys_root}\0\0"`, verify `IsProcessInJob` before `ResumeThread`, leak-free handle/FD/stream unwind on startup errors, single handle ownership via `msvcrt.open_osfhandle`.
  - **Buffered Stdout + Continuous Stderr Drain + Race-Free Close:**
    - `stdin_file = os.fdopen(fd_in, "wb", buffering=0)` (unbuffered writes).
    - `stdout_file = os.fdopen(fd_out, "rb", buffering=16384)` (buffered reads in the dedicated stdout reader thread — preserving the ~0.5 ms warm budget).
    - `stderr_file = os.fdopen(fd_err, "rb", buffering=0)` drained continuously until EOF past the 16 KiB ring buffer (evicting oldest chunks so the child never deadlocks on full stderr).
    - **Avoid `BufferedReader.close()` race & non-blocking `stop_worker()`:** `_WorkerHandle.terminate(join_timeout: float = 0.0)`:
      1. Atomically marks `_closed = True`, kills the Job Object + process handles immediately (unblocking all child pipe ends with EOF), and closes `stdin_file` (safe — only the request thread writes stdin, and only under single-flight serialization).
      2. **Never** calls `stdout_file.close()` or `stderr_file.close()` from another thread while the reader threads are still reading! Instead, each reader thread closes its own stream in its `finally:` block right after hitting EOF (or after a bounded join when called from background `shutdown()`), preventing Python `ValueError: I/O operation on closed file` / `RuntimeError: reentrant call inside <_io.BufferedReader>` races AND keeping `stop_worker()` strictly non-blocking (`< 1 ms`) on the Tk UI thread!
- **Tracked, Cancellable `-D` Probe (`probe_dictionary_metadata`):**
  - Spawns fixed argv `[str(exe_p), "-r", rc_arg, *(["-d", str(dic_p)] if dic_p else []), "-D"]` via the same Win32 Job Object launcher and registers the active probe handle on `self._active_probe` under `self._cond` so `stop_worker()` / `shutdown()` immediately kills any in-flight `-D` probe!
  - Enforces `cancel_event`, `DEFAULT_PROBE_TIMEOUT_SEC`, bounded stdout (`<= 64 KiB`), and continuous stderr drain.
  - Reads stdout as **raw bytes**:
    1. Scans ASCII `charset:` line first (`utf-8`/`utf8` -> `"utf-8"`, `shift-jis`/`shift_jis`/`sjis`/`cp932`/`ms932` -> `"cp932"`, `euc-jp`/`eucjp` -> `"euc-jp"`).
    2. Accepts exit code **`0` or `1`** when valid `charset:` metadata is parsed.
    3. Extracts **every** `filename:` line (main `sys.dic` + any `userdic`), decodes bytes safely trying `utf-8`, then probed charset, then `mbcs` (Windows) / `cp932`, and validates EVERY `filename:` path via `validate_resolved_path_with_dotdot_no_reparse()`.
    4. Returns `MecabProbeMetadata(charset, effective_dic_identity)` where `effective_dic_identity` is the canonical joined tuple of validated dictionary filenames.
- **Live S1 `consent_checker` Re-Verification (Spawn-Race Protection):**
  - `tokenize_line(..., consent_checker: Callable[[], None])` and `probe(..., consent_checker=...)` invoke `consent_checker()` at ALL four critical boundaries (mirroring `PA-05b`):
    1. Immediately after acquiring the single-flight FIFO slot (`_acquire_slot`),
    2. Before AND after the `-D` metadata probe (before spawning the persistent worker),
    3. Immediately after cold worker spawn and BEFORE the first stdin write (if consent was revoked mid-spawn, terminate the newly spawned worker immediately and raise!),
    4. Immediately BEFORE every warm stdin write.
- **Tier-1 Queued-Only Cancellation (Intentional `DEC-26` S3 Divergence from ATLAS):**
  - Queued waiters check `cancel_event.is_set()` on `cond.wait(0.05)` and unlink cleanly (`RequestCancelledError`) without touching the active worker.
  - Once written to stdin, the ~0.5 ms `EOS` frame completes naturally and callers discard stale results by generation rather than evicting the warm worker during fast navigation.
  - Fail-closed worker eviction ONLY on: wall-clock timeout (`~2.0 s` warm / `~5.0 s` cold), EOF, oversize breach, protocol/decode error, `consent_checker` failure, `stop_worker()`, `120 s` idle timer, or `shutdown()`.
- `tokenize_line()` explicitly rejects `\r`, `\n`, `\x00`, or `> MAX_INPUT_BYTES` fail-closed before writing to stdin.
- Injectable `spawner` and `prober` seams for cross-platform headless unit tests.

#### [NEW] [python_backend.py](file:///d:/Misora-Editor/core/mecab/python_backend.py)
- Optional in-process 64-bit Python fallback (`fugashi` preferred, then `MeCab`), zero `requirements.txt` additions.
- **Thread-Safe Serialization:** Holds `self._lock = threading.RLock()` protecting BOTH lazy tagger initialization AND every `tokenize_line()` call (since C++ `MeCab::Tagger` is not thread-safe).
- `tokenize_line(line: str)` rejects raw `\r`, `\n`, or `\x00` fail-closed.
- `detect_python_backend() -> Tuple[bool, str]` uses `importlib.util.find_spec` without constructing a tagger.
- For `fugashi`: returns `(node.surface, named_kana_or_none, feature_tuple)` preferring `getattr(node.feature, "kana", None)` (inflected reading on UniDic-26/29) plus quote-aware CSV fallback for `GenericTagger` / `MeCab`.

#### [NEW] [runtime.py](file:///d:/Misora-Editor/core/mecab/runtime.py)
App-owned `MecabRuntime`:
- Owns committed `MecabConfig`, monotonic `_config_epoch: int`, authoritative live S1 consent (`_exe_trusted`, `_exe_trusted_identity`), ref-counted `_spawn_holds: set[object]`, `MecabSupervisor`, `PythonMecabBackend`, bounded LRU cache (`OrderedDict`, `maxsize=512`), and retained probed metadata (`_last_probed_identity`, `_last_probed_dic`, `_last_probed_charset`).
- **Short Non-I/O Lock Discipline:** All state transitions (`_config_epoch`, consent, `_spawn_holds`, LRU cache, pending slots) run under a short `threading.RLock` (`self._state_lock`) NEVER held during subprocess/tagger I/O; pipe ownership is serialized per worker generation inside `MecabSupervisor`.
- **Retained Probed Metadata Across `stop_worker()` & `120 s` Idle Timeouts:**
  - Cache key is `(text, backend_mode, effective_dic_identity, probed_charset, reading_target)`.
  - `stop_worker()` and `120 s` idle timeouts do **NOT** wipe `_last_probed_dic` / `_last_probed_charset` or the LRU cache — so warm UI `get_cached()` hits survive toggle OFF/ON or idle worker sleep!
  - On the next cold spawn, if `-D` reports a *different* `(effective_dic_identity, probed_charset)` than retained (e.g., user edited `mecabrc` externally), `MecabRuntime` atomically updates the retained probe metadata and clears the LRU cache.
- **Draft-Edit Spawn Hold (`set_spawn_hold(token: object, held: bool)`):**
  - While any hold token is active in `self._spawn_holds`, `require_exe_consent()` / `consent_checker()` fails closed (blocking any queued background job from respawning the old `mecab.exe` mid-edit), and entering a hold immediately calls `supervisor.stop_worker(reason="Options draft path edit hold")` — **without** mutating committed `_exe_trusted` / `_exe_trusted_identity` prior to Save!
  - Releasing the hold on Save (after `sync_from_config`) or Cancel/close restores normal operation seamlessly.
- **Liveness (`has_pending_work()`) & Single Active Poll Chain:**
  - `has_pending_work()` returns `bool(self._pending_slots or self._in_flight_count > 0 or not self._completed_queue.empty())` (covering queued, in-flight, and undrained completions so no completed item is ever stranded!).
  - Host maintains a single `_mecab_poll_job` chain scheduled on `request_async` and re-armed ONLY while `has_pending_work()` is True.
- **Deterministic Teardown (`shutdown()` — `weakref.ref(app)() is None` Hygiene):**
  1. Under `_state_lock`: mark `_shutting_down = True`, revoke consent flags, clear `_spawn_holds`, clear `_pending_slots` (dropping all queued callbacks/refs!), clear `_lru_cache`, and wake worker condition.
  2. Drain & discard all remaining items from `_completed_queue` (dropping any callback/closure references to Tk widgets!).
  3. Call `supervisor.shutdown()` and `python_backend.shutdown()`.
  4. Bounded-join the lazily-spawned async worker thread (`worker.join(timeout=1.5)`) and drop `self._worker_thread = None`.
- **Backend Dispatch Decision Table (`_resolve_backend`):**
  - `"auto"`: supervised `mecab.exe` if `exe_path` set & S1-trusted (and no spawn hold); else Python (`fugashi`/`MeCab`) if installed; else passthrough + deduplicated hint.
  - `"mecab_exe"`: strictly supervised `mecab.exe` (never falls back to Python).
  - `"python"`: strictly lock-serialized Python backend (no S1 exe consent required).
- `test_configuration(cancel_event=None) -> Tuple[bool, str]`: pure-Python method running `"新しい物語が始まる"` + `"食べた"` against committed runtime config (enforcing live S1 consent & spawn-hold checks).

#### [NEW] [__init__.py](file:///d:/Misora-Editor/core/mecab/__init__.py)
Clean re-exports of `BACKEND_MODES`, `RENDER_STYLES`, `READING_TARGETS`, `MecabConfig`, `MecabToken`, `MecabResult`, `MecabRuntime`, `canonical_mecab_identity`.

---

### 2. Raw Text Snapshot Compatibility Seam

#### [MODIFY] [raw_text_snapshot.py](file:///d:/Misora-Editor/core/raw_text_snapshot.py)
- Preserve `transform_raw_text(text, context=None, transform="Original") -> str`, `_TRANSFORMS["MeCab"]` override precedence, and module-scope `import importlib` (`tests/test_pa02a_headless_contract.py:234`).
- **Strict No UI-Thread Sync Fallback:** In `_mecab_transform(text, context)`:
  - When `"mecab_runtime"` is present in `context`: return `cached.inline_text` on `runtime.get_cached(text)` hit, or return `text` immediately on cache miss (**NEVER** fall through to synchronous `importlib.import_module("MeCab")`!).
  - Only when `"mecab_runtime"` is **absent** from `context` (standalone callers & `test_pa02a_headless_contract.py:234`) use the existing safe `importlib.import_module("MeCab")` fallback.

---

### 3. True Above-Kanji Ruby Layout & Canvas Widget (`ui/ruby_layout.py`, `ui/ruby_view.py`)

Zero module-scope `import misora`. Zero `window_create` / per-token child widgets.

#### [NEW] [ruby_layout.py](file:///d:/Misora-Editor/ui/ruby_layout.py)
Pure Python (zero `tkinter` import):
- `RubyLayoutMetrics`, `PositionedToken`, `RubyLayoutResult` frozen dataclasses.
- `compute_ruby_layout(tokens, max_width, measure_base, measure_ruby, metrics) -> RubyLayoutResult`: uniform line pitch when ruby is present, horizontal centering inside `cell_w = max(base_w, ruby_w)`, clean token wrapping, single oversized token guard, explicit blank-line preservation.
- `hit_test_token(layout, x, y) -> Optional[int]`, `extract_selected_surface(layout, start_idx, end_idx) -> str`, `extract_selected_inline(layout, start_idx, end_idx) -> str`.

#### [NEW] [ruby_view.py](file:///d:/Misora-Editor/ui/ruby_view.py)
Thin `tk.Frame` wrapping one `tk.Canvas(width=1, height=1, highlightthickness=1, bd=0)` + vertical `ttk.Scrollbar`:
- **Initial `width=1, height=1` on `tk.Canvas`:** Prevents Tk's default `380x265` canvas requisition from distorting `DualViewController` pane height before geometry sync!
- **Tcl Font String Acceptance & Theme Memoization:** `apply_theme(bg, fg, ruby_fg, select_bg, select_fg, border_col, base_font_spec)` accepts both Python font tuples AND Tcl font strings returned by `txt_raw_text.cget("font")` via `_resolve_source_palette()` (constructing `tkfont.Font(root=self.canvas, font=base_font_spec)` and inspecting `.actual()` for `family`/`size`/`weight` to derive `ruby_size = max(7, round(abs(base_size) * 0.58))`). Memoizes the applied `(bg, fg, ruby_fg, select_bg, select_fg, border_col, base_font_spec)` tuple so repeated identical `apply_theme()` calls are O(1) no-ops!
- **Smart Scoped `<MouseWheel>`:** Bound strictly on `self.canvas` (never `bind_all`). Checks `self.canvas.yview()` — if `yview() == (0.0, 1.0)` (content fits without vertical scrolling), returns `None` instead of `"break"` so outer containers can still scroll cleanly!
- Debounced `<Configure>` relayout (`25 ms`), WCAG AA >= 4.5 `ruby_fg` via `ui.theme_utils._ensure_wcag_fg()`.
- Token-box range selection (`<Button-1>`, `<B1-Motion>`, `<Shift-Button-1>`, `Ctrl+A`), clean JP `Ctrl+C` via `app.safe_clipboard_set`, right-click context menu (`Copy Selected`, `Copy Clean JP`, `Copy Token`, `Copy Inline Furigana`).
- Deterministic `destroy()` releasing `_resize_after_id`, context menu, canvas bindings, `_base_font`, `_ruby_font`, and host callbacks (`weakref.ref(app)() is None`).

---

### 4. Bottom Dock & Dual View Sibling Integration

#### [MODIFY] [bottom_dock.py](file:///d:/Misora-Editor/ui/mixins/bottom_dock.py)
- Preserve `self.txt_raw_text`, `self.btn_raw_text_mecab` (`text="MeCab"`), `self.cmb_raw_text_transform = self.btn_raw_text_mecab`, zero `ttk.Combobox(` (`test_pa02b_headless_contract.py:190-192`).
- Store `self._raw_text_scroll = raw_text_scroll` and mount sibling `self.raw_text_ruby_view = RubyCanvasView(self.raw_text_body, ...)` (initially unpacked).
- **Inject `"mecab_runtime": getattr(self, "_mecab_runtime", None)`** into `context` whenever calling `transform_raw_text(...)`.
- **Track `var_raw_text_transform` Write Trace for Teardown & Worker Stop:** Attach one tracked trace (`self._mecab_transform_trace_id`) that stops `runtime.stop_worker(reason="MeCab disabled")` on any transition to `"Original"` (both button click and programmatic `.set("Original")`), removed cleanly in `MisoraApp._teardown_app_resources()`.
- **Expand-from-Collapsed Refresh:** In `_toggle_bottom_dock()` (lines 628–646), when expanding (`not collapsed`) and `getattr(self, "_bottom_tab", "raw") == "raw_text"`, immediately call `self._refresh_raw_text_panel()` so deferred async tokenization dispatches once the tab becomes visible!
- **All-Surface Stale Guard & Dedup (`_refresh_raw_text_panel`):**
  - Increment `self._mecab_raw_text_gen += 1` on EVERY refresh (including cache hits, Box 0, and toggle OFF) so any earlier in-flight async response is guaranteed stale.
  - Track last rendered/in-flight `(text, config_sig)` for `"raw_text"` to deduplicate redundant identical dispatches.
  - Check visibility: `raw_tab_visible = (getattr(self, "_bottom_tab", "raw") == "raw_text" and not getattr(self, "_bottom_dock_collapsed", False) and not dual_active)`.
  - Async callback validates `gen == self._mecab_raw_text_gen`, `config_epoch == runtime.config_epoch`, `current_doc is expected_doc`, `current_box_idx == expected_box_idx`, `MeCab` still ON, and `raw_tab_visible` before updating `raw_text_ruby_view` / `txt_raw_text`.
- Re-theme `self.raw_text_ruby_view` in `_update_bottom_tab_styles()` (memoized O(1) when unchanged).

#### [MODIFY] [dual_view.py](file:///d:/Misora-Editor/ui/dual_view.py)
- Preserve zero `ttk.Combobox(` / `ttk.Button(` in Dual header (`test_pa02b_headless_contract.py:170-171`), **never introduce `"  ·  "` anywhere in `ui/dual_view.py`** (`test_pa02b_headless_contract.py:211`), and keep `self.source_text` permanently alive & populated (`test_pa02b_live_tk.py`).
- Mount sibling `self.source_ruby_view = RubyCanvasView(self.source_body_row, ...)` (initially unpacked).
- **Inject `"mecab_runtime": getattr(app, "_mecab_runtime", None)`** into `context` in `_format_original()`.
- **Stop worker on `var_raw_text_transform -> "Original"`** in `_on_transform_changed()`.
- **Explicit `_set_source_body_mode(mode: str)` Delegation:**
  - Replace the inline `source_scroll_x.pack(side="bottom", fill="x", before=self.source_text)` block in `refresh_source()` (lines 707–717) with `self._set_source_body_mode("box0" | "ruby" | "text")`:
    - `"box0"`: unpack `source_ruby_view` & `source_scroll_x`; pack `source_text` (`side="left", fill="both", expand=True`), `wrap="word"`, `source_body_row.pack_configure(padx=(8, 4), pady=(0, 4))`. (Box 0 NEVER shows `RubyCanvasView` or `source_scroll_x`.)
    - `"ruby"`: unpack `source_text` & `source_scroll_x`; pack `source_ruby_view` (`fill="both", expand=True`), `source_body_row.pack_configure(padx=(8, 4), pady=0)`.
    - `"text"`: unpack `source_ruby_view`; if `source_scroll_x` is not packed, unpack `source_text` first (if packed), pack `source_scroll_x` (`side="bottom", fill="x"`), then pack `source_text` (`side="left", fill="both", expand=True`), `wrap="none"`, `source_body_row.pack_configure(padx=(8, 4), pady=0)`. (NEVER calls `pack(before=unpacked)`!)
- **`_sync_box_heights()` Ruby-Mode Behavior:** Because `self.source_text` remains populated with the source text and `RubyCanvasView` uses `Canvas(width=1, height=1)`, `_sync_box_heights()` continues syncing `txt_dialogue` and `source_text` line counts identically without Ruby mode distorting `txt_dialogue` height; `source_ruby_view` cleanly fills `source_body_row` and scrolls vertically when Ruby content is taller than the Target pane.
- **Prevent Redundant Pool Sync in `refresh_source()` -> `apply_theme()`:** Add `sync_pool: bool = True` parameter to `apply_theme(self, *, sync_pool: bool = True)` and call `self.apply_theme(sync_pool=False)` inside `refresh_source()` so refreshing the single-box source pane never triggers redundant `_sync_pool_cards()` sweeps!
- **All-Surface Stale Guards, Dedup & Visible-Only Dispatch:**
  - `Dialogue + Dual` Source (`"dual_source"`): increment `self._dual_source_gen += 1` on every `refresh_source()` (including cache hits), dedup identical `(text, config_sig)` per slot, dispatch ONLY when `self.active and not all_script`, and verify `gen`, `config_epoch`, `current_doc`, `current_box_idx`, `not is_box0`, `self.active`, and `MeCab` ON in callback.
  - `All Script + Dual` (`populate_pool_card_source`): strictly **Inline Parentheses (`tk.Text`)** in v1 (zero `all_script_view.py` edits).
    - Key by physical pool slot `slot_key = f"as_slot:{card.win_id if card.win_id is not None else id(card)}"`, increment `self._as_slot_gens[slot_key] += 1` on every rebind (including cache hits), dedup identical `(text, config_sig)` per slot, and prune retired `slot_key` entries whenever `_sync_pool_cards()` runs (checking active pool cards' keys + `<Destroy>` cleanup).
    - **Visible/Mapped Card Gate:** Dispatch async work ONLY when `self.active and all_script` and the card is visibly bound (`card.winfo_exists()`, `card.bound_box_idx == box_index`, and if `card.win_id` is on `app.cont_canvas`, canvas item `state != "hidden"`).
    - Callback verifies `not self.destroyed`, `self.active`, `all_script`, `MeCab` ON, `config_epoch == runtime.config_epoch`, `card.winfo_exists()`, `self._as_slot_gens.get(slot_key) == gen`, `card.bound_box_idx == box_index`, `card.bound_box_uid == expected_uid`, and `getattr(app, "current_doc", None) is expected_doc`.
- Destroy and null `self.source_ruby_view` and clear `_as_slot_gens` / dedup maps in `destroy()`.

---

### 5. Options Modal (`ui/dialogs/options_modal.py`)

#### [MODIFY] [options_modal.py](file:///d:/Misora-Editor/ui/dialogs/options_modal.py)
- Import `filedialog` alongside `colorchooser, ttk` and resolve via `resolve_legacy_symbol("filedialog", filedialog)` passing `parent=self.window` (followed by `self.window.lift()`).
- Keep exact 5 `CATEGORIES` (`test_pa02b_headless_contract.py:322-331`) and **NEVER** include `"Offline Plugins"` (`test_pa02b_headless_contract.py:366`).
- Inside `_build_mtl_xuat(self, parent)` (scrollable canvas + `_bind_scoped_mousewheel`), add one cohesive `ttk.LabelFrame(body, text="MeCab Furigana (Render-Only)", padding=(8, 6))`:
  - **Backend** (`ttk.Combobox`, `state="readonly"`) + inline Python detection badge.
  - **Render Style** & **Reading Target** (`ttk.Combobox`, `state="readonly"`).
  - **`mecab.exe` Path** (`ttk.Entry` + `[ Browse... ]` + `[ Clear ]`).
  - **Dictionary Dir (Optional)** (`ttk.Entry` + `[ Browse... ]` + `[ Clear ]`).
  - **S1 Explicit Opt-In Trust Checkbox:** `"I trust this local mecab.exe & dictionary to run as a supervised background worker (DEC-26)"`.
    - **Draft Path Edit & Spawn Hold:** Editing draft `exe_path` or `dic_dir` immediately:
      1. Unchecks the draft trust checkbox (`False`),
      2. Disables `[ Test ]` and cancels any in-flight `[ Test ]`,
      3. Acquires a modal-owned spawn hold `app._mecab_runtime.set_spawn_hold(self._mecab_hold_token, True)` (which immediately stops any running `mecab.exe` AND prevents queued background jobs from respawning the old executable mid-edit, **without** revoking committed `app.mecab_config` consent prior to Save!).
      4. Releases `set_spawn_hold(self._mecab_hold_token, False)` cleanly on successful Save, `_clear_page()`, or modal `close()`!
  - **Explicit Non-Sandbox Disclosure Label:** `"Note: Windows Job Object supervision provides process lifecycle containment only — it is not a security sandbox."`
  - **Actions & Feedback Row:** `[ Save MeCab Settings ]` (`style="Pink.TButton"`), Save-gated `[ Test ]` (`style="Small.TButton"`, disabled while draft != committed config, while a test is running, or when `backend == "mecab_exe"` and not trusted), and status label (`status_ok` / `status_error` / `fg_muted`).
- **Transactional Save (`_save_mecab_settings`):**
  1. Cancel any in-flight `[ Test ]` and bump `self._mecab_test_seq`.
  2. Build `candidate = MecabConfig(...)` (`trusted_identity = candidate.current_identity if candidate.trusted and candidate.current_identity else ""`).
  3. Call `saved = app._save_user_prefs(silent=True, mecab_config_override=candidate)`.
  4. **ONLY if `saved is True`:** commit `app.mecab_config = candidate`, release `_mecab_hold_token` BEFORE/during `app._on_mecab_config_committed()`, update `[ Test ]` button state, and show toast. If `saved is False`, preserve prior committed `app.mecab_config` intact and show `status_error` feedback (zero split-brain!).
- **Pure-Python Local-Capture Async `[ Test ]` (`_test_mecab_settings`):**
  - Verifies draft == committed config; disables `[ Test ]`; creates `cancel_event = threading.Event()`, `result_queue = queue.Queue(maxsize=1)`, and captures ONLY pure-Python locals `(runtime_ref, cancel_event, result_queue)` in the daemon worker function (**zero `self`/`app`/Tk widget references captured in the thread closure**, preventing `weakref.ref(app)` retention if the app closes while `[ Test ]` is running!).
  - Modal polls `result_queue` via `self._mecab_test_after_id`; `_clear_page()`, `close()`, `_save_mecab_settings()`, and draft edits set `cancel_event`, bump `_mecab_test_seq`, and `after_cancel(self._mecab_test_after_id)`.
- Call `self._bind_scoped_mousewheel(canvas, body)` *after* building the MeCab section; clean up all MeCab vars, traces, tooltips, hold token, and widget refs in `_clear_page()` and `close()`.

---

### 6. Host Wiring (`misora.py`)

#### [MODIFY] [misora.py](file:///d:/Misora-Editor/misora.py)
- **Initialization Order (`__init__`, ~line 521 — STRICTLY BEFORE `self._load_user_prefs()` at line 546):**
  - `self.mecab_config: MecabConfig = MecabConfig()`
  - `self._mecab_runtime: MecabRuntime = MecabRuntime()`
  - `self._mecab_poll_job: Optional[str] = None`
  - `self._mecab_raw_text_gen: int = 0`
  - `self._mecab_last_surfaced_error: Optional[str] = None`
- **Config Persistence (`_load_user_prefs` / `_save_user_prefs`):**
  - Load additive top-level `raw.get("mecab")` via total `MecabConfig.from_dict(...)` and immediately call `self._mecab_runtime.sync_from_config(self.mecab_config)`. (Isolated from `"mtl"`, zero `MTLConfig` changes, zero XUAT cache invalidation.)
  - Extend `_save_user_prefs(self, silent: bool = False, *, mtl_config_override: Optional[MTLConfig] = None, mecab_config_override: Optional[MecabConfig] = None) -> bool` with headless-safe `hasattr` guard:
    ```python
    "mecab": (
        mecab_config_override.to_dict()
        if mecab_config_override is not None
        else (self.mecab_config.to_dict() if hasattr(self, "mecab_config") else MecabConfig().to_dict())
    ),
    ```
- **On-Demand Single Poll Chain & Deduplicated Error Surfacing:**
  - `_schedule_mecab_poll()`: schedules `self.after(15, self._poll_mecab_queue)` ONLY when `self._mecab_poll_job is None` and `runtime.has_pending_work()`.
  - `_poll_mecab_queue()`: sets `self._mecab_poll_job = None`, drains `runtime.drain_completed()`, invokes callbacks, surfaces deduplicated `result.error` once via non-blocking `self.show_toast(..., is_error=True)` / `self.set_status(..., is_error=True)` (resetting `_mecab_last_surfaced_error = None` on success, config commit, or toggle), and calls `_schedule_mecab_poll()` ONLY if `runtime.has_pending_work()` remains True.
- **Committed Config Hook (`_on_mecab_config_committed`):**
  - Resets `_mecab_last_surfaced_error = None`, calls `self._mecab_runtime.sync_from_config(self.mecab_config)`, refreshes `BottomDockMixin._refresh_raw_text_panel()` (which refreshes `DualViewController`), and calls `dual._sync_pool_cards()` if Dual + All Script is active.
- **Teardown (`_teardown_app_resources`, ~line 1188 — Complete `weakref` Closure):**
  - Remove `var_raw_text_transform` trace (`self._mecab_transform_trace_id`) and null it.
  - Destroy `raw_text_ruby_view` if present and null reference.
  - Add `"_mecab_poll_job"` to the `job_attr` cleanup tuple.
  - Call `mecab_rt.shutdown()` deterministically (clearing pending slots, draining completion queue, shutting down backends, bounded-joining worker thread) AND set `self._mecab_runtime = None`!

---

## Preserved Invariants & Regression Watchlist

| Existing Contract Test / Lock | Exact Guard in This Plan |
|---|---|
| `tests/test_pa02a_headless_contract.py:234` (`patch("core.raw_text_snapshot.importlib.import_module", side_effect=ImportError)`) | Keep `import importlib` at module scope in `core/raw_text_snapshot.py`; standalone callers without `"mecab_runtime"` still use `importlib.import_module` and return input on `ImportError`; UI callers inject `"mecab_runtime"` so cache misses NEVER invoke sync `importlib`. |
| `tests/test_pa02a_headless_contract.py:567`, `test_pa03`, `test_pa04`, `test_pa05b` (`__version__ = "1.4.15.38"`) | `__init__.py` untouched (`1.4.15.38`). |
| `tests/test_pa02b_headless_contract.py:170,190-192,211` | Zero `ttk.Combobox(` in `ui/dual_view.py` or `ui/mixins/bottom_dock.py`; keep `text="MeCab"` and `self.cmb_raw_text_transform = self.btn_raw_text_mecab`; keep `"  ·  "` out of `ui/dual_view.py`. |
| `tests/test_pa02b_headless_contract.py:322-331,366` | Exact 5 `CATEGORIES` in `OptionsSettingsModal`; never write `"Offline Plugins"` in `options_modal.py`. |
| `tests/test_pa02b_live_tk.py:153-248,589-673` | `txt_raw_text` and `DualViewController.source_text` stay alive & populated; Box 0 never shows `RubyCanvasView` or `source_scroll_x`; `_set_source_body_mode()` never calls `pack(before=unpacked)`. |
| `tests/test_mod_10_ui_mixins_all_script_view_extract.py` (`55` callables) | `ui/mixins/all_script_view.py` is **untouched**; `All Script + Dual` stays Inline Parentheses keyed by `card.win_id` + `bound_box_uid` inside `DualViewController`. |
| `tests/test_mod_12_ui_mixins_mtl_drawer_extract.py` (`26` callables) | `ui/mixins/mtl_drawer.py` is **untouched**. |
| `tests/test_pa05b_headless_contract.py` (`core/mtl_plugins/`) | `core/mtl_plugins/atlas_supervisor.py` and `core/mtl_engine.py` are **untouched**; MeCab never enters `OFFLINE_ENGINES` or `MTLConfig`. |
| `tests/test_pa04_headless_contract.py:491` & `tests/test_pa05b_headless_contract.py:770` (`35` CI suites) | Updated cleanly `35 -> 36` in Phase 2A when registering `tests.test_mecab_ruby_headless_contract`. |
| `weakref.ref(app)() is None` & zero idle pollers | On-demand `_mecab_poll_job`, `RubyCanvasView.destroy()` releases `tkfont.Font` & callbacks, `MecabRuntime.shutdown()` drops queues/callbacks & bounded-joins worker thread, `_teardown_app_resources()` nulls `_mecab_runtime` & removes transform trace, Options `[ Test ]` captures pure-Python locals only. |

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
   - `formatter.py`: live `TagMasker`-derived splitter + empty `[rub:]...[/rub]` + multiline `[rub:...\n...]` + `[c]RRGGBB[/c]` + literal `\\n` + explicit `\r\n|\r|\n` splitting (zero `__M_<n>__` sent to backend), verbatim Unicode whitespace & control passthrough, strict `clean_text == original_text` surface parity, CP932 non-encodable passthrough, oversized plain-run chunking (>16 KB), quote-aware CSV parsing + malformed-quote `.split(",")` fallback, UniDic-26 `col[17]` / UniDic-29 `col[20]` / `pron` `col[9]` (never `col[6]` `lForm`) & IPADic `col[7]`, span-tracked symmetric okurigana (including half-width combining dakuten `ｶﾞ` + SMP CJK Ext B–F `U+20000–U+2FA1F`), Kanji-only suppression, and all 4 targets (Hepburn `まっちゃ` -> `matcha`, trailing `あっ` -> `a'`, ASCII double-vowel `ー`, `ん` before vowel/y).
   - `supervisor.py`: pre-normalization raw `..`/reparse rejection on user paths, `bin/mecabrc` + `etc/mecabrc` fallback discovery, `-D` raw-bytes ASCII `charset:` -> filename decoding & segment-by-segment `..` reparse validation (allowing `bin\..\dic\ipadic\sys.dic` while rejecting `symlink\..\real` and `userdic` reparse targets), `-D` exit `0`/`1`, tracked probe cancel/kill on `stop_worker()`/`shutdown()`, strict `cp932` mapping for `SHIFT-JIS`/`sjis`, buffered stdout & continuous stderr drain past 16 KiB without `BufferedReader.close()` race, `tokenize_line()` rejecting `\r`/`\n`/`\x00`, **S1 live consent spawn-race protection** (revoking consent mid-probe / mid-spawn kills newly spawned worker before first stdin write!), Tier-1 queued cancel preserving warm worker + in-flight frame completion, timeout/EOF/oversize eviction, 120 s idle timer race guard, and **real Windows Job Object grandchild kill test** (`@unittest.skipUnless(sys.platform == "win32", ...)`).
   - `python_backend.py` & `runtime.py`: lock-serialized concurrent `tokenize_line()`, retained `(effective_dic_identity, probed_charset)` across `stop_worker()`/`120 s` idle + LRU invalidation when newly probed dictionary/charset changes, draft-edit spawn hold blocking mid-edit respawns without revoking committed consent, `has_pending_work()` across queued/in-flight/undrained states, UI-thread cache miss returning original text without sync `importlib`, all-surface stale-result guards & dedup (`raw_text`, `dual_source`, `as_slot`), **in-flight-destroy `weakref` regression** (destroying app/runtime while async job & Options `[ Test ]` are in flight yields `weakref.ref(app)() is None` with zero leaked threads/callbacks), and deterministic `shutdown()`.
   - `ui/ruby_layout.py`: pure headless layout math, centering, wrapping, oversized token guard, blank lines, `hit_test_token`, `extract_selected_surface`, `extract_selected_inline`.
   - Governance & architecture locks: zero module-scope `import misora`, `atlas_supervisor.py` untouched, `__version__ = "1.4.15.38"`, `DEC-26` + `"not a security sandbox"` + Tier-1 cancel note in `DECISIONS.md` and `TECHNICAL_SPEC.md`, exact 36 CI suites in `.github/workflows/ci-headless.yml`.
2. **Focused 7-Suite Local Smoke Run (fast targeted verification — NOT a substitute for full CI):**
```powershell
py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py
py -3.12 -B -W error::SyntaxWarning tools/generate_symbol_index.py --check
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_mecab_ruby_headless_contract tests.test_pa02a_headless_contract tests.test_pa02b_headless_contract tests.test_pa04_headless_contract tests.test_pa05b_headless_contract tests.test_mod_10_ui_mixins_all_script_view_extract tests.test_mod_12_ui_mixins_mtl_drawer_extract
```
3. **Full 36-Suite CI Parity Sweep (required before PR closeout):** Run the complete Step D 36-suite `unittest` command from `.github/workflows/ci-headless.yml` plus BOM-safe compile, `PROJECT_STATE.md <= 15,360` B, and pre/post zero-`.pyc` checks.

### Phase 2C — Manual & Live Windows 11 Verification (Handoff Scope)
1. **Live Supervised `mecab.exe` QA (`D:\Reference\Misora-Reference\T++\3rdParty\MeCab`):**
   - Test both explicit `bin\mecab.exe` + `dic\ipadic` AND blank `dic_dir` (`bin\mecabrc` expanding `$(rcpath)\..\dic\ipadic\sys.dic` + `etc\mecabrc` fallback).
   - Verify `[ Test ]` is disabled while unsaved/untrusted/in-flight, draft path edit clears draft trust & holds spawns without revoking committed consent if modal is cancelled, and after S1 trust + `[ Save MeCab Settings ]`, `[ Test ]` reports UTF-8 IPADic with warm latency `< 2 ms`.
   - Verify True Above-Kanji Ruby in Bottom Dock `Raw Text` (including expanding from collapsed state) and `Dialogue + Dual`, Box 0 clean restore (no RubyCanvas / no `source_scroll_x`), clean JP `Ctrl+C` + right-click context menu, unscrollable canvas allowing outer wheel propagation, smooth 60 FPS `All Script + Dual` Inline Parentheses, `0` orphan `mecab.exe` processes on toggle OFF / draft edit / teardown, and `weakref.ref(app)() is None`.
2. **Live Python Fallback (`fugashi`) QA:**
   - Switch Backend to `Python (fugashi / MeCab)`, save, click `[ Test ]`, and verify inflected UniDic readings (`食べた` -> `食(た)べた`, `美しかった` -> `美(うつく)しかった`) across all 4 targets.
3. **100% & 125% DPI Light/Dark Visual QA:**
   - Capture Light/Dark 125% DPI screenshots of `Dialogue + Dual` (Ruby), Bottom Dock `Raw Text` (Ruby), `All Script + Dual` (Inline), and `Options -> MTL & XUAT Settings -> MeCab Furigana`; archive walkthrough + screenshots in `D:\Reference\Misora-Reference\`.
