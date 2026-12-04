# Misora: Story Editor — Audit Terpadu Bug & Blocker Pasca-MOD-13

- **Repositori:** `ImaterialC/Misora-Editor`
- **Baseline Kode:** `v1.4.15.32` (`main @ 586e77ab4c27823f79f2208566128ad644483f4d`, pasca-PR #17 `MOD-13`; sebagian reviewer membaca `0fcfbc3a` pasca-merge PR #18 docs-only dengan kode identik)
- **Tanggal Konsolidasi:** 2026-12-05
- **Sifat Dokumen:** Audit statis terpadu (*read-only*) atas 8 berkas laporan multi-AI. Seluruh ID telah dideduplikasi, diuji silang antar-reviewer, dan dipisahkan antara bug terkonfirmasi di kode (*source-observed*), temuan yang diperdebatkan (*disputed/false positive*), serta *blocker* arsitektural.

---

## 1. Inventaris Sumber & Evaluasi Reviewer

Dari 8 berkas yang diunggah, terdapat **6 laporan audit unik yang benar-benar membaca kode**, **1 berkas duplikat identik**, dan **1 berkas yang hanya menyalin ledger dokumentasi**:

| # | Berkas | Reviewer / Model | Cakupan Baca | Jumlah Temuan Unik / Valid | Catatan Audit |
|---:|---|---|---|---:|---|
| 1 | `Gemini-Misora-Editor...md` | Gemini (Neon High — Pass 1) | `misora.py` (parts), `core/*`, `ui/mixins/*` | 14 bug + 5 blocker | Sangat tajam di `on_replace_all`, `on_replace_next`, `undo_journal`, `xuat_cleanup`, `mtl_drawer`, `shell_integration`. |
| 2 | `Gemini2-Misora-Editor...md` | Gemini (Neon High — Pass 2) | `core/*`, `ui/mixins/*`, `ui/dialogs/*` | 14 bug (banyak unik di `story_ast`, `side_drawer`, `chrome`, `widgets`) | Menemukan bug kritis `inject_box()` merge speaker, `side_drawer` custom font reset, dan `MOD-02..05` `__main__` seam. |
| 3 | `Grok.md` | Grok | `misora.py` (kernel), `search_replace.py`, `security.py`, `story_ast.py` | 5 valid + 1 *disputed* (`R04`) | Presisi tinggi di `on_replace_all` `.v2.txt` desync (`R01`), project root (`R02`), `on_replace_next` (`R03`), `on_undo` (`R05`). |
| 4 | `Mistral.md` | Mistral | `misora.py` (~30% kernel), `core/*`, `ui/mixins/*`, `ui/dialogs/*` | 4 valid (sangat disiplin) | Menemukan `M-2` (`_DaemonMTLPool` swallow), `L-1` (Turkish `İ` offset), `H-1` (poll loop wedge), sekaligus **membantah 2 *false positive*** (`security.py` DPAPI & `xuat_to_game` idempotency). |
| 5 | `misora_editor_bug_and_blocker_report.md` | Codex / GPT | `search_replace.py`, `search_engine.py`, `tests/`, `.github/` | 3 bug valid + gap CI | Sangat bersih: menemukan `ME-001` (empty `""` buffer fallback), `ME-002` (CSV/TSV hilang di recursive search), `ME-003` (fallback `BepInEx/plugins`). |
| 6 | `Qwen_text_20261205_g5mmvdzjh.txt` | GPT (Independent Reviewer) | `misora.py` pack `7cccd2a` (`12,950` baris) | 3 High + 2 Med + 5 Low | Mengonfirmasi `on_replace_next`, `on_undo`/`on_redo` exception guard tidak konsisten (`HIGH-3`), dan `on_save` `cur_p` vs `matched_k`. |
| 7 | `Qwen1Misora... (1).txt` & `Qwen1chat...txt` | Qwen (2 berkas **identik 100%**) | `search_replace.py`, `mtl_drawer.py`, `shell_integration.py`, `core/*` | 8 bug (duplikat dibuang) | Menemukan `MIS-04` (zero-length regex `a*`), `MIS-07` (`winreg.DeleteKey` non-transactional), `MIS-03` (dialogue scratchpad hilang). |
| 8 | `Qwen_text_20261205_cmabl5zo9.txt` | Qwen (Ledger-only) | Hanya `BUGS.md`, `DEFERRALS.md`, `TEST_DEBT.md`, `MANUAL_QA.md` | **0 temuan kode baru** | Tidak mengaudit kode; hanya menyalin isi ledger proyek eksisting. |

---

## 2. Tabel Master Temuan Terdeduplikasi (`CON-01` s.d. `CON-24`)

Seluruh temuan valid digabung berdasarkan *root cause* yang sama dan diurutkan berdasarkan dampak keselamatan data & keterjangkauan:

| Master ID | Severity | Konsensus AI | Lokasi Kode | Ringkasan Akar Masalah | Sumber Asli |
|---|---|---|---|---|---|
| **CON-01** | **Critical** | **3 AI** | `misora.py` (`on_replace_all`), `ui/mixins/search_replace.py` (`_resolve_project_search_roots`) | Multi-File `on_replace_all` (`scope="project"`) tidak memakai `_resolve_project_search_roots` (bisa merayapi `BepInEx/plugins`/`config` atau melewatkan `RedirectedResources`), mengabaikan `_is_excluded_xuat_file`, **dan** menulis ulang `.v2.txt` terbuka sebagai teks mentah tanpa mem-parse ulang `entry["doc"]` sehingga Save berikutnya menimpa hasil replace di disk. | Gemini1 `BUG-A02`, Grok `R01`/`R02`, Codex `ME-003` |
| **CON-02** | **High** | **5 AI** | `misora.py` (`on_replace_next`) | `on_replace_next()` memanggil `inject_box(..., seg_texts=None)` yang meratakan (*flatten*) box multi-segmen dan menghancurkan batas *pause* (lalu Undo terblokir *segment count mismatch*), serta tidak mengecek `is_box0_active` sehingga diam-diam mengubah Box #1 saat user berada di Box 0. | Gemini1 `BUG-A05`, Grok `R03`, Mistral `M-1`, GPT `HIGH-1`/`HIGH-2`, Qwen1 `MIS-01` |
| **CON-03** | **High** | **2 AI** | `core/undo_journal.py` (`MasterUndoJournal.record`) | Coalescing 2 detik menggabungkan `BoxEditDelta` melewati batas `saved_revision` (tanpa menaikkan `revision`, membuat `is_clean()` salah `True` & state tersimpan tak terjangkau Undo) dan melewati `redo_stack` non-kosong tanpa `.clear()`. | Gemini1 `BUG-A01`, Gemini2 `BUG-A01` |
| **CON-04** | **High** | **2 AI** | `core/xuat_cleanup.py` (`execute_cleanup`, `_write_per_source_archive`) | `_verify_source_tmp()` selalu gagal & rollback saat mengosongkan/menyisakan ASCII pada file `cp932` karena `detect_encoding_and_decode()` mengklasifikasikan ASCII sebagai `"utf-8"` != `"cp932"`, menghentikan seluruh batch setelah arsip terlanjur ditulis. Selain itu cek trailing EOL `b"\n"`/`b"\r"` tidak valid untuk UTF-16. | Gemini1 `BUG-A03`, Gemini2 `BUG-A03` |
| **CON-05** | **High** | **2 AI** | `ui/mixins/mtl_drawer.py` (`_poll_mtl_drawer_queue`, `_refresh_mtl_all_script_view`) | Setiap respons async All-Script MTL memanggil `_refresh_mtl_all_script_view()` -> `_load_mtl_all_scratchpad()` tanpa `_flush_mtl_all_scratchpad()`, menghapus ketikan user yang sedang berlangsung di scratchpad dan mengosongkan `edit_reset()` (Ctrl+Z lokal). | Gemini2 `BUG-A04`, Qwen1 `MIS-02` |
| **CON-06** | **High** | **1 AI** | `core/story_ast.py` (`StoryDocument.inject_box`) | Mengubah speaker box `"print"` agar sama dengan box `"print"` bersebelahan tanpa *breaker* melewati penyisipan separator, sehingga `_rebuild_boxes()` diam-diam menggabungkan 2 box menjadi 1 dan mematahkan Undo. | Gemini2 `BUG-A02` |
| **CON-07** | **High** | **2 AI** | `core/mtl_engine.py` (`translate`, `_translate_llm`, `test_connection`), `ui/mixins/mtl_drawer.py` | `use_xuat_cache=True` tetap aktif saat kartu Google/DeepL/Local/LLM di MTL Drawer melakukan Refresh, sehingga semua mesin ter-short-circuit ke `XUAT Cache`. Plus `_translate_llm` crash `AttributeError` jika LLM mengembalikan `content: null`, dan `test_connection("XUAT Cache")` selalu gagal (`xuat_cache=None`). | Gemini1 `BUG-A04`, Gemini2 `BUG-A12` |
| **CON-08** | **High** | **3 AI** | `ui/mixins/search_replace.py` (`on_start_search`, `_run_background_search`), `core/search_engine.py` (`search_directory`) | (1) Snapshot `mem_docs` tidak menyaring `orig_doc.removed_records` sehingga record terhapus hidup kembali sebagai box hantu di hasil pencarian; (2) tidak memanggil `_flush_active_widget()`; (3) lookup `mem_docs.get(p) or ...` menganggap buffer teks kosong `""` sebagai `None` sehingga jatuh kembali membaca file lama di disk. | Gemini1 `BUG-A06`, Codex `ME-001`, Qwen1 `MIS-06` |
| **CON-09** | **High** | **3 AI** | `ui/mixins/search_replace.py` (`_process_search_queue`, `on_cancel_search`, `_run_background_search`) | Dua jalur penguncian permanen pencarian: (1) exception non-`queue.Empty` (mis. `TclError` di `_render_search_results`) keluar sebelum `_search_poll_job = None`, sehingga guard `is None` di `on_start_search` memblokir seluruh pencarian berikutnya sampai restart; (2) Cancel saat `search_queue` penuh membuat `"finished"` dibuang, meninggalkan `btn_find` mati permanen. | Gemini2 `BUG-A05`, Mistral `H-1`, Qwen1 `MIS-05` |
| **CON-10** | **Medium** | **2 AI** | `misora.py` (`on_undo`, `on_redo`) | Kegagalan di tengah batch multi-delta tidak atomik: cabang `is False` meninggalkan delta awal tetap ter-reverse tanpa rollback, sedangkan cabang `except` selalu memulihkan op ke stack meski `applied_count > 0` (risiko *double-reverse*). | Grok `R05`, GPT `HIGH-3` |
| **CON-11** | **Medium** | **4 AI** | `misora.py` (`_cancel_mtl_all_batch`, `_DaemonMTLPool._worker_loop`), `ui/mixins/mtl_drawer.py`, `core/mtl_engine.py` | `_cancel_mtl_all_batch()` tidak mereset status `"translating"` di `_mtl_all_statuses` sehingga box terkunci permanen di `⏳` dan dilewati `Apply All` (termasuk setelah `Ctrl+S` / `save_project()`). Selain itu `_worker_loop` menelan exception (`except Exception: pass`) dan `translate_async` cancel tidak mengirim pesan terminal, berisiko membocorkan counter `_mtl_batch_pending`. | Gemini1 `BUG-B01`, Mistral `M-2`, Qwen1 `MIS-08`, GPT `LOW-4` |
| **CON-12** | **Medium** | **3 AI** | `ui/mixins/search_replace.py` (`_select_result_index`, `_on_folder_path_var_trace`) | `_select_result_index()` mengabaikan nilai balik `open_file()` (`False`), membandingkan `Path` mentah (bukan `_norm_meta_path_key`), dan tidak mengecek batas `res.box_index` (melompat/highlight di dokumen yang salah). Selain itu `_on_folder_path_var_trace()` memicu `_refresh_xuat_index_async()` pada setiap ketikan huruf di `folder_path_entry`. | Gemini1 `BUG-B06`, Gemini2 `BUG-A07`, Grok `R06` |
| **CON-13** | **Medium** | **2 AI** | `misora.py` (`_apply_delta`, `on_replace_next`, `_on_mtl_*`, `on_save`) | 6 jalur mutasi menambah `_modified_boxes` tanpa `_modified_box_uids` (hilang dari XUAT Sync bila terjadi `_resync_box_indices_from_uids`). Di `on_save()`, edit belum ter-commit di-inject langsung tanpa `_commit_widget_edit()` (melewati `undo_journal`), dan lookup `open_documents.get(cur_p, {})` tidak memakai `matched_k`. | Gemini1 `BUG-B02`, GPT `LOW-1` |
| **CON-14** | **Medium** | **3 AI** | `ui/mixins/shell_integration.py` | (1) `on_open_xuat_text_folder` & `on_open_redirected_resources_folder` lupa menyertakan `BepInEx/Translation/en/...`; (2) `_copy_to_clipboard` melewati `safe_clipboard_set` (rawan `TclError`); (3) `_launch_editor_on_file` tidak memperingatkan tab latar belakang yang *dirty*; (4) `on_register_unity3d_association` tidak mengecek `sys.platform == "win32"` dan `DeleteKey` tidak transaksional; (5) timer DnD `after(50)` tidak terlacak saat exit cepat. | Gemini1 `BUG-B04`, Gemini2 `BUG-A10`, Qwen1 `MIS-07` |
| **CON-15** | **Medium** | **3 AI** | `core/search_engine.py` (`search_file`, `search_directory`, `_compile_matcher`), `ui/mixins/search_replace.py` (`_apply_compiled_replacement`) | (1) `.v2.txt` terbuka dibaca ulang dari disk saat `include_bundles=False`; (2) `.splitlines()` memecah `U+2028`/`U+2029` (drifting nomor baris); (3) `.csv`/`.tsv` hilang dari `search_directory()`; (4) regex nullable (`a*`) diskip matcher tetapi tetap diganti `rx.subn()`; (5) `case_insensitive_matcher` memakai offset `text.lower()` (meleset pada karakter ekspansi seperti `İ`). | Gemini1 `BUG-B03`, Codex `ME-002`, Qwen1 `MIS-04`, Mistral `L-1` |
| **CON-16** | **Medium** | **1 AI** | `ui/mixins/all_script_view.py`, `ui/mixins/speaker_autocomplete.py` | `_on_toggle_continuous_view()` dan `_jump_to_speaker()` tidak memanggil `_flush_active_widget()` (menghapus edit `entry_speaker` sebelum fokus-out 20ms berjalan); `_focus_continuous_box()` lupa memanggil `_refresh_mtl_drawer_box()`. | Gemini2 `BUG-A06` |
| **CON-17** | **Medium** | **1 AI** | `ui/mixins/side_drawer.py` (`_on_font_pref_changed`) | Mengubah spinbox ukuran font apa pun di tab Customize selalu membaca `var_font_family` (preset bawaan) dan menimpa `prefs["dialogue_font_family"]`, mereset Custom Font aktif secara diam-diam. | Gemini2 `BUG-A09` |
| **CON-18** | **Medium** | **1 AI** | `ui/widgets.py`, `ui/dialogs/{common,mtl,xuat}.py` | Modul `MOD-02..05` belum memakai `ui/legacy_seam.py` dan hanya mengecek `sys.modules.get("misora")`, sehingga melewati simbol host `__main__` (mis. `SHOW_PAYPAL_BUTTON`) saat dijalankan via `python misora.py`. | Gemini2 `BUG-A08` |
| **CON-19** | **Medium** | **1 AI** | `core/script_codec.py` (`sniff_format`, `_parse_csif`) | `sniff_format()` memakai `line.strip().startswith("@@")`, sedangkan `_parse_csif()` memakai `line.startswith("@@")` tanpa strip — skrip CSIF berindentasi (sering dari output AI) terdeteksi sebagai CSIF namun menghasilkan 0 blok. | Gemini1 `BUG-B05` |
| **CON-20** | **Medium** | **1 AI** | `misora.py` (`_update_views`, `on_translate_current_box`, `open_file`), `ui/mixins/all_script_view.py` | (1) Cerita 0-box khusus metadata tidak merender/me-resize Box 0 karena `if not self.current_doc.boxes: return`; (2) `F8` (`on_translate_current_box`) tidak mengecek `is_box0_active`; (3) `open_file()` membocorkan `staged["env"]` jika `_flush_active_widget()` mengembalikan `False`. | Gemini1 `BUG-B07` |
| **CON-21** | **Medium** | **2 AI** | `core/bundle_io.py` (`save_bundle_story`, `load_bundle_story_with_fingerprint`) | (1) `save_bundle_story` memutasi objek `TextAsset` di memori tanpa memulihkan `cur_val` bila verifikasi gagal; (2) nama backup 1-detik tanpa hash/counter rawan timpa di batch; (3) `non_target_hashes` menyaring hanya `path_id` tanpa `assets_file.name`; (4) `load_bundle_story_with_fingerprint` tidak berhenti di `storydata*` pertama. | Gemini1 `BUG-B08`, Gemini2 `BUG-A13` |
| **CON-22** | **Low** | **1 AI** | `ui/mixins/chrome.py` (`_hide_search_bar`) | Menutup bar Find saat di All Script View memfokuskan widget `txt_continuous` yang tersembunyi (bukan kartu aktif / Quick Edit), dan saat Box 0 aktif memfokuskan `txt_dialogue`. | Gemini2 `BUG-A11` |
| **CON-23** | **Low** | **1 AI** | `ui/mixins/speaker_autocomplete.py` (`_accept_speaker_autocomplete_selection`, `_restore_speaker_entry_focus`) | Memilih autocomplete dengan `Down+Enter` tidak memicu `<FocusIn>`, sehingga `_suppress_speaker_popup = True` tertinggal dan memakan pembukaan popup fokus berikutnya. | Gemini2 `BUG-A14` |
| **CON-24** | **Low** | **2 AI** | `ui/mixins/mtl_drawer.py` (`_refresh_mtl_drawer_box`), `misora.py` (`_refresh_opened_files_list`, `on_toggle_lock_current_box`, `report_callback_exception`) | Kumpulan *robustness* minor: edit scratchpad mode Dialogue hilang saat pindah box/mode; `_refresh_opened_files_list` memakai `fpath == self.current_file_path` mentah; lock posisional (`uid=None`) tidak tersimpan di entry; `report_callback_exception` memakai `self.logger` tanpa guard `getattr`. | Qwen1 `MIS-03`, GPT `LOW-2`/`LOW-3`/`LOW-5` |

---

## 3. Temuan yang Diperdebatkan / *False Positive* (Ditolak atau Diturunkan)

Untuk mencegah perbaikan yang tidak perlu atau merusak kontrak yang sudah benar:

1. **DPAPI Buffer Lifetime di `core/security.py` (`Grok R04` — DITOLAK / *Disputed*):**
   - Grok khawatir `ctypes.cast(ctypes.create_string_buffer(raw_bytes), ...)` menjadi *dangling pointer*.
   - **Bantahan Mistral (Terverifikasi):** Di CPython `ctypes`, `ctypes.cast()` menyimpan referensi buffer sumber di `_objects` milik pointer, dan penugasan ke field `Structure` (`_DATA_BLOB`) meneruskan referensi tersebut ke `in_blob._objects` sehingga buffer tetap hidup selama `in_blob` ada di frame. *Bukan bug High*; cukup jadikan *defensive hardening* opsional 1 baris (`buf = ctypes.create_string_buffer(raw_bytes)`) bila suatu saat `security.py` disentuh.
2. **Normalisasi `seg_texts` Raw vs `game_to_xuat` di `on_replace_next` (`GPT MED-2` — *Cosmetic Only*):**
   - Mistral dan Qwen1 memverifikasi bahwa `xuat_to_game()` bersifat *idempotent* terhadap teks format game mentah, sehingga ketidakkonsistenan ini sendiri tidak merusak data. Namun tetap akan otomatis seragam begitu `CON-02` (`on_replace_next` -> `_replace_box_preserving_segments`) diperbaiki.
3. **Mengetik di Page View meratakan multi-segmen (`GPT MED-1` — *Perlu Verifikasi Desain*):**
   - `_on_dialogue_edited` di Page View memang memanggil `inject_box(idx, None, new_tx)` pada box teks datar (karena UI Page View hanya menyediakan 1 `tk.Text` gabungan, bukan editor per-segmen), dan granularitas undo sudah mengandalkan coalescing 2 detik di `MasterUndoJournal` (`CON-03`). Jangan ubah perilaku editor Page View tanpa keputusan desain tersendiri.
4. **Blokir Undo *Segment Count Mismatch* (`GPT HIGH-2` — *Intentional Guard `DEC-17`*):**
   - Penolakan di `_apply_delta` ketika `len(target_segs) != len(target_box.segs)` adalah pengaman eksplisit `DEC-17` agar Undo tidak menggeser segmen secara salah. Akar masalahnya adalah `CON-02` (`on_replace_next` yang meratakan segmen), bukan guard `DEC-17`.

---

## 4. Blocker Arsitektural & Operasional (Di Luar Bug Kode)

1. **`T-08b` & `T-16` (Ledger Aktif `docs/project/BUGS.md`):** Tetap berstatus `ACTIVE` (`T-08b` menunggu redesain ribbon `T-08`; `T-16` menunggu bukti reproduksi/screenshot/log).
2. **Tidak Ada Automated Test Workflow di GitHub Actions (`Codex`):** `.github/workflows/` saat ini hanya berisi `backup-to-gdrive.yml`, belum ada CI *headless unittest* otomatis saat PR dibuka.
3. **Batas GDI Windows & Fixture Proprietary (`DEF-02` / `TEST_DEBT.md`):** Eksekusi 713 tes masih perlu dibagi menjadi sub-batch terisolasi, dan tes `storydata_1001005.unity3d` tetap terblokir absennya fixture.
4. **Synchronous UI-Thread Bulk I/O (`BLK-01`):** Multi-File Replace All dan XUAT Sync pada Save masih berjalan sinkron di *main thread* (masuk agenda pasca-stabilisasi / `T-12` & `T-17`).

---

## 5. Rekomendasi Gelombang Perbaikan Bug (Terfokus per Modul)

Karena `MOD-01..MOD-13` sudah memisahkan modul-modul UI secara rapi, perbaikan bug di atas dapat dieksekusi dalam **4 gelombang kecil yang terisolasi dan aman diuji**:

- **Gelombang Bug-1 — Data Safety & Replace/Undo Kernel (`misora.py`, `core/undo_journal.py`, `core/story_ast.py`):**
  - `CON-01` (`on_replace_all` project roots + `.v2.txt` AST reload)
  - `CON-02` (`on_replace_next` segment-preserving + `is_box0_active` guard)
  - `CON-03` (`MasterUndoJournal.record` save-boundary & `redo_stack` coalescing guard)
  - `CON-06` (`StoryDocument.inject_box` adjacent same-speaker breaker)
  - `CON-10` (`on_undo`/`on_redo` atomic rollback & consistent `except` guard)
- **Gelombang Bug-2 — Search Engine & SearchReplaceMixin (`ui/mixins/search_replace.py`, `core/search_engine.py`):**
  - `CON-08` (`removed_records` filter, `_flush_active_widget`, empty `""` buffer `is None` check)
  - `CON-09` (`_process_search_queue` `try/finally` + `on_cancel_search` `btn_find` recovery)
  - `CON-12` (`_select_result_index` `open_file()` check + bounds + debounce `_on_folder_path_var_trace`)
  - `CON-15` (`.v2.txt` search, ASCII-only line split, `.csv`/`.tsv`, zero-length regex, case-insensitive offset map)
- **Gelombang Bug-3 — MTL Drawer, XUAT Cleanup & Core I/O (`ui/mixins/mtl_drawer.py`, `core/mtl_engine.py`, `core/xuat_cleanup.py`, `core/bundle_io.py`, `core/script_codec.py`):**
  - `CON-04` (`xuat_cleanup` CP932 ASCII verification & UTF-16 EOL)
  - `CON-05` (All-Script MTL scratchpad flush/no-wipe on async poll)
  - `CON-07` (MTL Drawer `use_xuat_cache=False` for non-XUAT cards + LLM `content: null`)
  - `CON-11` (`_cancel_mtl_all_batch` reset `"translating"` + `_DaemonMTLPool` error surfacing)
  - `CON-19` & `CON-21` (CSIF indented `@@`, `bundle_io` backup collision & failed-save restore)
- **Gelombang Bug-4 — UI State, Shell & Seam Hygiene (`ui/mixins/*`, `ui/dialogs/*`, `ui/widgets.py`, `misora.py`):**
  - `CON-13`, `CON-14`, `CON-16`, `CON-17`, `CON-18`, `CON-20`, `CON-22`, `CON-23`, `CON-24`.