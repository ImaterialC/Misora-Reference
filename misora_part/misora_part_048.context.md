# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `48` — lines `23051:1` to `23457:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `top_level` → `top_level`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `6743` (heuristic only)

## Enclosing scope
- `MTLSettingsDialog`

## Declarations overlapping this part
- **MTLSettingsDialog** (class, L23051–L23323)
  - Signature: `class MTLSettingsDialog`
- **MTLSettingsDialog.__init__** (function, L23053–L23210)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `_ReplaceRowProxy.pack`
- **MTLSettingsDialog.__init__._toggle_key** (function, L23122–L23123)
  - Signature: `def _toggle_key():`
  - Calls: `self.ent_deepl_key.config`, `self.var_show_key.get`
- **MTLSettingsDialog._cleanup_and_close** (function, L23212–L23225)
  - Signature: `def _cleanup_and_close(self) -> None:`
  - Calls: `getattr`, `safe_grab_release`, `self.after_cancel`, `self.destroy`, `self.winfo_exists`
  - Called by: `MTLSettingsDialog._on_cancel`, `MTLSettingsDialog._on_close`, `MTLSettingsDialog._on_save`
- **MTLSettingsDialog._on_cancel** (function, L23227–L23228)
  - Signature: `def _on_cancel(self) -> None:`
  - Calls: `MTLSettingsDialog._cleanup_and_close`
- **MTLSettingsDialog._open_ai_prompt** (function, L23230–L23231)
  - Signature: `def _open_ai_prompt(self):`
  - Calls: `self.app.on_open_ai_prompt_settings`
- **MTLSettingsDialog._get_draft_config** (function, L23233–L23252)
  - Signature: `def _get_draft_config(self) -> MTLConfig:`
  - Calls: `MTLConfig`, `float`, `self.var_deepl_key.get`, `self.var_deepl_key.get.strip`, `self.var_deepl_pro.get`, `self.var_engine.get`, `self.var_llm_key.get`, `self.var_llm_key.get.strip`, `self.var_llm_model.get`, `self.var_llm_model.get.strip`, `self.var_llm_url.get`, `self.var_llm_url.get.strip` (+9 more)
  - Called by: `MTLSettingsDialog._on_save`, `MTLSettingsDialog._on_test_connection`
- **MTLSettingsDialog._on_test_connection** (function, L23254–L23273)
  - Signature: `def _on_test_connection(self):`
  - Calls: `MTLSettingsDialog._get_draft_config`, `MTLSettingsDialog._schedule_poll`
- **MTLSettingsDialog._on_test_connection.worker** (function, L23263–L23269)
  - Signature: `def worker():`
  - Calls: `MTLEngine`, `engine.test_connection`, `q.put`
- **MTLSettingsDialog._schedule_poll** (function, L23275–L23283)
  - Signature: `def _schedule_poll(self):`
  - Calls: `self.after`, `self.after_cancel`, `self.winfo_exists`
  - Called by: `MTLSettingsDialog._on_test_connection`, `MTLSettingsDialog._poll_worker_queue`
- **MTLSettingsDialog._poll_worker_queue** (function, L23285–L23303)
  - Signature: `def _poll_worker_queue(self):`
  - Calls: `MTLSettingsDialog._schedule_poll`
- **MTLSettingsDialog._on_close** (function, L23305–L23306)
  - Signature: `def _on_close(self, interactive: bool = True):`
  - Calls: `MTLSettingsDialog._cleanup_and_close`
- **MTLSettingsDialog._on_save** (function, L23308–L23323)
  - Signature: `def _on_save(self):`
  - Calls: `MTLSettingsDialog._cleanup_and_close`, `MTLSettingsDialog._get_draft_config`
- **AIPromptSettingsDialog** (class, L23326–L23455)
  - Signature: `class AIPromptSettingsDialog`
- **AIPromptSettingsDialog.__init__** (function, L23328–L23426)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `_ReplaceRowProxy.pack`
- **AIPromptSettingsDialog._on_cancel** (function, L23428–L23430)
  - Signature: `def _on_cancel(self) -> None:`
  - Calls: `safe_grab_release`, `self.destroy`
- **AIPromptSettingsDialog._reset_default** (function, L23432–L23434)
  - Signature: `def _reset_default(self):`
  - Calls: `self.txt_prompt.delete`, `self.txt_prompt.insert`
- **AIPromptSettingsDialog._copy_prompt_now** (function, L23436–L23438)
  - Signature: `def _copy_prompt_now(self):`
  - Calls: `AIPromptSettingsDialog._apply_settings_to_app`
- **AIPromptSettingsDialog._apply_settings_to_app** (function, L23440–L23444)
  - Signature: `def _apply_settings_to_app(self):`
  - Calls: `self.app._save_user_prefs`, `self.txt_prompt.get`, `self.txt_prompt.get.strip`, `self.var_include_hdr.get`, `self.var_include_spk.get`
  - Called by: `AIPromptSettingsDialog._copy_prompt_now`, `AIPromptSettingsDialog._save_and_close`
- **AIPromptSettingsDialog._save_and_close** (function, L23446–L23455)
  - Signature: `def _save_and_close(self):`
  - Calls: `AIPromptSettingsDialog._apply_settings_to_app`

## Nearby declarations
- Previous: `XuatCleanupDialog._on_close` (L23024–L23045)
- Next: `TranslatorAssistantDialog` (L23458–L23901)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 23027–23050
```text
        self._cancel_async_work()
        self._item_to_cand.clear()
        self._cand_items.clear()
        self.var_duplicate_scope = None  # type: ignore[assignment]
        self.var_linebreak_policy = None  # type: ignore[assignment]
        self.var_archive_strategy = None  # type: ignore[assignment]
        self.var_archive_dir = None  # type: ignore[assignment]
        self.var_archive_ext = None  # type: ignore[assignment]
        self.var_allow_unarchived = None  # type: ignore[assignment]
        self.var_include_applied = None  # type: ignore[assignment]
        safe_grab_release(self)
        try:
            if self.winfo_exists():
                self.destroy()
        except tk.TclError:
            pass
        self._closed = True
        if getattr(self.app, "_xuat_cleanup_dialog", None) is self:
            self.app._xuat_cleanup_dialog = None


# =============================================================================
# Translator Suite Dialogs (#4A, #16, #17)
# =============================================================================
```

### After — source lines 23458–23481
```text
class TranslatorAssistantDialog(tk.Toplevel):
    """
    Dedicated floating Translation Assistant workspace.
    Displays original Japanese, active engine output, comparison cards, and 1-click apply.
    """
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Misora - Translator Assistant")
        self.geometry("620x580")
        self.minsize(540, 480)
        self.transient(parent)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        self.worker_queue: queue.Queue = queue.Queue()
        self._req_seq: int = 0
        self._poll_job: Optional[str] = None
        self._comp_widgets: Dict[str, Tuple[tk.Label, ttk.Button]] = {}
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
