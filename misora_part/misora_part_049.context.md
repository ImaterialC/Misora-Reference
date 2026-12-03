# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `49` — lines `23458:1` to `23903:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `top_level` → `top_level`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `5346` (heuristic only)

## Enclosing scope
- `TranslatorAssistantDialog`

## Declarations overlapping this part
- **TranslatorAssistantDialog** (class, L23458–L23901)
  - Signature: `class TranslatorAssistantDialog`
- **TranslatorAssistantDialog.__init__** (function, L23463–L23592)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `TranslatorAssistantDialog.refresh_box`, `_ReplaceRowProxy.pack`
- **TranslatorAssistantDialog._toggle_pin_top** (function, L23594–L23599)
  - Signature: `def _toggle_pin_top(self):`
  - Calls: `getattr`, `self.app.show_toast`, `self.btn_pin.configure`, `self.wm_attributes`
- **TranslatorAssistantDialog._schedule_poll** (function, L23601–L23609)
  - Signature: `def _schedule_poll(self):`
  - Calls: `self.after`, `self.after_cancel`, `self.winfo_exists`
  - Called by: `TranslatorAssistantDialog._on_fetch_all`, `TranslatorAssistantDialog._on_translate`, `TranslatorAssistantDialog._poll_worker_queue`
- **TranslatorAssistantDialog._poll_worker_queue** (function, L23611–L23680)
  - Signature: `def _poll_worker_queue(self):`
  - Calls: `TranslatorAssistantDialog._schedule_poll`, `_get_box_uid`, `_hash_mtl_source`
- **TranslatorAssistantDialog._on_close** (function, L23682–L23692)
  - Signature: `def _on_close(self):`
  - Calls: `safe_grab_release`, `self.after_cancel`, `self.destroy`, `self.winfo_exists`
- **TranslatorAssistantDialog._on_engine_change** (function, L23694–L23696)
  - Signature: `def _on_engine_change(self, _event=None):`
  - Calls: `self.lbl_status.config`, `self.var_engine.get`
- **TranslatorAssistantDialog.refresh_box** (function, L23698–L23724)
  - Signature: `def refresh_box(self):`
  - Calls: `len`, `max`, `min`, `self.lbl_box_info.config`, `self.lbl_speaker.config`, `self.lbl_status.config`, `self.txt_orig.config`, `self.txt_orig.delete`, `self.txt_orig.insert`, `self.txt_trans.delete`, `self.txt_trans.insert`, `self.winfo_exists`
  - Called by: `TranslatorAssistantDialog.__init__`, `TranslatorAssistantDialog._on_next`, `TranslatorAssistantDialog._on_prev`
- **TranslatorAssistantDialog._on_prev** (function, L23726–L23728)
  - Signature: `def _on_prev(self):`
  - Calls: `TranslatorAssistantDialog.refresh_box`
- **TranslatorAssistantDialog._on_next** (function, L23730–L23732)
  - Signature: `def _on_next(self):`
  - Calls: `TranslatorAssistantDialog.refresh_box`
  - Called by: `TranslatorAssistantDialog._on_apply_and_next`
- **TranslatorAssistantDialog._on_translate** (function, L23734–L23775)
  - Signature: `def _on_translate(self):`
  - Calls: `TranslatorAssistantDialog._schedule_poll`, `_get_box_uid`, `_hash_mtl_source`
- **TranslatorAssistantDialog._on_translate.on_success** (function, L23759–L23760)
  - Signature: `def on_success(res: str):`
  - Calls: `q.put`
- **TranslatorAssistantDialog._on_translate.on_error** (function, L23762–L23763)
  - Signature: `def on_error(err: str):`
  - Calls: `q.put`, `str`
- **TranslatorAssistantDialog._on_fetch_all** (function, L23777–L23842)
  - Signature: `def _on_fetch_all(self):`
  - Calls: `TranslatorAssistantDialog._on_fetch_all.make_worker`, `TranslatorAssistantDialog._schedule_poll`, `_ReplaceRowProxy.pack`, `_get_box_uid`, `_hash_mtl_source`
- **TranslatorAssistantDialog._on_fetch_all.make_worker** (function, L23828–L23839)
  - Signature: `def make_worker(engine_name=eng, request_meta=meta):`
  - Calls: `threading.Thread`, `threading.Thread.start`
  - Called by: `TranslatorAssistantDialog._on_fetch_all`
- **TranslatorAssistantDialog._on_fetch_all.make_worker.worker** (function, L23829–L23837)
  - Signature: `def worker():`
  - Calls: `MTLConfig.from_dict`, `MTLEngine`, `engine.translate`, `getattr`, `q.put`, `self.app.mtl_config.to_dict`, `str`
- **TranslatorAssistantDialog._use_comp_text** (function, L23844–L23846)
  - Signature: `def _use_comp_text(self, text: str):`
  - Calls: `self.txt_trans.delete`, `self.txt_trans.insert`
- **TranslatorAssistantDialog._on_apply** (function, L23848–L23890)
  - Signature: `def _on_apply(self) -> bool:`
  - Calls: `BoxEditDelta`, `doc.inject_box`, `len`, `self.app._dirty_state_changed`, `self.app._flush_quick_edit_session`, `self.app._mark_document_dirty`, `self.app._modified_boxes.add`, `self.app._update_views`, `self.app.is_box_locked`, `self.app.logger.exception`, `self.app.set_status`, `self.app.show_toast` (+3 more)
  - Called by: `TranslatorAssistantDialog._on_apply_and_next`
- **TranslatorAssistantDialog._on_apply_and_next** (function, L23892–L23894)
  - Signature: `def _on_apply_and_next(self):`
  - Calls: `TranslatorAssistantDialog._on_apply`, `TranslatorAssistantDialog._on_next`
- **TranslatorAssistantDialog._on_copy** (function, L23896–L23901)
  - Signature: `def _on_copy(self):`
  - Calls: `self.app.show_toast`, `self.clipboard_append`, `self.clipboard_clear`, `self.txt_trans.get`, `self.txt_trans.get.strip`

## Nearby declarations
- Previous: `AIPromptSettingsDialog._save_and_close` (L23446–L23455)
- Next: `BatchTranslateDialog` (L23904–L24364)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 23434–23457
```text
        self.txt_prompt.insert("1.0", DEFAULT_LLM_PROMPT)

    def _copy_prompt_now(self):
        self._apply_settings_to_app()
        self.app.on_copy_ai_prompt()

    def _apply_settings_to_app(self):
        self.app.mtl_config.llm_system_prompt = self.txt_prompt.get("1.0", tk.END).strip()
        self.app.mtl_config.ai_prompt_include_header = self.var_include_hdr.get()
        self.app.mtl_config.ai_prompt_include_speaker = self.var_include_spk.get()
        self.app._save_user_prefs(silent=True)

    def _save_and_close(self):
        self._apply_settings_to_app()
        self.app.show_toast("✓ Saved AI prompt configuration")
        safe_grab_release(self)
        self.destroy()
        messagebox.showinfo(
            "Settings Saved",
            "AI translation prompt header & settings have been saved.",
            parent=self.app,
        )


```

### After — source lines 23904–23927
```text
class BatchTranslateDialog(tk.Toplevel):
    """Dialog for automated batch translation of an entire story bundle."""
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Batch Translate Story")
        self.geometry("560x420")
        self.minsize(500, 380)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])

        self._cancelled = False
        self._is_running = False
        self._batch_open: bool = False
        self._close_requested: bool = False
        self._poll_job: Optional[str] = None
        self._target_doc: Optional[Any] = None
        self._target_doc_id: Optional[int] = None
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
