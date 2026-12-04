# MOD-12 Pre-PR Blueprint & Seam Inventory (`ui/mixins/mtl_drawer.py` — `MtlDrawerMixin`)

**Repository:** `D:\Misora-Editor`  
**Mode:** Strictly Read-Only Analysis (zero files created, edited, deleted, committed, or pushed inside `D:\Misora-Editor`; all Python checks run via `py -3.12 -B`).  
**Date:** 2026-12-04  

---

## 1. Preflight Check

| Check | Observed Value | Expected / Target | Status |
|---|---|---|---|
| `git rev-parse HEAD` | `26f9edcd309384e3247882938b7319d4bc5478fa` | `26f9edcd309384e3247882938b7319d4bc5478fa` | PASS |
| `git branch --show-current` | `main` | `main` | PASS |
| `git status --short --untracked-files=all` | *(empty)* | *(empty)* | PASS |
| `__init__.__version__` | `"1.4.15.30"` | `"1.4.15.30"` | PASS |
| `pre_pyc_count` | `145` | — | RECORDED |
| `misora.py` line count | `14,718` | `14,718` | PASS |

---

## 2. Exact Candidate Inventory in `MisoraApp` (`misora.py`)

### 2.1 Module-Level MTL Helpers & Sentinels in `misora.py`
- `_ORIG_TRANSLATE_ASYNC` (`L204`): `Assign` — `_ORIG_TRANSLATE_ASYNC = translate_async`.
- `_hash_mtl_source(text: str) -> str` (`L328–L330`, `3` lines): canonical SHA-256 hash helper for MTL source text identity matching (`BUG-27`).
- `translate_async`, `MTLConfig`, `MTLEngine`, `MTL_ENGINES`, `DEFAULT_LLM_PROMPT` (`L97` / `L137`): imported from `misora.core` / `core`.
- `MTLSettingsDialog`, `AIPromptSettingsDialog`, `TranslatorAssistantDialog`, `BatchTranslateDialog` (`L182–L187`): imported from `ui.dialogs.mtl`.

### 2.2 Class-Body Constants & Aliases on `MisoraApp`

#### Class-Body MTL Constants (`L11930–L11942`)
| Name | Line | Type & Value | Readers (`misora.py`, `ui/`, `tests/`) | Disposition |
|---|---|---|---|---|
| `_MTL_DRAWER_ENGINE_ORDER` | `L11930–L11936` | `Tuple[str, ...] = ("XUAT Cache", "Google", "DeepL", "Local / Sugoi", "LLM / OpenAI")` | `MisoraApp.__init__` (`L594, L597`), `_build_mtl_all_script_pane` (`L12054, L12060`), `_set_mtl_drawer_engine_enabled` (`L12255`), `_rebuild_mtl_drawer_cards` (`L12281`), `_on_mtl_drawer_refresh_all` (`L12526`), `ChromeMixin._build_menus` (`ui/mixins/chrome.py:466`), `tests/test_v15_s11d_import_ux_productivity.py:533` | **MOVE** to `MtlDrawerMixin` (inherited via MRO on `MisoraApp` and `self`; zero `MisoraApp.__dict__` checks in `tests/`) |
| `_MTL_DRAWER_PAID_ENGINES` | `L11937` | `Tuple[str, ...] = ("DeepL", "LLM / OpenAI")` | `_on_mtl_drawer_refresh_all` (`L12533, L12546`), `_on_mtl_all_script_translate_all` (`L13136`) | **MOVE** to `MtlDrawerMixin` (inherited via MRO; or keep on `MtlDrawerMixin` even if `_on_mtl_all_script_translate_all` stays in `MisoraApp`, since `self._MTL_DRAWER_PAID_ENGINES` resolves via MRO) |
| `_MTL_DRAWER_CACHE_MAX` | `L11938` | `int = 256` | `_mtl_drawer_cache_put` (`L12510`) | **MOVE** to `MtlDrawerMixin` (inherited via MRO) |
| `_MTL_GLOBE_URLS` | `L11939–L11942` | `Dict[str, str] = {"Google": "https://translate.google.com/", "DeepL": "https://www.deepl.com/translator"}` | `_rebuild_mtl_drawer_cards` (`L12350`), `_on_mtl_globe_open` (`L12419`), `tests/test_v15_s11e_polish_splash_menu_tooltips.py:728` | **MOVE** to `MtlDrawerMixin` (inherited via MRO on `self.app._MTL_GLOBE_URLS`) |

#### Other Class-Body Attributes / Aliases on `MisoraApp` (Outside MTL Scope)
- `L986`: `_TK_VAR_ATTRS` (contains `"var_mtl_all_engine"` at `L994` — stays on `MisoraApp`).
- `L3456`: `_prompt_insert_ruby = on_insert_ruby` (unrelated).
- `L5365`: `on_copy_script_triple_enter = on_copy_script` (unrelated).
- `L14334`: `on_apply_translation_clipboard = on_paste_cross_box` (unrelated).

### 2.3 Exhaustive Candidate Method Inventory (`36` Methods in `L11915–L13562`)

`MisoraApp` currently inherits `(ChromeMixin, PanelsMixin, SideDrawerMixin, SpeakerAutocompleteMixin, AllScriptViewMixin, ShellIntegrationMixin, tk.Tk)` (`L390`).

#### Group A — Modal Dialog Launchers & Drawer Toggle (`L11915–L11925`, `3` methods, `9` lines)
| Method | Lines | Count | Decorators | Signature | Neighbors (`prev` / `next`) | Disposition |
|---|---|---|---|---|---|---|
| `on_open_mtl_settings` | `L11915–L11917` | 3 | `[]` | `(self) -> None` | `open_project` / `on_open_ai_prompt_settings` | **KEEP** (modal `MTLSettingsDialog` launcher from menu & dialog) |
| `on_open_ai_prompt_settings` | `L11919–L11921` | 3 | `[]` | `(self) -> None` | `on_open_mtl_settings` / `on_open_translator_assistant` | **KEEP** (modal `AIPromptSettingsDialog` launcher from menu & dialog) |
| `on_open_translator_assistant` | `L11923–L11925` | 3 | `[]` | `(self) -> None` | `on_open_ai_prompt_settings` / `_MTL_DRAWER_ENGINE_ORDER` | **EXTRACT** (toggles docked MTL tab via `self._toggle_side_drawer("mtl")`) |

#### Group B — Docked MTL Drawer: Tab UI, Dialogue Mode & Shared Queue Polling (`L11944–L12769`, `16` methods, `826` lines)
| Method | Lines | Count | Decorators | Signature | Neighbors (`prev` / `next`) | Disposition & Notes |
|---|---|---|---|---|---|---|
| `_build_mtl_tab` | `L11944–L12034` | 91 | `[]` | `(self, parent: tk.Frame) -> None` | `_MTL_GLOBE_URLS` / `_build_mtl_all_script_pane` | **EXTRACT*** (Requires authorized 1-line update to `tests/test_mod_08_ui_mixins_side_drawer_extract.py:115`; see Section 4.1) |
| `_build_mtl_all_script_pane` | `L12036–L12185` | 150 | `[]` | `(self, parent: tk.Frame) -> None` | `_build_mtl_tab` / `_apply_mtl_all_script_theme_tags` | **EXTRACT** (creates `var_mtl_all_engine` with `master=self`) |
| `_apply_mtl_all_script_theme_tags` | `L12187–L12208` | 22 | `[]` | `(self) -> None` | `_build_mtl_all_script_pane` / `_set_mtl_drawer_mode` | **EXTRACT** (static 5 status tags + theme fg/bg) |
| `_set_mtl_drawer_mode` | `L12210–L12252` | 43 | `[]` | `(self, mode: str) -> None` | `_apply_mtl_all_script_theme_tags` / `_set_mtl_drawer_engine_enabled` | **EXTRACT** |
| `_set_mtl_drawer_engine_enabled` | `L12254–L12261` | 8 | `[]` | `(self, engine_name: str, enabled: bool) -> None` | `_set_mtl_drawer_mode` / `_on_mtl_drawer_engine_toggled` | **EXTRACT** |
| `_on_mtl_drawer_engine_toggled` | `L12263–L12268` | 6 | `[]` | `(self, engine_name: str) -> None` | `_set_mtl_drawer_engine_enabled` / `_rebuild_mtl_drawer_cards` | **EXTRACT** |
| `_rebuild_mtl_drawer_cards` | `L12270–L12415` | 146 | `[]` | `(self) -> None` | `_on_mtl_drawer_engine_toggled` / `_on_mtl_globe_open` | **EXTRACT** |
| `_on_mtl_globe_open` | `L12417–L12437` | 21 | `[]` | `(self, engine_name: str) -> None` | `_rebuild_mtl_drawer_cards` / `_get_mtl_drawer_active_box` | **EXTRACT** |
| `_get_mtl_drawer_active_box` | `L12439–L12446` | 8 | `[]` | `(self) -> Optional[Tuple[int, Box]]` | `_on_mtl_globe_open` / `_refresh_mtl_drawer_box` | **EXTRACT** |
| `_refresh_mtl_drawer_box` | `L12448–L12504` | 57 | `[]` | `(self) -> None` | `_get_mtl_drawer_active_box` / `_mtl_drawer_cache_put` | **EXTRACT** |
| `_mtl_drawer_cache_put` | `L12506–L12511` | 6 | `[]` | `(self, engine_name: str, src_hash: str, result: str) -> None` | `_refresh_mtl_drawer_box` / `_on_mtl_drawer_refresh_all` | **EXTRACT** |
| `_on_mtl_drawer_refresh_all` | `L12513–L12551` | 39 | `[]` | `(self) -> None` | `_mtl_drawer_cache_put` / `_on_mtl_drawer_refresh_engine` | **EXTRACT** |
| `_on_mtl_drawer_refresh_engine` | `L12553–L12555` | 3 | `[]` | `(self, engine_name: str) -> None` | `_on_mtl_drawer_refresh_all` / `_dispatch_mtl_drawer_engine` | **EXTRACT** |
| `_dispatch_mtl_drawer_engine` | `L12557–L12612` | 56 | `[]` | `(self, engine_name: str, bypass_cache: bool = False) -> None` | `_on_mtl_drawer_refresh_engine` / `_poll_mtl_drawer_queue` | **EXTRACT** (dispatches `translate_async` via `ui.legacy_seam`, schedules `self.after(50, ...)`) |
| `_poll_mtl_drawer_queue` | `L12614–L12715` | 102 | `[]` | `(self) -> None` | `_dispatch_mtl_drawer_engine` / `_on_mtl_drawer_apply_engine` | **EXTRACT** (UI-thread-only queue consumer; zero AST/Undo mutation) |
| `_on_mtl_drawer_apply_engine` | `L12717–L12769` | 53 | `[]` | `(self, engine_name: str) -> bool` | `_poll_mtl_drawer_queue` / `_is_mtl_empty_or_punct` | **KEEP** (Kernel AST `inject_box` + `BoxEditDelta` + `_modified_boxes` mutation) |

#### Group C — Docked MTL Drawer: All Script Mode Helpers & Batch Orchestration (`L12775–L13398`, `14` methods, `624` lines)
| Method | Lines | Count | Decorators | Signature | Neighbors (`prev` / `next`) | Disposition & Notes |
|---|---|---|---|---|---|---|
| `_is_mtl_empty_or_punct` | `L12775–L12782` | 8 | `['@staticmethod']` | `(text: str) -> bool` | `_on_mtl_drawer_apply_engine` / `_mtl_all_ctx_key` | **EXTRACT** |
| `_mtl_all_ctx_key` | `L12784–L12786` | 3 | `[]` | `(self, box_uid: Any, engine_name: Optional[str] = None) -> Tuple[str, int, Any, str]` | `_is_mtl_empty_or_punct` / `_find_box_index_by_uid` | **EXTRACT** |
| `_find_box_index_by_uid` | `L12788–L12795` | 8 | `[]` | `(self, box_uid: Any) -> Optional[Tuple[int, Box]]` | `_mtl_all_ctx_key` / `_flush_mtl_all_scratchpad` | **EXTRACT** |
| `_flush_mtl_all_scratchpad` | `L12797–L12812` | 16 | `[]` | `(self) -> None` | `_find_box_index_by_uid` / `_load_mtl_all_scratchpad` | **EXTRACT** |
| `_load_mtl_all_scratchpad` | `L12814–L12855` | 42 | `[]` | `(self, force_text: Optional[str] = None) -> None` | `_flush_mtl_all_scratchpad` / `_cancel_mtl_all_batch` | **EXTRACT** |
| `_cancel_mtl_all_batch` | `L12857–L12894` | 38 | `[]` | `(self) -> None` | `_load_mtl_all_scratchpad` / `_on_mtl_all_engine_changed` | **KEEP** (Worker-pool shutdown + `threading.Event.set()` + `after_cancel`; paired with `_on_mtl_all_script_translate_all` and teardown/lifecycle) |
| `_on_mtl_all_engine_changed` | `L12896–L12899` | 4 | `[]` | `(self, _event=None) -> None` | `_cancel_mtl_all_batch` / `_on_mtl_all_list_click` | **EXTRACT** |
| `_on_mtl_all_list_click` | `L12901–L12921` | 21 | `[]` | `(self, event: tk.Event) -> str` | `_on_mtl_all_engine_changed` / `_refresh_mtl_all_script_view` | **EXTRACT** |
| `_refresh_mtl_all_script_view` | `L12923–L13006` | 84 | `[]` | `(self, preserve_scroll: bool = False) -> None` | `_on_mtl_all_list_click` / `_dispatch_mtl_all_box` | **EXTRACT** |
| `_dispatch_mtl_all_box` | `L13008–L13056` | 49 | `[]` | `(self, box_idx: int, box: Box, eng: str, bypass_cache: bool = False) -> bool` | `_refresh_mtl_all_script_view` / `_on_mtl_all_script_refresh_selected` | **EXTRACT** (dispatches `translate_async` via `ui.legacy_seam`, schedules `self.after(50, ...)`) |
| `_on_mtl_all_script_refresh_selected` | `L13058–L13074` | 17 | `[]` | `(self) -> None` | `_dispatch_mtl_all_box` / `_on_mtl_all_script_apply_selected` | **EXTRACT** |
| `_on_mtl_all_script_apply_selected` | `L13076–L13126` | 51 | `[]` | `(self) -> bool` | `_on_mtl_all_script_refresh_selected` / `_on_mtl_all_script_translate_all` | **KEEP** (Kernel AST `inject_box` + `BoxEditDelta` + `_modified_boxes` mutation) |
| `_on_mtl_all_script_translate_all` | `L13128–L13319` | 192 | `[]` | `(self) -> None` | `_on_mtl_all_script_apply_selected` / `_on_mtl_all_script_apply_all` | **KEEP** (Worker pool `_DaemonMTLPool` + `MisoraMTLDispatcher` thread + `Semaphore(8)` + `_ORIG_TRANSLATE_ASYNC` sentinel) |
| `_on_mtl_all_script_apply_all` | `L13321–L13398` | 78 | `[]` | `(self) -> int` | `_on_mtl_all_script_translate_all` / `on_translate_current_box` | **KEEP** (`undo_journal.begin_batch`/`end_batch` + AST `inject_box` + `BoxEditDelta` + `_modified_boxes`) |

#### Group D — Single-Box F8 & Batch Modal MTL Triggers (`L13400–L13562`, `3` methods, `163` lines)
| Method | Lines | Count | Decorators | Signature | Neighbors (`prev` / `next`) | Disposition & Notes |
|---|---|---|---|---|---|---|
| `on_translate_current_box` | `L13400–L13446` | 47 | `[]` | `(self) -> None` | `_on_mtl_all_script_apply_all` / `_poll_mtl_queue` | **KEEP** (F8 single-box kernel trigger; `test_s2_dirty_contract.py:523` patches `misora_s2.translate_async` outside `sys.modules["misora"]`) |
| `_poll_mtl_queue` | `L13448–L13555` | 108 | `[]` | `(self) -> None` | `on_translate_current_box` / `on_batch_translate` | **KEEP** (F8 single-box AST `inject_box` + `BoxEditDelta` + `_modified_boxes` + queue polling) |
| `on_batch_translate` | `L13557–L13562` | 6 | `[]` | `(self) -> None` | `_poll_mtl_queue` / `on_copy_ai_prompt` | **KEEP** (modal `BatchTranslateDialog` launcher) |

#### Scattered MTL-Related Methods Outside `L11915–L13562` (`KEEP` in `misora.py`)
- `__init__` (`L393–L802`, MTL state init `L447, L582–L611, L658–L662, L697`) — **KEEP**.
- `_teardown_app_resources` (`L999–L1155`, MTL cancel/timers/TkVars `L1025–L1029, L1043–L1044, L1147–L1150`) — **KEEP**.
- `_load_user_prefs` (`L1275–L1426`, `L1375, L1390–L1402`) & `_save_user_prefs` (`L1428–L1518`, `L1462, L1472`) — **KEEP**.
- `_apply_theme_and_fonts_live` (`L1600–L1963`, calls `_apply_mtl_all_script_theme_tags` at `L1947–L1948`) — **KEEP**.
- `_on_misora_shortcut` (`L3603–L3727`, `L3684`) & `_bind_shortcuts` (`L3888–L3947`, `L3926, L3947`) — **KEEP**.
- `open_file` (`L4116–L4401`, `L4243–L4244`), `_update_views` (`L4403–L4599`, `L4451, L4474, L4595`), `_prune_document_caches` (`L11391–L11478`, `L11444–L11474`), `close_file` (`L11519–L11601`, `L11552–L11553`), `_close_all_documents_without_prompt` (`L11628–L11670`, `L11630–L11631`), `save_project` (`L11695–L11752`, `L11701–L11702`) — **KEEP**.
- `on_copy_ai_prompt` (`L13564–L13597`, `L13572–L13573`) — **KEEP** (CSIF clipboard export, not MTL Drawer).

### 2.4 Explicit Kernel & Threading Boundary Audit (CRITICAL)

Every candidate method that directly mutates `StoryDocument`, `undo_journal`, `_modified_boxes`, checks `is_box_locked`, or manages worker threads/pools/queues:

| Method | `inject_box` | `undo_journal` | `_modified_boxes` | `is_box_locked` | Threading / Pool / `translate_async` / Queue | Risk & Disposition |
|---|---|---|---|---|---|---|
| `_dispatch_mtl_drawer_engine` | No | No | No | No | `translate_async(...)` (`L12604`) into `_mtl_drawer_queue`; `self.after(50, ...)` (`L12612`) | Low — **EXTRACT** (must resolve `translate_async`, `MTLConfig`, `_get_box_uid`, `_hash_mtl_source` via `ui.legacy_seam`) |
| `_poll_mtl_drawer_queue` | No | No | No | No | Reads `self._mtl_drawer_queue.get_nowait()` (`L12622`); `self.after(50, ...)` (`L12715`) | Low — **EXTRACT** (UI-thread-only drawer state/widget updates; zero AST/Undo mutation; must resolve `_get_box_uid`, `_hash_mtl_source` via `ui.legacy_seam`) |
| `_on_mtl_drawer_apply_engine` | `self.current_doc.inject_box` (`L12743`) | `self.undo_journal.record(BoxEditDelta(...))` (`L12750`) | `self._modified_boxes.add` (`L12764`) | `self.is_box_locked` (`L12726`) | None | **HIGH (Kernel Mutation)** — **KEEP** in `misora.py` (all 6 existing mixins have 0 `inject_box`/`undo_journal.record`/`_modified_boxes` mutations) |
| `_cancel_mtl_all_batch` | No | No | No | No | `cancel_ev.set()` (`L12871`), `executor.shutdown(wait=False, cancel_futures=True)` (`L12877`), `self.after_cancel` (`L12889`) | **MEDIUM (Pool Lifecycle)** — **KEEP** in `misora.py` alongside `_on_mtl_all_script_translate_all` and `_teardown_app_resources` |
| `_refresh_mtl_all_script_view` | No | No | No | `self.is_box_locked` (`L12968`, read-only badge) | None | Low — **EXTRACT** (matches `AllScriptViewMixin:621` read-only lock check) |
| `_dispatch_mtl_all_box` | No | No | No | `self.is_box_locked` (`L13014`, pre-flight guard) | `translate_async(...)` (`L13047`) into `_mtl_drawer_queue`; `self.after(50, ...)` (`L13055`) | Low — **EXTRACT** (must resolve `translate_async`, `MTLConfig`, `_get_box_uid`, `_hash_mtl_source` via `ui.legacy_seam`) |
| `_on_mtl_all_script_refresh_selected` | No | No | No | `self.is_box_locked` (`L13069`, pre-flight guard) | Delegates to `self._dispatch_mtl_all_box` (`L13073`) | Low — **EXTRACT** |
| `_on_mtl_all_script_apply_selected` | `doc.inject_box` (`L13100`) | `self.undo_journal.record(BoxEditDelta(...))` (`L13107`) | `self._modified_boxes.add` (`L13121`) | `self.is_box_locked` (`L13089`) | None | **HIGH (Kernel Mutation)** — **KEEP** in `misora.py` |
| `_on_mtl_all_script_translate_all` | No | No | No | `self.is_box_locked` (`L13139, L13169`) | `translate_async is not _ORIG_TRANSLATE_ASYNC` (`L13192`), `MTLEngine` (`L13218`), `_DaemonMTLPool(max_workers=3)` (`L13288`), `threading.Semaphore(8)` (`L13193`), `threading.Thread(..., name="MisoraMTLDispatcher", daemon=True)` (`L13315`), `self.after(50, ...)` (`L13317`) | **HIGH (Worker Pool & `_ORIG_TRANSLATE_ASYNC` Sentinel)** — **KEEP** in `misora.py` |
| `_on_mtl_all_script_apply_all` | `doc.inject_box` (`L13367`) | `begin_batch` (`L13354`), `record(BoxEditDelta(...))` (`L13372`), `end_batch` (`L13389`) | `self._modified_boxes.add` (`L13386`) | `self.is_box_locked` (`L13333, L13361`) | None | **HIGH (Batch Kernel Mutation)** — **KEEP** in `misora.py` |
| `on_translate_current_box` | No | No | No | `self.is_box_locked` (`L13408`) | `translate_async(...)` (`L13438`) into `_mtl_queue`; `self.after(50, self._poll_mtl_queue)` (`L13446`) | **HIGH (`misora_s2` Seam & Single-Box Kernel)** — **KEEP** in `misora.py` |
| `_poll_mtl_queue` | `self.current_doc.inject_box` (`L13510`) | `self.undo_journal.record(BoxEditDelta(...))` (`L13514`) | `self._modified_boxes.add` (`L13528`) | `self.is_box_locked` (`L13494`) | Reads `self._mtl_queue.get_nowait()` (`L13456`); `self.after(50, ...)` (`L13555`) | **HIGH (Kernel Mutation + F8 Queue)** — **KEEP** in `misora.py` |

**Why `test_p3_s11_mtl_threading.py` vs `test_s2_dirty_contract.py` favors keeping `on_translate_current_box` in `misora.py`:**
- `tests/test_p3_s11_mtl_threading.py:103–112` calls `getattr(misora.MisoraApp, "on_translate_current_box", None)` and `inspect.getsource(method)` first (falling back to AST scan of `misora.py` only if not found), so moving `on_translate_current_box` would NOT break `test_p3_s11_mtl_threading.py`.
- **HOWEVER**, `tests/test_s2_dirty_contract.py:28–31, 523` loads `misora.py` via `importlib.util.spec_from_file_location("misora_s2", ...)` into `sys.modules["misora_s2"]` (NOT `sys.modules["misora"]`), and runs `with patch.object(misora, "translate_async", side_effect=fake_translate_async): self.app.on_translate_current_box()`. Because `ui/legacy_seam.py:_get_legacy_host_module()` only checks `sys.modules.get("misora")` and `sys.modules.get("__main__")`, moving `on_translate_current_box` out of `misora.py` would fail to intercept `misora_s2.translate_async` unless `ui/legacy_seam.py` were modified. Keeping `on_translate_current_box` and `_poll_mtl_queue` in `misora.py` completely avoids touching `ui/legacy_seam.py` or `test_s2_dirty_contract.py`.

**Summary of Disposition (`26` EXTRACT / `10` KEEP + `4` class constants MOVED):**
- **Extract to `ui/mixins/mtl_drawer.py` (`MtlDrawerMixin`, `26` methods + `4` class constants):**
  - `on_open_translator_assistant`
  - `_MTL_DRAWER_ENGINE_ORDER`, `_MTL_DRAWER_PAID_ENGINES`, `_MTL_DRAWER_CACHE_MAX`, `_MTL_GLOBE_URLS`
  - `_build_mtl_tab`, `_build_mtl_all_script_pane`, `_apply_mtl_all_script_theme_tags`, `_set_mtl_drawer_mode`, `_set_mtl_drawer_engine_enabled`, `_on_mtl_drawer_engine_toggled`, `_rebuild_mtl_drawer_cards`, `_on_mtl_globe_open`, `_get_mtl_drawer_active_box`, `_refresh_mtl_drawer_box`, `_mtl_drawer_cache_put`, `_on_mtl_drawer_refresh_all`, `_on_mtl_drawer_refresh_engine`, `_dispatch_mtl_drawer_engine`, `_poll_mtl_drawer_queue`
  - `_is_mtl_empty_or_punct`, `_mtl_all_ctx_key`, `_find_box_index_by_uid`, `_flush_mtl_all_scratchpad`, `_load_mtl_all_scratchpad`, `_on_mtl_all_engine_changed`, `_on_mtl_all_list_click`, `_refresh_mtl_all_script_view`, `_dispatch_mtl_all_box`, `_on_mtl_all_script_refresh_selected`
- **Prerequisite Allowlist Check for `_build_mtl_tab`:** `tests/test_mod_08_ui_mixins_side_drawer_extract.py:115` explicitly checks `self.assertIn("_build_mtl_tab", misora.MisoraApp.__dict__)`. `MOD-12` MUST either include `tests/test_mod_08_ui_mixins_side_drawer_extract.py` in its authorized file allowlist to update line 115 (mirroring `MOD-07`'s authorized update to `test_mod_06`), OR keep `_build_mtl_tab` in `misora.py` (`25` EXTRACT / `11` KEEP).
- **Keep in `misora.py` (`10` methods):** `on_open_mtl_settings`, `on_open_ai_prompt_settings`, `_on_mtl_drawer_apply_engine`, `_cancel_mtl_all_batch`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_translate_all`, `_on_mtl_all_script_apply_all`, `on_translate_current_box`, `_poll_mtl_queue`, `on_batch_translate`.

### 2.5 Superclass, Alias & Collision Audit
- **`super()` calls across all 36 candidates:** `0` (`[]`).
- **Collisions with existing mixins (`ChromeMixin`, `PanelsMixin`, `SideDrawerMixin`, `SpeakerAutocompleteMixin`, `AllScriptViewMixin`, `ShellIntegrationMixin`):** `0`.
- **Collisions with `tk.Tk`, `tk.Misc`, `tk.Wm`:** `0`.
- **Expected `MisoraApp` MRO after `MOD-12`:** `(ChromeMixin, PanelsMixin, SideDrawerMixin, SpeakerAutocompleteMixin, AllScriptViewMixin, ShellIntegrationMixin, MtlDrawerMixin, tk.Tk)`.

---

## 3. Exhaustive Free-Global, Import, Timer & State Dependency Map

### 3.1 Module-Level Globals / Imports Referenced in Candidate Methods

For the **26 EXTRACT methods** (and noted separately for the 10 KEEP methods):

| Symbol | Canonical Origin Module | Used in EXTRACT Methods? | Used in KEEP Methods? | `ui.legacy_seam` Required in `MtlDrawerMixin`? |
|---|---|---|---|---|
| `tk` | `tkinter` (stdlib) | Yes (`_build_mtl_tab`, `_build_mtl_all_script_pane`, `_load_mtl_all_scratchpad`, `_on_mtl_all_list_click`, `_rebuild_mtl_drawer_cards`, `_refresh_mtl_all_script_view`, `_refresh_mtl_drawer_box`, `_dispatch_mtl_drawer_engine`, `_poll_mtl_drawer_queue`) | Yes (`_cancel_mtl_all_batch`) | No (direct `import tkinter as tk`; `all_script_view` / `side_drawer` check `is` on `tk` or direct import) |
| `ttk` | `tkinter.ttk` (stdlib) | Yes (`_build_mtl_tab`, `_build_mtl_all_script_pane`, `_rebuild_mtl_drawer_cards`) | No | No |
| `messagebox` | `tkinter.messagebox` (stdlib) | Yes (`_on_mtl_drawer_refresh_all` `L12538`) | Yes (`_on_mtl_all_script_translate_all`, `on_batch_translate`) | **YES** (`resolve_legacy_symbol("messagebox", messagebox)` — `test_p3_s20:131` patches `misora.messagebox.askyesno`) |
| `webbrowser` | `webbrowser` (stdlib) | Yes (`_on_mtl_globe_open` `L12435`) | No | **YES** (`resolve_legacy_symbol("webbrowser", webbrowser)` — `test_v15_s11d:545` patches `misora.webbrowser.open`) |
| `queue` | `queue` (stdlib) | Yes (`_poll_mtl_drawer_queue` `L12711`) | Yes (`_on_mtl_all_script_translate_all`, `_poll_mtl_queue`) | No |
| `Path` | `pathlib.Path` (stdlib) | Yes (`_poll_mtl_drawer_queue` `L12648`) | No | No |
| `Any, Dict, List, Optional, Tuple` | `typing` (stdlib) | Yes (annotations; `from __future__ import annotations`) | Yes | No |
| `best_contrast_fg` | `ui.theme_utils` | Yes (`_build_mtl_all_script_pane` `L12039`, `_apply_mtl_all_script_theme_tags` `L12192–L12193`, `_rebuild_mtl_drawer_cards` `L12280`) | No | **YES** (`resolve_legacy_callable("best_contrast_fg", best_contrast_fg)`) |
| `create_tooltip` | `ui.widgets` | Yes (`_build_mtl_tab`, `_build_mtl_all_script_pane`, `_rebuild_mtl_drawer_cards`) | No | **YES** (`resolve_legacy_callable("create_tooltip", create_tooltip)`) |
| `MTLConfig` | `core.mtl_engine` | Yes (`_dispatch_mtl_drawer_engine` `L12590`, `_dispatch_mtl_all_box` `L13033`) | Yes (`_on_mtl_all_script_translate_all`) | **YES** (`resolve_legacy_symbol("MTLConfig", MTLConfig)`) |
| `translate_async` | `core.mtl_engine` | Yes (`_dispatch_mtl_drawer_engine` `L12604`, `_dispatch_mtl_all_box` `L13047`) | Yes (`_on_mtl_all_script_translate_all`, `on_translate_current_box`) | **YES** (`resolve_legacy_callable("translate_async", translate_async)` — `test_p3_s20:132, 201` & `test_p3_s21:197` patch `misora.translate_async`) |
| `_get_box_uid` | `misora` (legacy helper `L316–L325`; fallback mirrors `ui/mixins/all_script_view.py:12–21`) | Yes (`_refresh_mtl_drawer_box`, `_dispatch_mtl_drawer_engine`, `_poll_mtl_drawer_queue`, `_find_box_index_by_uid`, `_refresh_mtl_all_script_view`, `_dispatch_mtl_all_box`) | Yes (`_on_mtl_drawer_apply_engine`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_translate_all`, `_on_mtl_all_script_apply_all`, `on_translate_current_box`, `_poll_mtl_queue`) | **YES** (`resolve_legacy_callable("_get_box_uid", _fallback_get_box_uid)` — `test_stab_w0_03:92, 152` patches `misora._get_box_uid`) |
| `_hash_mtl_source` | `misora` (legacy helper `L328–L330`; fallback mirrors `ui/dialogs/mtl.py:50–52`) | Yes (`_refresh_mtl_drawer_box`, `_on_mtl_drawer_refresh_all`, `_dispatch_mtl_drawer_engine`, `_poll_mtl_drawer_queue`, `_load_mtl_all_scratchpad`, `_refresh_mtl_all_script_view`, `_dispatch_mtl_all_box`) | Yes (`_on_mtl_all_script_translate_all`, `_on_mtl_all_script_apply_all`, `on_translate_current_box`, `_poll_mtl_queue`) | **YES** (`resolve_legacy_callable("_hash_mtl_source", _fallback_hash_mtl_source)`) |
| `Box` | `core.story_ast` | Type annotations only (`_get_mtl_drawer_active_box`, `_find_box_index_by_uid`, `_dispatch_mtl_all_box`) | No | No (`TYPE_CHECKING` or `from core.story_ast import Box`) |
| `threading` | `threading` (stdlib) | **No** (not used in EXTRACT set) | Yes (`_on_mtl_all_script_translate_all`) | N/A (stays in `misora.py`) |
| `_ORIG_TRANSLATE_ASYNC` | `misora` (`L204`) | **No** | Yes (`_on_mtl_all_script_translate_all`) | N/A (stays in `misora.py`) |
| `MTLEngine` | `core.mtl_engine` | **No** | Yes (`_on_mtl_all_script_translate_all`) | N/A (stays in `misora.py`) |
| `BoxEditDelta` | `core.undo_journal` | **No** | Yes (`_on_mtl_drawer_apply_engine`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_apply_all`, `_poll_mtl_queue`) | N/A (stays in `misora.py`) |
| `MTLSettingsDialog`, `AIPromptSettingsDialog`, `BatchTranslateDialog` | `ui.dialogs.mtl` | **No** | Yes (`on_open_mtl_settings`, `on_open_ai_prompt_settings`, `on_batch_translate`) | N/A (stay in `misora.py`) |

*(Note: AST scan also flagged lambda parameter `e` in `L12030` due to scope helper; it is a local lambda parameter, not a global.)*

### 3.2 Tk Variables (`tk.*Var`) Created or Referenced

| Attribute / Dict | Creation Site | `master=` Argument | Referenced in Candidates | `_TK_VAR_ATTRS` & `_teardown_app_resources()` Cross-Check |
|---|---|---|---|---|
| `self.var_mtl_all_engine` | `_build_mtl_all_script_pane` (`L12056`: `tk.StringVar(master=self, value=default_eng)`) | `master=self` (PASS) | `L12056, L12059, L12676–L12677, L12785, L12820, L12936, L13072, L13134, L13329` | Listed in `MisoraApp._TK_VAR_ATTRS` (`L994`); set to `None` in `_teardown_app_resources()` (`L1144–L1146`) |
| `self._mtl_drawer_engine_vars` | `MisoraApp.__init__` (`L596–L600`: `tk.BooleanVar(master=self, value=enabled)`) | `master=self` (PASS) | `L12258–L12259, L12264` (read/`.get()`/`.set()`) | Cleared via `for container in ("var_log_categories", "_theme_hex_vars", "_mtl_drawer_engine_vars"): c.clear()` in `_teardown_app_resources()` (`L1147–L1150`) |

### 3.3 Timers (`after` / `after_idle` / `after_cancel`), Queues & Threads

- **`after_idle()` calls:** **ZERO (`0`)** across all 36 candidate methods (both EXTRACT and KEEP).
- **`after()` / `after_cancel()` calls:**
  - `self.after(50, self._poll_mtl_drawer_queue)` (`L12612`, `L12715`, `L13055`, `L13317`) → stored in `self._mtl_drawer_poll_id`.
  - `self.after_cancel(self._mtl_drawer_poll_id)` (`L12889` inside `_cancel_mtl_all_batch`).
  - `self.after(50, self._poll_mtl_queue)` (`L13446`, `L13555`) → stored in `self._mtl_poll_job`.
- **Queues & Threads:**
  - `self._mtl_drawer_queue: queue.Queue` (`__init__` `L582`): unbounded queue used by `_dispatch_mtl_drawer_engine`, `_dispatch_mtl_all_box`, `_on_mtl_all_script_translate_all`, `_poll_mtl_drawer_queue`, `_cancel_mtl_all_batch`.
  - `self._mtl_queue: queue.Queue` (`__init__` `L658`): used by `on_translate_current_box`, `_poll_mtl_queue`.
  - `_DaemonMTLPool(max_workers=3)` + `threading.Semaphore(8)` + `threading.Thread(..., name="MisoraMTLDispatcher", daemon=True)` (`_on_mtl_all_script_translate_all` `L13193–L13315`), cancelled via `self._mtl_all_batch_cancel` (`threading.Event`) and `self._mtl_all_executor.shutdown(wait=False, cancel_futures=True)`.
- **Teardown & Exit Cross-Check (`_teardown_app_resources` `L999–L1155`, `_on_app_exit` `L917–L984`):**
  - `_on_app_exit()` sweeps `self.tk.call("after", "info")` (`L955–L962`) before `self.destroy()`.
  - `_teardown_app_resources()` calls `self._cancel_mtl_all_batch()` (`L1025–L1029`), sweeps `after info` (`L1032–L1039`), cancels both `"_mtl_poll_job"` (`L1043`) and `"_mtl_drawer_poll_id"` (`L1044`), and clears `_TK_VAR_ATTRS` + `_mtl_drawer_engine_vars` (`L1144–L1150`).

### 3.4 `self.<attr>` Reads/Writes, Outbound Calls & Inbound Callers (for the `26` EXTRACT Methods)

#### `self.<attr>` Writes (`MtlDrawerMixin`)
- UI widgets / TkVar: `self.btn_mtl_mode_dialogue`, `self.btn_mtl_mode_all_script`, `self.ico_refresh`, `self.btn_mtl_refresh_all`, `self._mtl_dialogue_ctx_bar`, `self.lbl_mtl_box_info`, `self.lbl_mtl_source_preview`, `self._mtl_dialogue_wrap`, `self._mtl_drawer_canvas`, `self.mtl_cards_body`, `self.mtl_all_script_frame`, `self.var_mtl_all_engine`, `self.cmb_mtl_all_engine`, `self.btn_mtl_all_refresh_sel`, `self.btn_mtl_all_apply_sel`, `self.btn_mtl_all_translate`, `self.btn_mtl_all_apply_all`, `self.txt_mtl_all_list`, `self.lbl_mtl_all_scratch_hdr`, `self.txt_mtl_all_scratchpad`.
- State / timers / caches: `self._mtl_drawer_mode`, `self._mtl_drawer_active_context`, `self._mtl_drawer_req_seq`, `self._mtl_single_pending`, `self._mtl_drawer_poll_id`, `self._mtl_all_last_ctx`, `self._mtl_all_selected_uid`, `self._mtl_all_block_ranges`.

#### `self.<attr>` Reads (`MtlDrawerMixin`)
- Class constants: `_MTL_DRAWER_ENGINE_ORDER`, `_MTL_DRAWER_PAID_ENGINES`, `_MTL_DRAWER_CACHE_MAX`, `_MTL_GLOBE_URLS`.
- MisoraApp state: `theme`, `mtl_config`, `xuat_entries`, `current_doc`, `current_file_path`, `current_box_idx`, `is_box0_active`, `open_documents`, `_destroyed`.
- Drawer state: `_mtl_drawer_mode`, `_mtl_drawer_enabled_engines`, `_mtl_drawer_engine_vars`, `_mtl_drawer_cards`, `_mtl_drawer_cache`, `_mtl_drawer_active_context`, `_mtl_drawer_req_seq`, `_mtl_drawer_latest_seq`, `_mtl_drawer_queue`, `_mtl_drawer_poll_id`, `_mtl_single_pending`, `_mtl_batch_pending`, `_mtl_all_batch_gen`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_all_errors`, `_mtl_all_selected_uid`, `_mtl_all_block_ranges`, `_mtl_all_last_ctx`.
- Callback references (`self.<method>` passed to widgets/timers): `_on_mtl_all_engine_changed`, `_on_mtl_all_list_click`, `_on_mtl_all_script_refresh_selected`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_translate_all`, `_on_mtl_all_script_apply_all`, `_on_mtl_drawer_refresh_all`, `_poll_mtl_drawer_queue`.

#### Outbound `self.<method>()` Calls from `MtlDrawerMixin` into `MisoraApp` / Existing Mixins
- `self.get_icon` (`MisoraApp` `L853`)
- `self.safe_clipboard_set` (`MisoraApp` `L869`)
- `self.is_box_locked` (`MisoraApp` `L7566`)
- `self._save_user_prefs` (`MisoraApp` `L1428`)
- `self._is_widget_packed` (`MisoraApp` `L2711`)
- `self._tag_role` (`MisoraApp` `L1546`)
- `self._toggle_side_drawer` (`SideDrawerMixin`)
- `self.show_toast` (`ChromeMixin`)
- `self._cancel_mtl_all_batch` (`MisoraApp` KEEP)
- `self.after`, `self.winfo_exists` (`tk.Tk` / `tk.Misc`)

*(Note: Inbound calls from KEEP methods `_on_mtl_drawer_apply_engine`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_translate_all`, `_on_mtl_all_script_apply_all`, `_cancel_mtl_all_batch` into `MtlDrawerMixin` resolve seamlessly on `self` via MRO: `_get_mtl_drawer_active_box`, `_flush_mtl_all_scratchpad`, `_find_box_index_by_uid`, `_mtl_all_ctx_key`, `_is_mtl_empty_or_punct`, `_refresh_mtl_all_script_view`, `_poll_mtl_drawer_queue`, `_MTL_DRAWER_PAID_ENGINES`.)*

#### Inbound Callers into `MtlDrawerMixin` from Outside
- **From `misora.py`:**
  - `MisoraApp.__init__` (`L594, L597`): `self._MTL_DRAWER_ENGINE_ORDER`
  - `MisoraApp._apply_theme_and_fonts_live` (`L1947–L1948`): `self._apply_mtl_all_script_theme_tags()`
  - `MisoraApp._on_misora_shortcut` (`L3684`) & `_bind_shortcuts` (`L3926`): `self.on_open_translator_assistant()`
  - `MisoraApp._update_views` (`L4451, L4474, L4595`): `self._refresh_mtl_drawer_box()`
- **From `ui/mixins/`:**
  - `SideDrawerMixin._build_side_drawer` (`ui/mixins/side_drawer.py:238`): `self._build_mtl_tab(self.tab_mtl_frame)`
  - `SideDrawerMixin._switch_side_drawer_tab` (`ui/mixins/side_drawer.py:598`): `self._refresh_mtl_drawer_box()`
  - `AllScriptViewMixin._on_toggle_continuous_view` (`ui/mixins/all_script_view.py:253–254`): `self._set_mtl_drawer_mode(...)`
  - `AllScriptViewMixin._navigate_to_box` / selection (`ui/mixins/all_script_view.py:995, 1018`): `self._refresh_mtl_drawer_box()`
  - `ChromeMixin._build_menus` (`ui/mixins/chrome.py:446, 466, 470`): `self.on_open_translator_assistant`, `self._MTL_DRAWER_ENGINE_ORDER`, `self._on_mtl_drawer_engine_toggled`
  - `PanelsMixin` (`ui/mixins/panels.py:389`): `self.on_open_translator_assistant`

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

### 4.1 AST / `inspect.getsource` / Source-Scan Tests in `tests/`
| Test File & Line | What It Scans / Asserts | Impact of `MOD-12` (`26` EXTRACT / `10` KEEP) |
|---|---|---|
| `tests/test_mod_08_ui_mixins_side_drawer_extract.py:115–117` | `for name in ("_apply_theme_and_fonts_live", "_apply_styles", "_insert_text_wrapper", "_build_mtl_tab"): self.assertIn(name, misora.MisoraApp.__dict__)` | **BREAKS IF `_build_mtl_tab` MOVES** unless `MOD-12` explicitly authorizes updating line 115 of `test_mod_08_ui_mixins_side_drawer_extract.py` (or `_build_mtl_tab` is kept in `misora.py`). |
| `tests/test_p3_s11_mtl_threading.py:100–138` | `get_function_src("on_translate_current_box", "MisoraApp")` checks `inspect.getsource(getattr(misora.MisoraApp, "on_translate_current_box"))` first; scans for `"after_idle"` | **NO BREAK** (and `on_translate_current_box` is **KEEP** anyway). |
| `tests/test_p3_s20_mtl_drawer_dialogue.py:232–245` | `inspect.getsource(misora.TranslatorAssistantDialog)` checks `_on_translate` / `_on_fetch_all` | **NO BREAK** (`TranslatorAssistantDialog` is in `ui/dialogs/mtl.py`, re-exported by `misora.py`). |
| `tests/test_s2_dirty_contract.py:28–31, 523` | Loads `misora.py` under `sys.modules["misora_s2"]`, patches `misora_s2.translate_async`, calls `self.app.on_translate_current_box()` | **NO BREAK** because `on_translate_current_box` is **KEEP** in `misora.py` (would have broken if extracted via `ui.legacy_seam` without patching `legacy_seam`). |
| `tests/test_v15_s08_release_gate_stress.py:390–400` | AST-parses `misora.py` for `_get_app_version`, `_load_app_version`, `on_about` | **NO BREAK** (all 3 stay in `misora.py`). |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:468–481` | Scans `misora.py + ui/mixins/panels.py` for `get_icon(...)` strings | **NO BREAK** (unrelated icons). |
| `tests/test_mod_06..11_*.py` | Check `MisoraApp.__bases__[-1] is tk.Tk`, MRO `< tk.Tk`, disjointness among extracted mixins, `_TK_VAR_ATTRS`, `_teardown_app_resources()` | **NO BREAK** provided `MtlDrawerMixin` is inserted before `tk.Tk` in `MisoraApp.__bases__` and has zero collisions. |

### 4.2 `mock.patch` / `patch.object` Targets Across `tests/*.py`
- **`misora.translate_async`:**
  - `test_p3_s11_mtl_threading.py:182, 237, 291, 347`
  - `test_p3_s20_mtl_drawer_dialogue.py:132, 201` (calls `_on_mtl_drawer_refresh_all`, `_on_mtl_drawer_refresh_engine` → **requires `ui.legacy_seam`**)
  - `test_p3_s21_mtl_drawer_all_script.py:197` (calls `_on_mtl_all_script_translate_all`)
  - `test_s2_dirty_contract.py:523` (calls `on_translate_current_box`)
- **`misora._get_box_uid`:**
  - `test_stab_w0_03_timer_dialog_hygiene.py:92, 152` (calls `_poll_mtl_drawer_queue` → **requires `ui.legacy_seam`**)
  - `test_mod_10_ui_mixins_all_script_view_extract.py:191`
- **`misora.messagebox.*`:**
  - `test_p3_s20_mtl_drawer_dialogue.py:45–47, 131` (`askyesno` in `_on_mtl_drawer_refresh_all` → **requires `ui.legacy_seam`**)
  - `test_p3_s21_mtl_drawer_all_script.py:59–61`
  - `test_p3_s11_mtl_threading.py:50–54`
  - `test_v15_s01_stability_remediation.py:62–66`, `test_v15_s04_layout_drawer_controls.py:58–60`, `test_v15_s08_release_gate_stress.py:67–69`, `test_v15_s09_core_fixes_54d.py:37–40`, `test_v15_s11d_import_ux_productivity.py:63–67`, `test_v15_s11e_polish_splash_menu_tooltips.py:96–100`, `test_stab_w0_03_timer_dialog_hygiene.py:49–53`
- **`misora.webbrowser.open`:**
  - `test_v15_s11d_import_ux_productivity.py:545` (calls `cards["Google"]["btn_globe"].invoke()` → `_on_mtl_globe_open` → **requires `ui.legacy_seam`**)
- **`misora.MTLEngine` / `misora.MTLEngine.translate` / `core.mtl_engine.MTLEngine.translate`:**
  - `test_p3_s11_mtl_threading.py:378, 425, 480`, `test_s6_threading_decoupling.py:171, 208, 237, 267, 299, 327`, `test_stab_w0_03_timer_dialog_hygiene.py:209, 277`, `test_stab_w1_10_batch_rawbytes_mock_deepcopy.py:208, 233, 245, 262, 296, 353`, `test_v15_s01_stability_remediation.py:228, 486, 497`, `test_v15_s08_release_gate_stress.py:211`

### 4.3 Direct Mentions of Candidate Methods & `_mtl_*` / `_MTL_*` Attributes in `tests/*.py`
- `test_mod_04_ui_dialogs_mtl_extract.py`: `_hash_mtl_source` (`L56, L63`)
- `test_mod_08_ui_mixins_side_drawer_extract.py`: `_build_mtl_tab` (`L115`)
- `test_p3_s11_mtl_threading.py`: `on_translate_current_box` (`L6, L126, L183, L238, L292`), `_poll_mtl_queue` (`L200–L201, L250–L251, L308–L309`)
- `test_p3_s13_ribbon_shortcuts.py`: `on_open_translator_assistant` (`L208, L224`)
- `test_p3_s20_mtl_drawer_dialogue.py`: `on_open_translator_assistant` (`L6, L95`), `_mtl_drawer_cards` (`L108, L117, L142, L219`), `_set_mtl_drawer_engine_enabled` (`L116`), `_on_mtl_drawer_refresh_all` (`L133`), `_on_mtl_drawer_apply_engine` (`L151, L159`), `_on_mtl_drawer_refresh_engine` (`L202`), `_poll_mtl_drawer_queue` (`L216–L217`)
- `test_p3_s21_mtl_drawer_all_script.py`: `_mtl_drawer_mode` (`L115, L230`), `_set_mtl_drawer_mode` (`L178, L229`), `_on_mtl_all_script_translate_all` (`L198`), `_poll_mtl_drawer_queue` (`L202`), `_on_mtl_all_script_apply_all` (`L209`), `_mtl_drawer_cards` (`L231`)
- `test_p3_s22_import_xuat.py`: `_mtl_drawer_mode` (`L364, L367`)
- `test_phase5_mtl_security_preview.py`: `on_translate_current_box` (`L216, L219`)
- `test_s2_dirty_contract.py`: `on_translate_current_box` (`L515, L524, L527`)
- `test_stab_w0_03_timer_dialog_hygiene.py`: `_mtl_all_batch_gen`, `_mtl_batch_pending`, `_mtl_single_pending`, `_mtl_drawer_poll_id`, `_poll_mtl_drawer_queue`, `_cancel_mtl_all_batch`, `_hash_mtl_source`, `_mtl_drawer_queue`, `_mtl_all_results`, `_mtl_drawer_cache`, `_on_mtl_all_script_translate_all` (`L73–L156, L294–L297`)
- `test_stab_w1_08_state_undo_lifecycle_safety.py:114`, `test_stab_w1_09_jpkey_provenance_xuat_clear.py:139`, `test_stab_w1_11_bundle_external_fingerprint.py:215`: mock/stub `app._cancel_mtl_all_batch`
- `test_v15_s01_stability_remediation.py`: `_set_mtl_drawer_mode`, `_on_mtl_all_script_translate_all`, `_on_mtl_all_engine_changed`, `_mtl_all_batch_cancel`, `_poll_mtl_drawer_queue`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_all_errors`, `_mtl_all_req_seqs`, `_mtl_all_selected_uid`, `_mtl_all_last_ctx`, `_mtl_all_block_ranges`, `_mtl_drawer_queue` (`L208–L305`)
- `test_v15_s04_layout_drawer_controls.py`: `_mtl_drawer_cards`, `_mtl_dialogue_eng_bar`, `_mtl_drawer_enabled_engines`, `_mtl_drawer_engine_vars`, `_on_mtl_drawer_engine_toggled`, `_set_mtl_drawer_mode` (`L201, L277, L307–L447`)
- `test_v15_s08_release_gate_stress.py`: `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_all_errors`, `_mtl_all_req_seqs`, `_set_mtl_drawer_mode`, `_on_mtl_all_script_translate_all`, `_cancel_mtl_all_batch`, `_mtl_all_batch_cancel`, `_mtl_all_executor` (`L121–L228, L480`)
- `test_v15_s09_core_fixes_54d.py`: `_set_mtl_drawer_mode`, `_mtl_drawer_cards` (`L592–L597`)
- `test_v15_s11d_import_ux_productivity.py`: `_MTL_DRAWER_ENGINE_ORDER`, `_set_mtl_drawer_engine_enabled`, `on_open_translator_assistant`, `_mtl_drawer_cards` (`L533–L538`)
- `test_v15_s11e_polish_splash_menu_tooltips.py`: `_mtl_drawer_cards`, `_MTL_GLOBE_URLS` (`L177, L728`)

### 4.4 Recommended Targeted Windows Gate Sub-Batches for `MOD-12` (Zero Fixture Dependency)

Exclude all `storydata_1001005.unity3d`-gated suites (`test_misora_core`, `test_misora_ui_integration`, `test_phase1_manual_verification`, `test_phase2_required`, `test_s1_open_file_safety`, `test_s2_dirty_contract`, `test_s8b2_memory_guards`, `test_s9b_replace_all_bundle_safety`). Split remaining suites into isolated `py -3.12 -B -m unittest` sub-batches to stay well below Windows GDI bitmap ceilings:

1. **Sub-batch 1 (All `MOD-*` Architecture & Seam Guards):**
   - `tests.test_mod_12_ui_mixins_mtl_drawer_extract` *(new)*
   - `tests.test_mod_11_ui_mixins_shell_integration_extract`
   - `tests.test_mod_10_ui_mixins_all_script_view_extract`
   - `tests.test_mod_09_ui_mixins_speaker_autocomplete_extract`
   - `tests.test_mod_08_ui_mixins_side_drawer_extract`
   - `tests.test_mod_07_ui_mixins_panels_extract`
   - `tests.test_mod_06_ui_mixins_chrome_extract`
   - `tests.test_mod_05_ui_dialogs_xuat_extract`
   - `tests.test_mod_04_ui_dialogs_mtl_extract`
   - `tests.test_mod_03_ui_dialogs_common_extract`
   - `tests.test_mod_02_ui_widgets_extract`
   - `tests.test_mod_01_ui_foundation_extract`
2. **Sub-batch 2 (MTL Drawer, Threading & Batch Translation Core):**
   - `tests.test_p3_s20_mtl_drawer_dialogue`
   - `tests.test_p3_s21_mtl_drawer_all_script`
   - `tests.test_p3_s11_mtl_threading`
   - `tests.test_s6_threading_decoupling`
   - `tests.test_phase5_mtl_security_preview`
3. **Sub-batch 3 (Lifecycle, Timers, Pool Exit & Cache Pruning):**
   - `tests.test_stab_w0_02_teardown_lifecycle`
   - `tests.test_stab_w0_03_timer_dialog_hygiene`
   - `tests.test_stab_w1_08_state_undo_lifecycle_safety`
   - `tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy`
   - `tests.test_p3_s12_lifecycle_security`
4. **Sub-batch 4 (Drawer UI Controls, Shortcuts, Theme & Stress):**
   - `tests.test_v15_s04_layout_drawer_controls`
   - `tests.test_v15_s01_stability_remediation`
   - `tests.test_v15_s08_release_gate_stress`
   - `tests.test_v15_s09_core_fixes_54d`
   - `tests.test_v15_s11d_import_ux_productivity`
5. **Sub-batch 5 (Polish, Menu, Shortcuts, Import & Grab Safety):**
   - `tests.test_v15_s11e_polish_splash_menu_tooltips`
   - `tests.test_p3_s13_ribbon_shortcuts`
   - `tests.test_p3_s22_import_xuat`
   - `tests.test_p3_s23_dead_code_cleanup`
   - `tests.test_s8a_dialog_grab_safety`

*(Optional non-bundle dirty-contract spot check: `tests.test_s2_dirty_contract` — note its 3 bundle-gated test methods skip when `storydata_1001005.unity3d` is absent, while `on_translate_current_box` dirty-contract assertions run.)*

---

## 5. Final Hygiene Check

- `pre_pyc_count == post_pyc_count == 145` (zero `.pyc` files generated).
- `git status --short --untracked-files=all` inside `D:\Misora-Editor`: empty.
- Zero files created, modified, deleted, committed, or pushed inside `D:\Misora-Editor`.
