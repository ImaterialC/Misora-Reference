saya punya ide, karena kalian punya akses github penuh saya akan rubah cara kerja saya untuk sementara.

Antigravity menawarkan cuma model Gemini Hydrogen.
tapi dalam web saya punya akses Neon (pro), GPT 6 atau GPT 6 mini (meski free, tapi kemampuan reasonnya di atas hidrogen)
dan juga dari claude, untuk claude karena saya tidak punya langganan, dan token gratis sangat kecil, tolong beri masukan tugas apa yang ringan yang bisa diberikan untuknya.
saya punya banyak akun, tapi tugas dia sangat terbatas karena token yang sangat kecil dan continuitas nya adalah per 4 jam.

sejuh yang saya tahu, Qwen bisa baca seluruh repo tapi tidak ada pilihan plugin yang artinya dia tidak bisa melakukan pr. tapi mungkin bisa meng evaluasi pr (mungkin)



temuan baru dan wajib segera!!
dicoba pada 1.4.15.11
01. select all secara default termasuk meta data, tidak ada alasan untuk mengecualikan, karena ini dari sudut pandang UX.
02. paste bukan di project merusak meta data.
reproduksinya adalah sebagai Berikut:
-Copy all box include box 0, 
-paste di website atau notepad
-pindah project file, copy all termasuk box 0
-paste di website/notepad (misora inactive), 
box dari project sebelumnya tercopy ke project sekarang
03. warning before click doing the job replace all.
fungsi yang sekarang adalah memberikan warning setelah menscan seluruh target pencarian,
user yang polos dengan setingan whole project di bepinex akan mengalami freeze sampai menunggu instruksi replace.
berikan warning tambahan jika dia akanmen scan seluruh project/seluruh folder/opened file
mungkin secara UX lebih baik warning sebeum scan juga diberikan pilihan 4 scope apa saja yang mau discan.
04. berarti ada 1 scope lagi, yaitu 1 file yang dibuka, jadi replace cuma di file yang dikerjakan
05. sulit untuk di reproduksi!
saat mau men save tiba tiba ada pop up mengatakan information tentang terjemahan xuat yang memiliki karakter sedikit, ini benar benar tidak nyambung!
06. rubah istilah apply menjadi inject untuk end to end .unity3d (ctrl+shift+s)
07. berikan pilihan inject seluruh project (seluruh opened file) jangan lupa beru warning dan informasi file apa saja yang akan di inject, dan skiped untuk yang tidak dirty
08. ubah istilah, project yang dimaksud adalah opened file dan segala dirty dan terjemahannya
beberapa masih memakai "project" yang dimaksud adalah seluruh terjemahan Priconne Re-TL,
seluruh terjemahan Priconne Re:TL menggunakan istilah "Game" (tolong diskusikan untuk opsi lain)


================================================================================
MISORA: STORY EDITOR — PETA MASTER TEMUAN, STATUS, SESI PERBAIKAN & BIG FEATURES
================================================================================
Tanggal Pemetaan    : 2026-11-29
Editor Baseline     : ImaterialC/Misora-Editor @ main (8affb7c53b6af6047ace423c7e4d830a978eb644)
Reference Baseline  : ImaterialC/Misora-Reference @ main (db575a36d5ed95e497ca575735949c1cd40a5761)
Versi Aktif Saat Ini: 1.4.15 (DOCS-02 tetap 1.4.15 karena strict docs-only)
Kebijakan Versi Baru: 1.4.15.1, 1.4.15.2, dst. per sesi perbaikan kode stabilisasi
                      (v1.5.0 tetap CANCELLED / NOT RELEASED / NOT AUTHORIZED)
Status Fase Proyek  : FEATURE FREEZE — Stabilization, Reliability & Tech Debt Audit
Baseline Tes        : 516 discovered (split-run: 473 PASS, 35 SKIP, 6 FAIL, 2 ERROR)
                      Catatan: monolithic discover sempat abort 2x (Tcl_AsyncDelete)
Artefak Audit Ref   : 25 file immutable (17 di Result/: 10 .md, 6 .txt, 1 Result.zip;
                      7 file bernomor 00..05; 1 scan_static_ast.py)
Clearance DOCS-02   : CLEARED FOR PROCEED (Gemini + Qwen + GPT-6 pada Rev 1.5;
                      menunggu eksekusi Antigravity & commit/push Project Lead)


================================================================================
BAGIAN 1 — RIWAYAT PEKERJAAN SELESAI & KONDISI TERKUNCI
================================================================================

1. Sudah Selesai (HISTORICAL-REFERENCE):
   - ENV-01  : Context Hygiene Kit v2 (aturan layering, zero-.pyc, docs/archive).
   - T-01    : Bug tombol ungu Open Files tetap tampil saat _deferred_restore
               (winfo_manager() == "pack"; 11 TDD PASS + Windows QA M-1..M-12 PASS).
   - T-02    : Tooltip usang 50x3 pada lbl_char_overflow -> dinamis 54d x 3 + dual-font
               (8 TDD PASS + Windows QA M-1..M-4 PASS).
   - DOCS-01 : Sinkronisasi ledger & AGENTS.md §7 (50 -> 54 digit-widths; commit 9fa26637).
   - T-08a   : Sub-scope tooltip 4-edge clamping + multi-monitor Win32 prototypes
               (10/10 TDD PASS + Windows QA M-1..M-6 PASS).
               CATATAN: Sub-item jendela utama startup off-screen tetap ACTIVE.
   - T-04    : Marker merah overflow baris 4+ (>3L) & batas numerator >54/54d
               (12/12 TDD PASS + Windows QA M-1..M-9 PASS; symbol index CHECK PASS).

2. Utang Baseline & Pengecualian Terverifikasi (DIPERTAHANKAN):
   - Fixture Blocker      : 35 SKIP + 3 FAIL + 2 ERROR karena file proprietari
                            storydata_1001005.unity3d tidak ada di repo.
   - Non-Fixture Hygiene  : 3 FAIL lama (test_v15_s01::test_probe_8 versi 1.4.1,
                            test_phase3_performance_config::test_05,
                            test_s9c_workspace_safety::test_04) + docstring usang
                            test_v15_s02_fonts_ruler_metrics.py:253.
   - F-GPT-03 (Aman)      : _on_app_exit, close_file, close_all_files terverifikasi
                            patuh AGENTS §6 (prompt Save/Discard/Cancel per dokumen,
                            abort jika Cancel atau gagal simpan).
   - core/bundle_io.py    : 7-gate atomic write, SHA-256 non-target, _save_lock aman
                            (dengan 2 catatan batas baru: MAP-022 & MAP-028).
   - T-12 (Waived)        : Sinkronisasi XUAT batch_sync sinkron di UI thread (~2,899 dtk)
                            masih di bawah waiver S11b2 Option A (bukan bug P1 baru).

3. Klaim Audit AI Lain yang Ditolak / Terbantah (JANGAN DIULANG):
   - GeminiNeon SCAN-003 (P0): Klaim _get_box_record_span menghapus semua box sebelumnya
     TERBANTAH oleh baris 477 (unconditional break). Yang benar adalah kasus lebih
     sempit MAP-036 (voice cue tertinggal & diwarisi box berikut).
   - AST Duplicate Methods (2): misora.py:3143 & 3155 adalah @property/@setter sah.
   - AST 501 Dead Candidates  : Sebenarnya 489 metode test_* + hanya 12 metode produksi.
   - Meta AI SCAN-001/002/005/006: _mtl_all_executor sudah di-shutdown; _on_root_destroy
     punya guard event.widget is self; Record.uid monotonik global (tidak kolisi antar doc).
   - ZAIWeb.txt & ChatGPT1.md : ZAIWeb adalah review lama T-01 (648cb52); ChatGPT1 terpotong.
   - 6 Blok except:pass Aman  : L2620/2622, L3100, L15665/15673, L15684/16032, L16337, L21800.
   - Simbol Test-Only (JANGAN HAPUS): clear_icon_cache, has_jp_key, find_and_update, clone_boxes.


================================================================================
BAGIAN 2 — PETA LENGKAP SELURUH 58 ENTRI KANONIS + 1 CONTRACT QUESTION (CQ-01)
================================================================================
Ringkasan Jumlah:
  Wave 0 (Test Reliability & Teardown) :  9 entri (1 payung diagnostik MAP-001 + 8 mekanisme)
  Wave 1 (Data Safety & Integrity)     : 35 entri (MAP-010..039, MAP-060..061, MAP-063..065)
  Wave 2 (UI & Lifecycle Bugs)         :  7 entri (MAP-040..046)
  Wave 3 (Dead Code — Verifikasi Saja) :  7 entri (MAP-050..056; NOL izin hapus)
  Total Kanonis                        : 58 entri (57 individual + 1 payung MAP-001)
  Catatan Kontrak Terpisah             :  1 entri (CQ-01, bekas slot MAP-062; bukan defect)

--------------------------------------------------------------------------------
WAVE 0 — TEST RELIABILITY & TKINTER TEARDOWN (9 ENTRI: MAP-001..009)
--------------------------------------------------------------------------------

[MAP-001] Payung Diagnostik Monolithic Discover Tcl_AsyncDelete / Variable.__del__
  Prioritas : P1 (Test Suite) / P2 (App)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO (PAYUNG DIAGNOSTIK, bukan 1 root cause)
  Lokasi    : PROJECT_STATE.md / monolithic unittest discover watch
  Ringkasan : Abort proses saat discover monolitik. Kandidat terpisah:
              retensi objek MisoraApp/Tk = MAP-007, MAP-008, MAP-009;
              teardown dialog/worker independen = MAP-004.
              Wajib instrumentasi dulu sebelum menentukan patch.

[MAP-002] Poll Loop 50 ms Permanen Setelah Batal Translate All
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:18435, 17895, 17976-17977, 18136
  Ringkasan : _cancel_mtl_all_batch() membatalkan future tanpa mereset
              _mtl_drawer_pending -> _poll_mtl_drawer_queue berputar 20 Hz sampai exit.

[MAP-003] MTLSettingsDialog Menimpa WM_DELETE_WINDOW (Bocor _poll_job)
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:22881, 23014, 23022-23024, 23098-23107
  Ringkasan : Binding _on_close ditimpa _on_cancel yang tidak membatalkan _poll_job
              saat dialog ditutup di tengah tes koneksi.

[MAP-004] MisoraApp.destroy() Melewati WM_DELETE_WINDOW XuatCleanupDialog
  Prioritas : P3 (kandidat teardown independen untuk investigasi Tcl_AsyncDelete)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:2802-2811, 22079, 22390-22397, 22839
  Ringkasan : destroy() memanggil dlg.destroy() langsung sehingga _on_close() tidak jalan,
              _scan_cancel_event tidak diset, dan worker scan bertahan menahan dialog.

[MAP-005] ThreadPoolExecutor Non-Daemon Dapat Menahan Exit Proses
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:18133-18139, 18473; core/mtl_engine.py:82 (timeout_sec=12.0)
  Ringkasan : Worker executor non-daemon dapat menahan exit proses hingga batas
              socket timeout (12 detik) jika request jaringan sedang menggantung.

[MAP-006] Worker Test Connection MTLSettingsDialog Tanpa try/except di Konstruktor
  Prioritas : P4
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:23059-23062
  Ringkasan : Jika MTLEngine(cfg) melempar error, thread mati diam-diam, tombol Test
              tetap disabled, dan poll 50 ms terus berjalan sampai dialog ditutup.

[MAP-007] Retensi Kandidat A: ~83 Tk Variable Tidak Dilepas & GC Tidak Dipaksa di Tes
  Prioritas : P2 (Test Suite)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:2720-2877 (destroy); tests/test_s8b2..s8b3 tearDown
  Ringkasan : destroy() tidak melepas referensi ~83 tk.Variable sebelum super().destroy();
              mayoritas modul tes tidak memanggil gc.collect() di tearDown.

[MAP-008] Retensi Kandidat B: Closure sys.excepthook Global Menahan MisoraApp Mati
  Prioritas : P2 (Test Suite)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:2567-2574 (_install_exception_hooks)
  Ringkasan : Closure global sys.excepthook menahan referensi self dari MisoraApp yang
              sudah dihancurkan melintasi beberapa Tk root.

[MAP-009] Retensi Kandidat C: Worker Daemon Tidak Di-join Menahan Referensi self
  Prioritas : P2 (Test Suite)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:2767-2773, 14403, 18497/18500, 23635, 23884-23905
  Ringkasan : destroy() hanya join _xuat_index_thread; search/MTL/compare/batch daemon
              menahan self sehingga Variable.__del__ dapat jalan di thread non-main.

--------------------------------------------------------------------------------
WAVE 1 — DATA SAFETY, INTEGRITAS AST/BUNDLE/XUAT & WORKER (35 ENTRI)
--------------------------------------------------------------------------------

[MAP-010] Multi-File Replace All Menelan Error Scan File Secara Diam-Diam
  Prioritas : P2
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15389-15424 (L15420 except Exception: pass)
  Ringkasan : File korup/terkunci/gagal decode dilewati tanpa log atau daftar skipped,
              lalu UI melapor "No matches" atau selesai seolah semua file terpindai.

[MAP-011] Multi-File Replace All Menembus Translation Lock pada Bundle .unity3d Terbuka
  Prioritas : P1 (Kondisional — risiko integritas data tertinggi)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO (integrasi UnityPy perlu repro)
  Lokasi    : misora.py:15474-15556; core/story_ast.py:79, 225
  Ringkasan : load_bundle_story() membuat Record.uid baru dari itertools.count(1) yang
              tidak pernah cocok dengan locked_box_uids lama -> box terkunci tertimpa
              di disk, lalu refresh cache membuang lock & JP-key di memori.

[MAP-012] Single-File Replace All begin_batch() Tanpa try...finally
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15272, 15299
  Ringkasan : Exception di tengah loop dapat meninggalkan batch undo tidak seimbang.

[MAP-013] Box Hasil Paste-Insert & Cut-Undo Kehilangan Provenance JP-Key (F-GPT-07)
  Prioritas : P2
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:11437-11438 (paste-insert), 15795-15824 (BoxStructuralDelta undo)
  Ringkasan : Record.uid baru tidak mendapat salinan immutable JP-key asli sehingga
              sinkronisasi XUAT melewati box tersebut.

[MAP-014] Raw Commands v2 Mendaftarkan Teks Inggris Sebagai Immutable JP-Key
  Prioritas : P2
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:10255-10266 (_remap_locks_and_jp_keys)
  Ringkasan : Saat teks box terjemahan diubah atau ordinal bergeser di Raw v2, fallback
              mendaftarkan clean_text (Inggris) sebagai JP-key permanen.

[MAP-015] Paste-Replace Tidak Memanggil unregister_jp_keys(old_uid)
  Prioritas : P4
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:11516-11520 vs 15774-15775
  Ringkasan : Entri UID lama menumpuk di jp_source_cache (jinak/tidak menimpa key lain).

[MAP-016] Speaker Rename (Apply Path) Memipihkan Box Multi-Segmen
  Prioritas : P2
  Status    : SOURCE-OBSERVED (model probe terkonfirmasi) + NEEDS-REPRO (live UI)
  Lokasi    : misora.py:13011 (_commit_speaker_edit)
  Ringkasan : Memanggil inject_box(idx, new_sp, cur_tx) tanpa seg_texts sehingga
              batas segmen jeda hilang dan seluruh teks menyatu ke satu segmen.

[MAP-017] Paste-Script Preview Mencatat Undo Sebelum Mutasi apply_to_document()
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:18966-18981 (_show_paste_preview_and_apply)
  Ringkasan : Jika apply_to_document() gagal, entri undo hantu tertinggal di stack.

[MAP-018] BulkFileDelta Undo/Redo Jatuh ke plain_text Saat from_v2_text() Gagal
  Prioritas : P2/P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15940-15974 (L15966 except: pass)
  Ringkasan : Kegagalan parse v2 ditelan, entry["doc"] tetap lama sementara dirty=False;
              Save berikutnya dapat menimpa disk dengan AST lama.

[MAP-019] Rollback BulkFileDelta Menelan Gagal Reload Bundle Namun Melapor "Safely Rolled Back"
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15985-16018 (L15999 except: pass)
  Ringkasan : Pemulihan disk berhasil namun reload memori gagal -> memori & disk beda
              sementara dialog tetap menyatakan rollback aman.

[MAP-020] Gagal Refresh Cache Bundle Pasca-Replace All Menyebabkan Divergensi Memori/Disk
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15543-15558 (tercatat di log, tidak silent)
  Ringkasan : Jika load_bundle_story() gagal saat refresh cache, dokumen terbuka tetap
              memegang isi lama sementara disk sudah berubah.

[MAP-021] _record_saved_checkpoint() Menelan Error to_v2_text()
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:10972-10980 (L10979 except: pass)
  Ringkasan : Jika to_v2_text() gagal pasca-simpan bundle, baseline lama dapat tertinggal
              atau gagal tercatat (memengaruhi status dirty saat undo).

[MAP-022] Tidak Ada Load-Time Disk Fingerprint di bundle_io.py (Butuh Keputusan AGENTS §4)
  Prioritas : P2 (Kondisional)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO (perlu keputusan kebijakan Project Lead)
  Lokasi    : core/bundle_io.py:204-205, 300-306
  Ringkasan : Fingerprint hanya diambil saat mulai Save, bukan saat Open -> perubahan
              eksternal pada bundle antara Open dan Save tertimpa tanpa peringatan konflik.

[MAP-023] File XUAT Campuran CRLF/LF Menggabungkan Entri Saat Baca/Tulis
  Prioritas : P2 (risiko kehilangan entri tetangga saat write; auto-backup memitigasi)
  Status    : SOURCE-OBSERVED (mekanisme terkonfirmasi) + NEEDS-REPRO (uji tulis temp file)
  Lokasi    : core/text_encoding.py:127-132; core/xunity_sync.py:299-300, 424-425,
              573-581; core/xuat_index.py:441-442; core/xuat_cleanup.py:936
  Ringkasan : text.split(newline) pada newline dominan \r\n menggabungkan baris \n
              menjadi satu baris semu -> update key pertama berisiko menghapus entri berikut.

[MAP-024] Beda Normalisasi Key XUAT Antara batch_sync vs XuatIndex
  Prioritas : P2
  Status    : SOURCE-OBSERVED (model probe terkonfirmasi) + NEEDS-REPRO (end-to-end)
  Lokasi    : core/xunity_sync.py:435, misora.py:13847 vs core/xuat_index.py:113-136
  Ringkasan : batch_sync memakai norm_search (tanpa unescape \= & strip tag NGUI) sedangkan
              XuatIndex memakai normalize_xuat_key -> key ber-\= atau ber-tag gagal sync.

[MAP-025] XUAT Scan Melewati File Tidak Terbaca Secara Diam-Diam (except: return/continue)
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : core/xunity_sync.py:231-232, 295-296, 421-422
  Ringkasan : File XUAT gagal decode dibuang tanpa masuk io_failed -> target melapor
              unmatched tanpa informasi error file.

[MAP-026] execute_cleanup() Menelan Gagal Restore Rollback Namun Tetap Lapor rolled_back_files
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : core/xuat_cleanup.py:1025-1028
  Ringkasan : Jika pemulihan file asli gagal, error ditelan namun path tetap masuk
              rolled_back_files (meski juga masuk daftar errors).

[MAP-027] find_and_update() Backup Menghapus Ekstensi .txt & Tabrakan Timestamp 1 Detik
  Prioritas : P3 (TEST-ONLY API — tidak ada pemanggil produksi; batch_sync aman)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : core/xunity_sync.py:325-331
  Ringkasan : Dua panggilan dalam 1 detik menimpa backup pertama dan menghilangkan .txt.

[MAP-028] _get_raw_bytes() Fallback b"" untuk Objek Non-Target Tanpa Aksesor
  Prioritas : P3 (Kondisional — catatan batas untuk 7-gate bundle_io)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : core/bundle_io.py:161-173, 216, 270
  Ringkasan : Jika objek UnityPy tidak punya get_raw_data/raw_data, kedua sisi hash b""
              sehingga verifikasi SHA untuk objek tersebut menjadi kosong (vacuous).

[MAP-029] Argumen String Kosong "" Merusak Round-Trip to_v2_text() / from_v2_text()
  Prioritas : P1/P2
  Status    : SOURCE-OBSERVED (model probe terkonfirmasi) + NEEDS-REPRO (jalur UI)
  Lokasi    : core/story_ast.py:143-178, 227-243, 1067-1077
  Ringkasan : escape_arg("") menghasilkan baris kosong yang memutus record di from_v2_text
              dan memunculkan record palsu (0, 'Other', []). Catatan: sentinel biner
              DEF-01 (" ") tetap aman dan WAJIB dipertahankan.

[MAP-030] BatchTranslateDialog Menerapkan Hasil Berdasarkan Indeks Tanpa Guard Identitas Dokumen
  Prioritas : P2/P3 (Laten — dimitigasi grab_set di L23718)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:23718, 23802-23810, 23875-23878, 23925-23930
  Ringkasan : Berbeda dari TranslatorAssistantDialog (punya UID+hash guard), poller batch
              menulis langsung ke app.current_doc[b_idx].

[MAP-031] Reload XUAT Bersamaan Menjatuhkan Callback ImportFromXUATDialog
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:19178-19186
  Ringkasan : Jika _xuat_index_seq bertambah oleh reload lain, callback dialog dibuang
              dan tombol Reload/Apply terkunci disabled.

[MAP-032] close_file() Menyisakan current_file_path Menggantung Jika File Berikut Hilang
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:16316-16318, 9608-9611
  Ringkasan : Jika next_file sudah terhapus di disk, open_file() early-return dan
              editor tetap menampilkan dokumen yang baru saja ditutup.

[MAP-033] _apply_delta() Tidak Mengecek Apakah open_file(target_file) Berhasil
  Prioritas : P3 (Laten — close sudah prune delta per AGENTS §16)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15691-15695, 15714-15718, 15726-15732
  Ringkasan : Jika open_file gagal tanpa raise, delta dapat menimpa current_doc lain.

[MAP-034] Gagal Simpan Preferensi Saat Exit Hanya Dicatat di Log (silent=True)
  Prioritas : P4 (F-GPT-03 simpan/tutup dokumen tetap patuh)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:3103-3104, 2625-2626
  Ringkasan : Gagal tulis misora_config.json saat exit tidak memberi tahu pengguna.

[MAP-035] Cabang Kode Produksi write_atomic_encoded() Memeriksa Atribut Test Mock
  Prioritas : P4 (Hygiene / test coupling)
  Status    : SOURCE-OBSERVED
  Lokasi    : core/text_encoding.py:190-191 (hasattr(Path.write_text, "_mock_name"))
  Ringkasan : Logika khusus mock tes tertanam di jalur tulis produksi.

[MAP-036] Voice Cue Tertinggal & Diwarisi Box Berikutnya Saat Ada Record Perantara
  Prioritas : P1/P2 (Klaim P0 destructive-wipe GeminiNeon SUDAH TERBANTAH)
  Status    : SOURCE-OBSERVED (model probe 2-box terkonfirmasi) + NEEDS-REPRO (UI/save)
  Lokasi    : core/story_ast.py:455-479 (_get_box_record_span) vs 341-382 (_rebuild_boxes)
  Ringkasan : _rebuild_boxes membawa cur_voice melintasi record non-breaker (mis. face),
              tetapi _get_box_record_span langsung break di record pertama sebelum print ->
              hapus/pindah Box 0 meninggalkan vo_A untuk diwarisi Box berikutnya.

[MAP-037] False-Empty pada is_xuat_file_meaningfully_empty(Path) untuk File Campuran Berkomentar
  Prioritas : P2 (Kondisional, CONFIRMATION-GATED — BUKAN auto-delete)
  Status    : SOURCE-OBSERVED (model probe terkonfirmasi) + NEEDS-REPRO (UI flow)
  Lokasi    : core/xuat_cleanup.py:367-380, 1033-1044, 1049+; core/text_encoding.py:127-132
  Ringkasan : Khusus file campuran CRLF/LF yang diawali komentar berujung \n
              (b"# comment\nJP=EN\r\n"), cabang Path mengembalikan True (salah kosong).
              Step 6 "never auto-delete" -> hanya masuk report.empty_files untuk
              konfirmasi pengguna di delete_empty_xuat_files() (backup tercatat).

[MAP-038] Single-File Replace All Mencatat Undo Sebelum inject_box()
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15284 sebelum 15296
  Ringkasan : Jika inject_box() gagal, entri BoxEditDelta hantu tertinggal di undo stack.

[MAP-039] Single-File Replace All Tidak Meneruskan seg_texts pada Box Multi-Segmen
  Prioritas : P2/P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:15284-15296
  Ringkasan : Mengabaikan seg_texts / old_seg_texts / new_seg_texts saat replace di scope
              dokumen aktif.

[MAP-060] _clearable_xuat_sets() Membersihkan Tanda Modified untuk UID Ineligible Tanpa Notifikasi
  Prioritas : P2 (Perlu review kontrak produk / UX — BUKAN defect terkonfirmasi otomatis)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:13855-13874 (@staticmethod 13854; folding di L13866 & L13868)
  Ringkasan : Melipat ineligible_uids/indices ke clearable_uids sehingga status modified
              hilang pasca-Save tanpa sync XUAT (perlu putusan apakah tetap sesuai kontrak
              CHANGELOG atau perlu peringatan skipped-sync).

[MAP-061] _commit_speaker_edit() Mencatat Undo Sebelum Mutasi inject_box()
  Prioritas : P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:12996 sebelum 13011
  Ringkasan : Jika inject_box() melempar exception, entri undo hantu sudah tercatat.

[MAP-063] escape_xuat_value() Tidak Meng-escape Backslash Sebelum Newline (Paritas Rusak)
  Prioritas : P2/P3
  Status    : SOURCE-OBSERVED + NEEDS-REPRO (end-to-end)
  Lokasi    : core/xunity_sync.py:149-154 vs core/xuat_index.py unescape_xuat_value
  Ringkasan : "foo\\\nbar" atau literal "\n" rusak saat round-trip karena unescape
              menghitung paritas backslash sementara escape tidak menggandakan backslash.

[MAP-064] _save_user_prefs() Menyisakan misora_config.json.tmp Jika os.replace() Gagal
  Prioritas : P4
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:3090-3092
  Ringkasan : Tidak ada pembersihan file .tmp jika os.replace(tmp, CONFIG_PATH) melempar error.

[MAP-065] Speaker Rename (Undo Path): BoxEditDelta Tidak Menyimpan old_seg_texts / new_seg_texts
  Prioritas : P2
  Status    : SOURCE-OBSERVED + NEEDS-REPRO (probe terisolasi 6 langkah dari MAP-016)
  Lokasi    : misora.py:12996-13008 (_commit_speaker_edit)
  Ringkasan : Terpisah dari MAP-016 (apply path); Undo/Redo tidak memiliki snapshot
              per-segmen untuk memulihkan batas segmen asli.
              (Probe wajib memakai try/finally saat membungkus inject_box awal.)

--------------------------------------------------------------------------------
WAVE 2 — BUG FUNGSIONAL & SIKLUS HIDUP UI (7 ENTRI: MAP-040..046)
--------------------------------------------------------------------------------

[MAP-040] T-03: All Script Meninggalkan Sorotan Ungu Basi (Stale Purple Highlight)
  Prioritas : P1/P2 (ACTIVE — gejala CONFIRMED 8 repro Windows)
  Status    : Gejala CONFIRMED + ROOT-CAUSE: SOURCE-OBSERVED (_selected_boxes TERBANTAH)
  Lokasi    : misora.py:13410, 13388, 13349/13360, 7017, 14793 -> 12459 -> 12094;
              sekunder: 13025, 13430, _bind_as_pool_card 12041-12060
  Ringkasan : Navigasi mengubah current_box_idx lebih dulu sebelum _focus_continuous_box
              membaca old_idx -> old_idx == target_idx -> unhighlight dilewati.

[MAP-041] T-08a Sub-Item: Regex sanitize_window_geometry() Menolak Offset Negatif +-N
  Prioritas : P2 (ACTIVE)
  Status    : SOURCE-OBSERVED (regex probe terkonfirmasi) + NEEDS-REPRO (live startup)
  Lokasi    : misora.py:738-740, 3067
  Ringkasan : Format Tk Windows seperti "1936x1048+-8+-8" gagal regex dan dikembalikan
              mentah tanpa clamping sama sekali.

[MAP-042] T-08b: Konflik minsize(980,620) & Urutan Pack Memotong Save/Revert di ~960 px
  Prioritas : P2 (ACTIVE — gejala CONFIRMED)
  Status    : Gejala CONFIRMED + ROOT-CAUSE: SOURCE-OBSERVED
  Lokasi    : misora.py:2123, 9104-9128, 5709
  Ringkasan : Lebar minimum 980 px > snap-half 960 px dan urutan pack non-wrapping
              menjepit Save File / Patch Bundle, Revert Box, serta All Script / Preview.

[MAP-043] 5 Pemanggilan winfo_ismapped() Tersisa (Watch — BUKAN Dual-Pack T-01)
  Prioritas : P3/P4 (Turun prioritas)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:10778, 13756, 13767, 13770, 23597
  Ringkasan : L10778 & L23597 hanya re-pack idempoten; L13756/13767/13770 fallback offset
              ruler yang wajar saat belum mapped.

[MAP-044] _get_monitor_work_area() Tanpa Prototipe Win32 ctypes 64-Bit
  Prioritas : P2 (Kondisional — Windows x64 multi-monitor)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:7132-7168
  Ringkasan : MonitorFromPoint & GetMonitorInfoW tanpa argtypes/restype (default c_int
              32-bit berisiko memotong handle HMONITOR 64-bit pada autocomplete speaker).

[MAP-045] T-08a Sub-Item: Clamping Geometri Hanya Layar Utama (Abaikan Work Area / Taskbar)
  Prioritas : P2 (ACTIVE)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:749-757 (sanitize_window_geometry)
  Ringkasan : Memakai winfo_screenwidth/height layar utama, mengabaikan _get_work_area()
              dan menarik koordinat monitor sekunder negatif ke 0.

[MAP-046] T-08a Sub-Item: Clamping Startup Tidak Diterapkan Ulang Pasca-deiconify()
  Prioritas : P2 (ACTIVE)
  Status    : SOURCE-OBSERVED + NEEDS-REPRO
  Lokasi    : misora.py:2420-2425, 2456-2514 (_deferred_restore)
  Ringkasan : Geometri hanya di-clamp sekali saat root masih withdrawn.

--------------------------------------------------------------------------------
WAVE 3 — CONSERVATIVE DEAD CODE (7 ENTRI: MAP-050..056 — VERIFIKASI SAJA)
CATATAN KERAS: VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL. NOL IZIN HAPUS.
--------------------------------------------------------------------------------

[MAP-050] 12 Metode Produksi dari Scan AST (0 Referensi Repo-Wide)
  Status    : VERIFIED-UNREFERENCED (4 menyesatkan, 8 pasif)
  Lokasi    : Menyesatkan (4): core/xunity_sync.py:188 clear_jp_keys;
              misora.py:10632 _copy_single_card_dialogue, 10681 _on_cont_mousewheel,
              10689 _resize_cont_canvas.
              Pasif (8): core/xuat_cleanup.py:110 selected_candidates;
              core/font_manager.py:223 resolve_font_family; misora.py:1626 winfo_viewable,
              10640 _card_shortcut_wrap, 12514 _nearest_continuous_box_to_index,
              16906 on_open_bepinex_folder, 20768 _build_section_header,
              21424 _select_candidate.

[MAP-051] _ReplaceRowProxy (Atribut self.row_replace Write-Only)
  Status    : VERIFIED-UNREFERENCED (menyesatkan — meniru API widget Tk)
  Lokasi    : misora.py:1604-1630, 5224

[MAP-052] Sapuan Tambahan Core Tanpa Referensi
  Status    : VERIFIED-UNREFERENCED (pasif)
  Lokasi    : core/logger.py:175, 270, 274; core/undo_journal.py:210, 378-386;
              core/xunity_sync.py:173 register_jp_keys (misora.py:10886 _push_undo dipertahankan).

[MAP-053] 5 Ekspor Pensiun assets/preview_frames.py + build_xuat_index_async
  Status    : VERIFIED-UNREFERENCED (re-export-only / import tanpa pemanggilan)
  Lokasi    : assets/preview_frames.py:200, 240, 280, 310, 390; core/xuat_index.py:488.

[MAP-054] Cabang if Duplikat Salin-Tempel di apply_ngui_wrapper()
  Status    : SOURCE-OBSERVED (hygiene, verifikasi saja)
  Lokasi    : misora.py:7633-7638

[MAP-055] assets/icon.py:235 clear_icon_cache (Test-Only — WAJIB DIPERTAHANKAN)
  Status    : VERIFIED-UNREFERENCED di produksi, AKTIF di 4 tes (JANGAN HAPUS)
  Lokasi    : assets/icon.py:235

[MAP-056] Blok finally No-Op (if ...: pass) di XuatCleanupDialog
  Status    : SOURCE-OBSERVED (hygiene, verifikasi saja)
  Lokasi    : misora.py:22447-22450

--------------------------------------------------------------------------------
CATATAN KONTRAK TERPISAH (BUKAN DEFECT AKTIF)
--------------------------------------------------------------------------------

[CQ-01] Pertanyaan Kontrak StoryDocument.inject_box() (Bekas Slot MAP-062)
  Status    : CONTRACT-QUESTION (dikeluarkan dari daftar defect Wave 1)
  Lokasi    : core/story_ast.py:638-671
  Ringkasan : Putuskan apakah len(seg_texts) != len(segs) harus melempar error atau
              mempertahankan fallback redistribusi 3-cabang saat ini, serta cek apakah
              ada caller produksi yang bisa mengirim panjang tidak cocok.


================================================================================
BAGIAN 3 — PETA SESI PERBAIKAN STABILISASI (VERSI 1.4.15 -> 1.4.15.1 .. 1.4.15.15)
================================================================================
Prinsip:
  - Setiap sesi tetap wajib melewati /plan (read-only), review independen,
    TDD failing-first, zero-.pyc, dan izin Proceed eksplisit dari Project Lead.
  - Nomor versi produk naik 1 titik per sesi kode (1.4.15.1, 1.4.15.2, dst.).
  - Jika saat /plan sebuah sesi ternyata terlalu padat, sesi boleh dipecah lagi
    menjadi 1.4.15.x berikutnya tanpa mengubah aturan versi.

SESI 0  | Versi 1.4.15    | DOCS-02 (Docs-Only Reconciliation) — SIAP PROCEED SEKARANG
  Cakupan : Update PROJECT_STATE.md, OPEN_ISSUES.md, dan CREATE MASTER_AUDIT_MAP.md.
  Status  : CLEARED FOR PROCEED (Gemini + Qwen + GPT-6 pada Rev 1.5 + S-1/S-2).
            Nol perubahan .py; versi tetap 1.4.15.

--- GELOMBANG 0: KEANDALAN TES & TEARDOWN (3 SESI: 1.4.15.1 - 1.4.15.3) ---

SESI 1  | Versi 1.4.15.1  | Test Hygiene & Aktivasi Kebijakan Versi 1.4.15.x
  Cakupan : 3 non-fixture FAIL lama (test_v15_s01::test_probe_8, test_phase3::test_05,
            test_s9c::test_04), docstring test_v15_s02:253, bump __init__.__version__
            ke 1.4.15.1 & pastikan test_v15_s08::test_stress_5 tetap sinkron.
  Status  : BELUM DIOTORISASI (menunggu /plan pasca-DOCS-02).

SESI 2  | Versi 1.4.15.2  | Investigasi & Perbaikan Tcl_AsyncDelete (Wave 0 Inti)
  Cakupan : MAP-001 (payung), MAP-004 (XuatCleanupDialog via _on_close), MAP-007
            (Tk Variable & tearDown GC), MAP-008 (sys.excepthook), MAP-009 (worker join).
            Tahap 1 wajib instrumentasi & bisect discover sebelum patch.
  Status  : BELUM DIOTORISASI.

SESI 3  | Versi 1.4.15.3  | Timer & Dialog Worker Teardown Hygiene
  Cakupan : MAP-002 (_mtl_drawer_pending 50 ms poll leak), MAP-003 (MTLSettingsDialog
            WM_DELETE_WINDOW/_poll_job), MAP-005 (executor exit timeout), MAP-006
            (try/except MTLEngine di test connection).
  Status  : BELUM DIOTORISASI.

--- GELOMBANG 1: KESELAMATAN DATA & INTEGRITAS (8 SESI: 1.4.15.4 - 1.4.15.11) ---

SESI 4  | Versi 1.4.15.4  | Multi-File Replace All Lock Safety & Error Visibility
  Cakupan : MAP-011 (.unity3d Translation Lock bypass & remap lock/JP pasca-reload),
            MAP-010 (laporkan file gagal scan, jangan silent skip), MAP-020 (refresh cache).
  Status  : BELUM DIOTORISASI.

SESI 5  | Versi 1.4.15.5  | Single-File Replace All Batch, Undo Order & Multi-Segment
  Cakupan : MAP-012 (try...finally begin_batch), MAP-038 (mutate-before-undo),
            MAP-039 (preservasi seg_texts multi-segmen).
  Status  : BELUM DIOTORISASI.

SESI 6  | Versi 1.4.15.6  | Integritas AST Voice-Cue & Empty-String v2 Round-Trip
  Cakupan : MAP-036 (_get_box_record_span kepemilikan vo_ lintas record perantara),
            MAP-029 (from_v2_text argumen "" tanpa mengganggu sentinel DEF-01 " "),
            serta putusan kontrak CQ-01 (inject_box fallback).
  Status  : BELUM DIOTORISASI.

SESI 7  | Versi 1.4.15.7  | Speaker Rename Multi-Segment & Undo Snapshot/Ordering
  Cakupan : MAP-016 (apply path seg_texts), MAP-065 (undo BoxEditDelta old/new_seg_texts
            dengan isolated 6-step probe + try/finally), MAP-061 (mutate-before-undo
            speaker edit), MAP-017 (mutate-before-undo paste preview).
  Status  : BELUM DIOTORISASI.

SESI 8  | Versi 1.4.15.8  | Mixed CRLF/LF XUAT Splitting & Cleanup Safety
  Cakupan : MAP-023 (pemecahan newline universal di xunity_sync, xuat_index, xuat_cleanup),
            MAP-037 (is_xuat_file_meaningfully_empty Path branch), MAP-026 (rollback report).
  Status  : BELUM DIOTORISASI.

SESI 9  | Versi 1.4.15.9  | XUAT Key Normalization, Escape Parity & Decode Reporting
  Cakupan : MAP-024 (selaraskan norm_search vs normalize_xuat_key), MAP-063 (paritas
            backslash/newline escape_xuat_value), MAP-025 (laporkan file XUAT gagal decode),
            MAP-027 (backup naming find_and_update test-only).
  Status  : BELUM DIOTORISASI.

SESI 10 | Versi 1.4.15.10 | BulkFileDelta Rollback, Close/Open State & Prefs Hygiene
  Cakupan : MAP-018 (v2 parse fallthrough), MAP-019 (rollback bundle reload divergence),
            MAP-021 (checkpoint swallow), MAP-032 (dangling close_file), MAP-033
            (cek hasil open_file di _apply_delta), MAP-034 & MAP-064 (prefs exit & .tmp).
  Status  : BELUM DIOTORISASI.

SESI 11 | Versi 1.4.15.11 | JP-Key Provenance, Dialog Worker Guards & Bundle Edge Cases
  Cakupan : MAP-013 (JP-key Paste/Cut-Undo), MAP-014 (Raw v2 remap), MAP-015 (unregister
            Paste-Replace), MAP-060 (putusan kontrak _clearable_xuat_sets), MAP-030
            (BatchTranslate doc-id guard), MAP-031 (ImportFromXUATDialog reload callback),
            MAP-022 & MAP-028 (putusan AGENTS §4 load-time fingerprint & _get_raw_bytes),
            MAP-035 (hapus cabang _mock_name di text_encoding.py).
            Catatan: Sesi ini dapat dipecah menjadi 11a (JP-Key) & 11b (Worker/Bundle).
  Status  : BELUM DIOTORISASI.

--- GELOMBANG 2: BUG FUNGSIONAL & SIKLUS HIDUP UI (3 SESI: 1.4.15.12 - 1.4.15.14) ---

SESI 12 | Versi 1.4.15.12 | T-03: All Script Stale Purple Highlight
  Cakupan : MAP-040 (satu kontrak visual kartu aktif dari data, perbaiki 4 caller
            pre-mutasi current_box_idx, reset _bind_as_pool_card, L13025 & L13430).
  Status  : ACTIVE — akar masalah terverifikasi sumber, belum diotorisasi kode.

SESI 13 | Versi 1.4.15.13 | T-08a Open Sub-Item (Startup Geometry) + Win32 x64 ctypes
  Cakupan : MAP-041 (regex +-N), MAP-045 (work-area & multi-monitor clamping),
            MAP-046 (post-deiconify re-clamp), MAP-044 (prototipe 64-bit ctypes
            pada _get_monitor_work_area atau delegasi ke _get_work_area).
  Status  : ACTIVE — menunggu /plan & Windows QA multi-monitor/DPI.

SESI 14 | Versi 1.4.15.14 | T-08b-1 Snap-Half ~960 px Reachability & winfo_ismapped Watch
  Cakupan : MAP-042 (minsize & urutan pack agar Save File / Patch Bundle, Revert Box,
            dan All Script / Preview tidak terpotong di ~960 px), MAP-043 (cek L10778).
  Status  : ACTIVE — menunggu /plan & Windows QA 100%/125% DPI.

--- GELOMBANG 3: DEAD CODE KONSERVATIF — OPSIONAL (1 SESI: 1.4.15.15) ---

SESI 15 | Versi 1.4.15.15 | Pembersihan Selektif Dead Code Menyesatkan (Opsional)
  Cakupan : MAP-050 (hanya 4 metode menyesatkan), MAP-051 (_ReplaceRowProxy),
            MAP-054 (duplikat if), MAP-056 (no-op finally).
            TIDAK menyentuh dead code pasif (MAP-052/053 -> tunggu DEF-10) dan
            WAJIB melindungi simbol test-only (MAP-055, has_jp_key, find_and_update,
            clone_boxes). Butuh charter penghapusan terpisah dari Project Lead.
  Status  : VERIFICATION-ONLY (belum ada otorisasi hapus).


================================================================================
BAGIAN 4 — PETA BIG FEATURES & ROADMAP TERTUNDA (DEFERRED PASCA-STABILISASI)
================================================================================
Seluruh item di bawah DIBEKUKAN (DEFERRED) selama masa stabilisasi 1.4.15.x.
Baru dibuka setelah Wave 0-2 bersih (calon rilis minor berikutnya atas izin Lead):

FITUR 1 | T-10 — All Script Hover & Selected Visual Highlight (1 sesi)
  Status  : DEFERRED (dibangun di atas kontrak state visual kartu dari Sesi 12 / T-03).

FITUR 2 | T-08 + T-09 — Redesain Ribbon Responsif & Kontrol Seleksi (1-2 sesi)
  Status  : DEFERRED (memerlukan design sign-off Project Lead; terpisah dari fix T-08b-1).

FITUR 3 | T-05 + T-06 + T-06b — Pemisahan 3 Path Konfigurasi & Prompt Simpan .misora (1-2 sesi)
  Status  : DEFERRED (pisahkan folder konfigurasi, simpan draf .misora vs publish .unity3d,
            dan proposal prompt proyek terpadu).

FITUR 4 | T-07 — Perluasan Tooltip 350 ms ke Label Non-Tombol (1 sesi)
  Status  : DEFERRED (dikerjakan setelah layout T-08/T-09 stabil; memakai clamping T-08a).

FITUR 5 | T-11 -> T-13 — Durable Cross-Session Anchor + Arsip Komit Original=Committed (2 sesi)
  Status  : DEFERRED (T-11 wajib mendefinisikan durable anchor & provenance datamine vs
            plugin-generated — DILARANG pakai runtime Record.uid lintas sesi — lalu
            T-13 menghasilkan arsip komit changed-entries-only di atas T-11).

FITUR 6 | T-12 — Sinkronisasi XUAT Asinkron di Luar UI Thread (1 sesi)
  Status  : DEFERRED / WAIVED (menggantikan waiver S11b2 Option A ~2,899 dtk di UI thread).

FITUR 7 | T-14 — Pipeline CI/CD Packaging Otomatis .zip / .exe (1 sesi)
  Status  : DEFERRED (setelah seluruh stabilitas & fitur inti matang).

FITUR 8 | DEF-10 — Modularisasi Besar misora.py (~24.000 Baris) + Sisa Dead Code Pasif (Multi-sesi)
  Status  : DEFERRED (juga mencakup sisa hygiene MAP-052/053 & unused imports/dead-store).


================================================================================
BAGIAN 5 — RINGKASAN TOTAL SESI YANG DIRENCANAKAN
================================================================================

  1. Dokumen Rekonsiliasi Sekarang (DOCS-02 @ 1.4.15) :  1 sesi (SUDAH CLEARED)
  2. Stabilisasi Wave 0 (Test & Teardown, 1.4.15.1-3) :  3 sesi
  3. Stabilisasi Wave 1 (Data Safety, 1.4.15.4-11)    :  8 sesi (atau 9 jika Sesi 11 dipecah)
  4. Stabilisasi Wave 2 (UI & Lifecycle, 1.4.15.12-14):  3 sesi
  5. Stabilisasi Wave 3 (Dead Code Selektif, Opsional):  1 sesi (1.4.15.15)
  ------------------------------------------------------------------------------
  SUBTOTAL FASE STABILISASI (SAMPAI APLIKASI SOLID)   : 15 s.d. 16 sesi (+ DOCS-02)

  6. Fase Big Features (T-10, T-08/09, T-05/06, T-07,
     T-11/13, T-12, T-14; belum termasuk DEF-10)      :  8 s.d. 10 sesi
  ------------------------------------------------------------------------------
  ESTIMASI TOTAL KESELURUHAN (STABILISASI + FITUR)    : 24 s.d. 27 sesi (plus DEF-10)

LANGKAH EKSEKUSI SEGERA:
  1. Jalankan perintah Proceed DOCS-02 (Rev 1.5 + Safeguards S-1/S-2) di Antigravity.
  2. Verifikasi output gate verbatim -> commit & push kedua repo (Editor & Reference).
  3. Mulai Sesi 1 (v1.4.15.1) dengan /plan read-only untuk Wave 0 Test Hygiene &
     aktivasi skema versi 1.4.15.x.
================================================================================


Kalau Anda sudah selesai menjalankan **`DOCS-02` Rev 1.5** di Antigravity dan meng-commit/push kedua repo, kabari saya SHA baru Editor-nya — saya langsung siapkan prompt `/plan` read-only untuk **Sesi 1 (`v1.4.15.1`)**!



PART 5 — SUMMARY OF TOTAL PLANNED SESSIONS
================================================================================

1. Current Reconciliation Document (DOCS-02 @ 1.4.15) :  1 session (ALREADY CLEARED)
2. Wave 0 Stabilization (Test & Teardown, 1.4.15.1-3) :  3 sessions
3. Wave 1 Stabilization (Data Safety, 1.4.15.4-11)    :  8 sessions (or 9 if Session 11 is split)
4. Wave 2 Stabilization (UI & Lifecycle, 1.4.15.12-14):  3 sessions
5. Wave 3 Stabilization (Selective Dead Code, Optional):  1 session (1.4.15.15)
------------------------------------------------------------------------------
STABILIZATION PHASE SUBTOTAL (UNTIL APPLICATION IS SOLID): 15 to 16 sessions (+ DOCS-02)

6. Big Features Phase (T-10, T-08/09, T-05/06, T-07,
T-11/13, T-12, T-14; excluding DEF-10)            :  8 to 10 sessions
------------------------------------------------------------------------------
OVERALL ESTIMATED TOTAL (STABILIZATION + FEATURES)   : 24 to 27 sessions (plus DEF-10)

IMMEDIATE EXECUTION STEPS:
1. Execute the "Proceed" command for DOCS-02 (Rev 1.5 + Safeguards S-1/S-2) in Antigravity. 
2. Verify the output gate verbatim -> commit & push to both repositories (Editor & Reference). 3. Begin Session 1 (v1.4.15.1) with /plan read-only for Wave 0 Test Hygiene &
activation of the version 1.4.15.x schema.