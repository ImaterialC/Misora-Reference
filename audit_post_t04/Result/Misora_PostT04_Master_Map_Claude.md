# Misora Post-T-04 — Master Map hasil 15 laporan AI

**Penyusun:** Claude (Independent Technical Reviewer & Audit Synthesizer), read-only
**Baseline yang diklaim laporan:** `Misora-Editor` `main` @ `8affb7c53b6af6047ace423c7e4d830a978eb644`, v1.4.15
**Catatan penting:** tidak ada baris source yang saya verifikasi langsung. Semua isi di bawah adalah konsolidasi isi laporan. Status bukti tidak dinaikkan hanya karena banyak AI mengulanginya.

Kode laporan: **CL** = Claude.md, **CS** = ClaudeSonnet-5-5.txt, **CX** = GPTCodex5.6TerraH, **GC** = GeminiCarbon, **GN** = GeminiNeon, **GK** = Grok1, **MM** = Mistral, **Q1** = Qwen4Max, **Q2** = Qwen4Max2, **ZA** = ZAIAgent, **CP** = ChatGPT-Post T04, **TM** = ChatGPT5.4TerraMax, **MA** = Meta AI, **C1** = ChatGPT1, **ZW** = ZAIWeb.

Skala severitas: P1 = data loss dengan pemicu realistis; P2 = integritas bermasalah yang kondisional/terlihat; P3 = dampak kecil atau butuh double fault; P4 = informasi.

---

## 1. Inventaris laporan dan matriks cakupan

| Laporan | Basis source yang diklaim | Temuan | Masalah grounding |
|---|---|---|---|
| CX | `git show` di SHA pinned | 4 + dead code | Label `CONFIRMED + SOURCE-OBSERVED` tidak sah (tidak ada yang dijalankan) |
| TM | Checkout lokal `D:\`, pinned | 3 | Tidak ada |
| CP | Blob `misora.py` penuh (24.004 baris), pinned | 9 | Mirror Dropbox tidak diperiksa |
| GK | Blob GitHub di SHA pinned | 9 | Tidak ada |
| Q2 | Raw pinned + split parts; SHA-256 `cae07e6e` cocok dengan symbol index | 11 | Nomor baris `core/*` sebagian perkiraan (`~1020`, `~11520`) |
| ZA | Clean tree, SHA-256 cocok index, zero-edit gate | 13 | Judul SCAN-012 "21 simbol", ringkasan "15 + 2 kept" |
| CS | Working tree upload tanpa `.git`; SHA-256 `cae07e6e` cocok | 16 | SHA `8affb7c5` tidak terverifikasi (hanya inferensi dari hash) |
| MM | Working tree, `git` tidak terpasang | 15 | Commit hash tidak diverifikasi |
| CL | Salinan Google Drive | 8 | GitHub `main` publik stale (12.144 baris); SHA tidak terkonfirmasi; sempat melihat judul SCAN-001 agen lain |
| GC | Workspace/Drive | 8 | Dangkal, tanpa eksekusi, banyak file tidak dibaca |
| GN | Drive/workspace | 18 | Banyak label P0/P1 tanpa probe; konflik dengan Q1 (C-1) |
| Q1 | Hanya ±905 baris pertama `misora.py` | 13 | Temuan `misora.py` SCAN-011/012 `UNABLE TO FETCH`; temuan `core/*` ada probe dieksekusi |
| MA | Tidak ada; mengutip laporan lama | 14 | Semua `REPORTED + NEEDS-REPRO`, banyak `UNABLE TO FETCH`; tanpa bobot korobrasi |
| C1 | n/a | 0 | Stub; hanya mencatat `PROJECT_STATE.md` masih menyebut baseline `b50c75e` |
| ZW | n/a | 0 | **Salah tugas**: review T-01 Rev 2 di baseline `648cb52`; dibuang |

- `misora.py` 24.004 baris, SHA-256 `cae07e6e…` cocok dengan symbol index (CS, Q2). Index mencatat revisi `02de57f`; Q1 menyimpulkan `8affb7c5` hanya mengubah docs (inferensi).
- CL dan CS sama-sama keluarga Claude, korobrasi keduanya lebih lemah dari dua AI berbeda.
- 13 laporan substantif, 1 ungrounded (MA), 2 non-laporan (C1, ZW).

---

## 2. Master Map

"Overlap OPEN_ISSUES" hanya berdasar kutipan di laporan, bukan dari file.

### Wave 0 — test reliability dan infrastruktur

| Map ID | Severitas | Status bukti | Target | Akar masalah | Laporan | Overlap | Verifikasi |
|---|---|---|---|---|---|---|---|
| MAP-001 | P2 (test infra) | SOURCE-OBSERVED + NEEDS-REPRO (hipotesis) | `destroy()` 2720-2877, `_on_root_destroy` 2630-2718, thread 14403/18500/22454 | `destroy()` tak join worker search/scan/MTL; closure thread memegang `self`; `sys.excepthook` menahan app; Tk Variables dilepas GC di thread lain | CL, CS, CX, GC, GN, GK, MM, Q1, Q2, ZA, CP (12 dari 13; TM: watch tetap) | Ya: watch `Tcl_AsyncDelete` | Bisect urutan `discover`; `gc.get_referrers(app)` setelah `destroy()` dengan MTL worker aktif |
| MAP-002 | P3 (test infra) | SOURCE-OBSERVED | `tests/test_s8b3…:73-77`, `s8b2:71-83`, `s4:45`, `s5:41` | 13 root Tk per run monolitik; 8 dari 13 modul tanpa `gc.collect()` di tearDown; 2 modul tanpa isolasi `CONFIG_PATH` | ZA, CX, Q1 | Terkait watch yang sama | Tambah `gc.collect()`, jalankan `discover` monolitik berulang |
| MAP-003 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | `_mtl_drawer_pending` 17975/18133-18139; `MTLSettingsDialog` 22883/23015; test-connection worker 23059 | Cancel batch MTL membuat poll 50 ms tak berhenti; `WM_DELETE_WINDOW` ditimpa sehingga `_poll_job` bocor; worker tanpa try/except; executor non-daemon menahan proses | CS, GN, MM, CP | - | Mock `translate` tidur 2 dtk, cancel, pantau `after` tersisa |
| MAP-004 | Doc/hygiene | SOURCE-OBSERVED | Audit Priority-Watch `04_` | `misora.py:14403` adalah search worker, bukan XUAT index worker (19126, sudah di-join) | ZA | n/a | Koreksi dokumen |

**Celah:** tidak ada laporan yang membahas 3 hygiene FAIL non-fixture dan docstring basi `test_v15_s02…:253`.

### Wave 1 — data safety, silent failure, edge case

| Map ID | Severitas | Status bukti | Target | Akar masalah | Laporan | Overlap | Verifikasi |
|---|---|---|---|---|---|---|---|
| MAP-005 | P2-rendah | SOURCE-OBSERVED + NEEDS-REPRO | `on_replace_all` 15389-15424 | Scan per-file `except Exception: pass`; file gagal baca tak dilaporkan; bisa "No matches" atau penggantian parsial; bundle dimuat sinkron di UI thread (CS) | CL, CS, CX, GC, GK, MM, Q2, ZA, CP | AST `except pass` L15420 | Dua file, satu non-UTF-8 berisi kata kunci |
| MAP-006 | Belum bisa dinilai (GN: P1) | REPORTED, sumber tunggal | `on_replace_all` 15460-15479, 15528-15549 | Replace All pada bundle menimpa box terkunci karena UID baru tak cocok `locked_box_uids`; lock/JP key hilang setelah reload | GN | - | Bundle dengan box terkunci, Replace All |
| MAP-007 | P2-rendah | SOURCE-OBSERVED + NEEDS-REPRO | `_apply_delta` BulkFileDelta 15940-15975 | `from_v2_text` gagal → jatuh ke `plain_text`; `entry["doc"]`/`current_doc` tak sinkron; GK/ZA: dirty bisa ter-clear | GC, GK, CS, ZA, GN, MA | `except pass` 15966 | Undo BulkFileDelta dengan v2 rusak |
| MAP-008 | P3, naik P2 jika dirty hilang | SOURCE-OBSERVED + NEEDS-REPRO | `_apply_delta` rollback 15985-16018 | Reload bundle gagal saat rollback ditelan; user diberi "safely rolled back" | CS, MM, CP, GK, MA | `except pass` 15999/16032 | C-8 |
| MAP-009 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | `_apply_delta` 15691-15732; `close_file` 16311-16318; `open_file` 9608-9611 | Hasil `open_file(target)` tak dicek; delta bisa diterapkan ke dokumen salah; state aktif menggantung | CL, ZA | Prune delta AGENTS §16 | Baca `open_file` (9516+) |
| MAP-010 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | `_record_saved_checkpoint` 10963-10980 | `to_v2_text()` gagal → checkpoint tak diperbarui; arah dampak diperdebatkan | GC, CS, Q2, GK, GN, CP | `except pass` L10979 | C-7 |
| MAP-011 | P2 kondisional | SOURCE-OBSERVED + NEEDS-REPRO (probe Q1) | `text_encoding.py:130-135`, `xuat_cleanup.py:360-380, 926-929`, `xunity_sync.py:299-318, 419-420, 581-593`, `xuat_index.py:441-443` | XUAT dengan EOL campuran dipecah hanya di EOL dominan → entri bergabung (false-empty, hilang saat cleanup, update gagal) | GN, CS, Q1, ZA, GC, MA | - | C-2 |
| MAP-012 | **Belum dapat dinilai (P0 vs S1 vs tak ada)** | Dipersengketakan | `core/story_ast.py:455-479` `_get_box_record_span` | Pencarian voice cue ke belakang: GN bilang melewati batas; Q1 bilang berhenti di record pertama | GN, Q1 | - | C-1 |
| MAP-013 | P2 | SOURCE-OBSERVED + NEEDS-REPRO (probe Q1) | `story_ast.py:596-677` `inject_box`; `misora.py:12994-13012`, `18956-18995` | `seg_texts` tak cocok jumlahnya meratakan multi-segmen tanpa error; rename speaker memanggil `inject_box` tanpa `seg_texts` | Q1, GN | - | Probe Q1: 3 segmen, `seg_texts` 2 elemen |
| MAP-014 | Belum dinilai (GN: P1) | REPORTED, sumber tunggal | `story_ast.py:143-178, 1067-1077` | Arg kosong → baris kosong di `to_v2_text()`; `from_v2_text` memotong record | GN | - | Round-trip record dengan arg kosong |
| MAP-015 | P3 (watch, T-11) | SOURCE-OBSERVED + NEEDS-REPRO; mekanisme saling bertentangan | `misora.py:9775-9786, 11433-11447, 13787-13871, 15800-15831, 10250`; `story_ast.py:942-963`; `xunity_sync.py:168-182` | Box dari paste/insert/undo UID baru tanpa JP key asli; sync melewatinya, `_clearable_xuat_sets` menghapus mark modifikasi tanpa umpan balik | TM, MM, CS, GN, Q1, Q2, MA | Ya: F-GPT-07 / T-11 | C-4 |
| MAP-016 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | `xunity_sync.py:262-331, 406-422` | File XUAT tak terbaca dilewati diam-diam; backup `find_and_update` kehilangan `.txt` dan bisa menimpa dalam detik sama; scanner AST tak menandai swallow `return/continue` | Q1, MM | - | Probe Q1 |
| MAP-017 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | `xuat_cleanup.py:1020-1027` | Restore rollback gagal tetap dilaporkan `rolled_back` | Q1, Q2, GN | `except pass` L1025 | Monkeypatch restore agar melempar |
| MAP-018 | Belum dinilai (GN: P2) | REPORTED, sumber tunggal | `xunity_sync.py:149-154, 424-430` | Normalisasi key `batch_sync` beda dari `XuatIndex` (`\=`, tag NGUI) | GN | - | Edit dialog ber-`=`, Save |
| MAP-019 | P3 (hipotetis) | SOURCE-OBSERVED + NEEDS-REPRO (probe Q1) | `core/bundle_io.py:161-172` | `_get_raw_bytes` fallback `b""` → gate SHA-256 non-target bisa vacuous; memperluas, bukan membatalkan, "7-gate verified" | Q1 | - | Baca 161-172, cek jangkauan objek nyata |
| MAP-020 | P2, butuh keputusan Project Lead | SOURCE-OBSERVED + NEEDS-REPRO | `bundle_io.py:204-205, 300-303` | Fingerprint disk hanya saat save dimulai; bundle diubah eksternal setelah dibuka tertimpa diam-diam | CS | AGENTS §4 maksud | Ubah file saat terbuka, Save |
| MAP-021 | P2 kondisional | SOURCE-OBSERVED + NEEDS-REPRO | `BatchTranslateDialog._poll_worker_queue` 23919-23947, `_on_close` 23802, `grab_set` 23718 | Hasil worker diterapkan per indeks ke `current_doc` tanpa identitas dokumen (`TranslatorAssistantDialog` 23470-23474 punya guard) | CL, MM, GK | AGENTS §6 stale-result | C-3 |
| MAP-022 | P3-P4 | Campuran (sebagian REPORTED) | prefs 3103; `_on_apply_import` 21800-21802; `write_atomic_encoded` 190-191; `Box.__deepcopy__` 317 (MA, `UNABLE TO FETCH`) | Kumpulan kecil sumber tunggal | ZA, CS, Q1, MA | - | Triase dulu |

### Wave 2 — UI dan lifecycle

| Map ID | Severitas | Status bukti | Target | Akar masalah | Laporan | Overlap | Verifikasi |
|---|---|---|---|---|---|---|---|
| MAP-023 | P2 | Mekanisme: SOURCE-OBSERVED + NEEDS-REPRO. Gejala: CONFIRMED menurut OPEN_ISSUES (dikutip GK, MM, Q2, ZA) | `on_next_box` 13409-13412, `on_prev_box` 13387-13392, `_navigate_pinned_speaker` 13348-13364, `_jump_to_speaker` 7016-7019, `_focus_continuous_box` 12459, `_set_as_active_card` 12094-12097 | Caller menaikkan `current_box_idx` dulu → `old_idx == new_idx` → guard melewati un-highlight. Klik kartu aman (menangkap `old_idx` sebelum mutasi, 12347-12350) | CL, CS, CX, GC, GN, GK, MM, Q2, ZA, CP (10 dari 13) | Ya: T-03 | Probe CL: `_focus_continuous_box(0)`, `on_next_box()`, cek `highlightthickness` dan badge kartu 0 |
| MAP-024 | P3 (sekunder) | SOURCE-OBSERVED + NEEDS-REPRO | `_bind_as_pool_card` 12041-12060, `_layout_as_visible_cards` 12188-12220 | Kartu pool didaur ulang tanpa reset visual state; kartu aktif yang discroll keluar bisa muncul ungu sebagai box lain | TM, Q1, MA (CL: layout tak me-restyle) | Ya: T-03 | Aktifkan kartu, scroll keluar, rebind. Relevan setelah MAP-023 tertutup |
| MAP-025 | P2 | Regex: SOURCE-OBSERVED (CL dan CS menjalankan, GN mengonfirmasi). Dampak layar: NEEDS-REPRO | `sanitize_window_geometry` 734-763; pemanggil 2417-2425, 3067; `_deferred_restore` 2456-2512 | (a) regex menolak offset `+-N` → lolos tanpa clamp; (b) hanya ukuran layar primer (tanpa work area; `_get_work_area` 202-252 tak dipakai); (c) tak dikoreksi setelah deiconify | CL, CS, GN, GK, MM, Q2, ZA, GC, CP, MA | Ya: T-08a sub-item | C-6 |
| MAP-026 | P2 (UI; Save tetap lewat Ctrl+Shift+S) | SOURCE-OBSERVED + NEEDS-REPRO | `__init__` 2121-2125, action bar 9092-9132 | `minsize(980,620)` lebih lebar dari snap-half 960 px; bar kanan tak wrap | CX, GC, GN, GK, MM, Q2, ZA, CS, CP (+MA) | Ya: T-08b | C-12 |
| MAP-027 | P4 (L10778 mungkin P3) | SOURCE-OBSERVED (konsensus: benign) | 10778, 13756, 13767, 13770, 23597 | Re-pack idempoten atau fallback offset ruler; bukan pola dual-pack T-01 | Benign: CL, CS, GK, MM, ZA, TM, CP. Cenderung bug: GN, GC, Q2, Q1 | T-01 selesai | C-9 |
| MAP-028 | Belum dinilai (GN: P2) | REPORTED, sumber tunggal | `_get_monitor_work_area` 7132-7167 | Tanpa `argtypes/restype` (beda dengan `_get_work_area`) | GN | - | Baca source |

### Wave 3 — dead code (konservatif, jangan dicampur bugfix)

| Map ID | Severitas | Status bukti | Target | Catatan | Laporan | Verifikasi |
|---|---|---|---|---|---|---|
| MAP-029 | P3-P4 | **Dipersengketakan** (C-10) | `xuat_cleanup.py:110`, `font_manager.py:223`, `xunity_sync.py:188`, `misora.py:1626, 10632, 10640, 10681, 10689, 12514, 16906, 20768, 21424` | Subset menyesatkan: `_on_cont_mousewheel`, `_resize_cont_canvas` (`itemconfig(None, …)` akan melempar lalu ditelan), `_card_shortcut_wrap`, `_nearest_continuous_box_to_index`, seluruh `_ReplaceRowProxy` | VERIFIED: CX, TM, GK, GN, MM, ZA, CS, CP. UNVERIFIED: CL, GC, Q2 (CP untuk 3 simbol kompatibilitas). Q1: substring-only | Satu `git grep -w` per simbol di `8affb7c5` incl. `tests/` dan `.bat` |
| MAP-030 | P4 | UNVERIFIED-DEAD | `assets/preview_frames.py:200-392`, `core/xuat_index.py:488-507`, `assets/icon.py:235 clear_icon_cache` (test-only), `has_jp_key` (hanya test), ZA +9 simbol | Sisa API fitur lama | GN, CP, CS, MM, ZA | Grep di tests dan `__all__` |
| MAP-031 | P4 / DEFERRED | SOURCE-OBSERVED (GN) / lint (ZA) | `apply_ngui_wrapper` 7634-7639; unused imports, konstanta mati, dead-store | Kebersihan kode | GN, ZA | Tunda ke DEF-10 |

---

## 3. Log konflik dan perbedaan

| # | Konflik | Satu pengecekan source yang menyelesaikannya |
|---|---|---|
| C-1 | `_get_box_record_span`: GN P0 (menghapus semua box sebelumnya; `break` di dalam `if`). Q1: `break` di luar `if` (hanya orphan voice cue, S1). Indentasi satu baris menentukan segalanya. | Buka `core/story_ast.py:468-479` di `8affb7c5`, jalankan probe 5 record GN. |
| C-2 | EOL campuran: GN P1, CS P1 kondisional, Q1 S2, ZA P3. Probe Q1 (`"# comment\nJP=EN\r\n"` → false-empty) mendukung GN/CS. | `detect_encoding_and_decode(b"a=1\r\nb=2\nc=3\r\n")`, lalu `find_and_update`, `batch_sync`, `execute_cleanup`; cek apakah `text` dinormalisasi. |
| C-3 | Batch Translate: MM High, CL P2 butuh repro, GK P3 laten (`grab_set`). Klaim "guarded" Q2 hanya untuk poller lain. | Tutup dialog saat batch jalan; cek `grab_current()`; coba `open_file(B)`. |
| C-4 | JP key box baru. TM: tak terdaftar → dilewati. CS, GN: English terdaftar sebagai JP key. Q2: konsisten via `clean_text`. MM: shared-UID dibantah. MA: UID bersama (REPORTED). | Baca fungsi memuat `9775-9786` dan `_build_xuat_batch_targets`; paste→insert→edit→Save (Sync XUAT); cek `get_jp_key(new_uid)` dan file XUAT. |
| C-5 | T-03: pra-mutasi indeks (10 laporan) vs daur ulang kartu pool (TM, Q1, MA). Bisa keduanya. | Baca `_bind_as_pool_card` 12041-12060 dan `_layout_as_visible_cards` 12188-12220: ada reset `_apply_as_card_visual_state` atau tidak. |
| C-6 | T-08a: GC bilang koordinat negatif di-clamp; CL/CS/GN bilang regex menolak `+-N`; ZA bilang title bar dijamin di primer; Q2: `x=1790` lolos dengan 130 px terlihat. | Jalankan `sanitize_window_geometry` dengan `"1200x800+-1920+0"` dan `"1936x1056+-8+-8"`; tangkap `self.geometry()` asli di Windows setelah drag ke monitor kiri. |
| C-7 | `_record_saved_checkpoint` gagal: CS bilang baseline lama bertahan → undo ke konten lama dianggap bersih padahal disk beda. Q2/GC bilang dirty tetap (fail-safe). | Baca `_evaluate_checkpoints_for_op` (~11014-11016): apakah key lama dihapus sebelum hash baru dihitung. |
| C-8 | `_apply_delta` rollback: CP bilang save berikutnya bisa menimpa disk dengan memori basi (P2). MM bilang dirty tetap True (P3). | Baca `15985-16018`: apakah dirty ditandai setelah reload gagal. |
| C-9 | L10778: GN bilang bug kelas T-01 (L10722 sudah pakai `_is_widget_packed()`). Lainnya: idempoten. | Root withdrawn: bandingkan `winfo_manager()` vs `winfo_ismapped()` di `cb_dialogue_select`; cek apakah `pack(after=…)` mengubah urutan. |
| C-10 | Label dead code: VERIFIED (CX, TM, GK, GN, MM, ZA, CS) vs UNVERIFIED (CL, GC, Q2; CP untuk 3 simbol). Judul ZA "21" vs ringkasan "15 + 2". MM hanya mempromosikan 10 dari 12. | Satu `git grep -n -w <sym> 8affb7c5 -- '*.py' '*.bat'` per simbol. |
| C-11 | `core/bundle_io.py` "terverifikasi" vs Q1/CS: bukan kontradiksi, keduanya menambah batas. | Baca `161-172`, `204-205`, `300-303`. |
| C-12 | Akar clipping T-08b: konflik `minsize` (konsensus), urutan pack terbalik (GN), korelasi saja (CS, CP). | Pada ~960 px ukur `winfo_width()` dan `winfo_rootx()+width` tombol Save/Revert di DPI 100% dan 125%. |
| C-13 | Inflasi severitas: GN P0 untuk MAP-012; P1 untuk MAP-004/006/014/023/025/026; GK P1 untuk T-03; GC/GN P1 untuk Tcl. Semua diturunkan ke skala di atas; tak ada P0/P1 tanpa probe. | - |
| C-14 | CX menulis `CONFIRMED` padahal tak ada yang menjalankan apa pun; diturunkan ke `SOURCE-OBSERVED + NEEDS-REPRO`. | - |

---

## 4. False positive, halusinasi, dan potongan feature-freeze

| Item | Alasan |
|---|---|
| ZW (seluruh laporan) | Review rencana T-01 Rev 2 di baseline `648cb52`; bukan tugas ini; nol temuan |
| C1 (seluruh laporan) | Stub tanpa temuan; hanya berguna sebagai catatan drift `PROJECT_STATE.md` (`b50c75e`) |
| MA SCAN-004 (`_on_app_exit` abort diam-diam) | Bertentangan dengan F-GPT-03 terverifikasi; CS menyatakan sapuan cleanup benign; hanya REPORTED |
| MA SCAN-005 (JP Doc A bocor ke Doc B) | Dibantah CS: UID dari counter global `itertools.count` |
| MA SCAN-006 (UID bersama pada clone/insert) | Dibantah MM: Record UID baru, monoton |
| MA SCAN-001/002/003/007/009/010/014 | Tanpa snippet/pembacaan source; hanya ulang dari laporan lama |
| MM SCAN-008 (shared-UID drift) | Dibantah di level kode; sub-klaim diturunkan, tetapi setengah F-GPT-07 (provenance JP) tetap hidup di MAP-015 |
| `L3100`, `L16337`, `L21800`, `L15665/15673`, `_on_app_exit L2620/2622` | Benign (CS, Q2, CL). Pengecualian P4: `_on_apply_import` menjalankan `_xuat_cleanup_dialog = None` meski `_on_close()` gagal (MAP-022) |
| `winfo_ismapped` ×5 sebagai bug T-01 | Mayoritas benign; sisa kemungkinan hanya L10778 (MAP-027) |
| Rekomendasi refactor (Q1: pindahkan fault injection ke test; ZA: unused imports, dead-store) | DEFERRED ke DEF-10 |
| Penghapusan dead code apa pun | Tidak ada yang diotorisasi (Opsi b, tiga tingkat) |
| Fitur/UI baru (T-05..T-14) | Tidak diajukan laporan mana pun |

---

## 5. Urutan eksekusi yang diusulkan (8 slice, Wave 0 → 3)

S-C diletakkan paling awal di Wave 1 karena severitas MAP-012 masih terbuka; kalau klaim P0 GN benar, ia mengalahkan semua yang lain.

1. **S-A (Wave 0, hanya test):** isolasi harness (MAP-002) dan bisect Tcl, plus 3 hygiene FAIL non-fixture dan docstring `test_v15_s02:253`. Hasil: reproduksi deterministik.
2. **S-B (Wave 0, produk):** teardown dan worker lifecycle (MAP-001, MAP-003, koreksi doc MAP-004), setelah S-A membuktikan penyebab.
3. **S-C (Wave 1, verifikasi saja):** MAP-012 (C-1), MAP-014, MAP-011 (C-2), MAP-019/020, MAP-015 (C-4) sebagai probe tanpa patch.
4. **S-D (Wave 1):** integritas hasil multi-file/async: MAP-005 (+MAP-006 bila terbukti), MAP-016/017, MAP-021.
5. **S-E (Wave 1):** kegagalan undo/open_file: MAP-007, 008, 009, 010; jawab C-7 dan C-8 lebih dulu.
6. **S-F (Wave 2):** T-03 (MAP-023, TDD dari probe CL dan CX). MAP-024 hanya jika gejala masih muncul.
7. **S-G (Wave 2):** T-08a (MAP-025) dan T-08b (MAP-026), plus MAP-027 L10778 dan MAP-028 bila terbukti; butuh QA manual Windows.
8. **S-H (Wave 3, verifikasi saja):** satu gate `git grep` untuk MAP-029/030 (C-10); tanpa penghapusan.

---

## Verification Boundary

**Dibaca:**
- Semua 15 file di `Result.zip`. Enam laporan (CX, TM, GC, CL, ZW, C1) dibaca utuh.
- Delapan laporan lain (CP, GN, GK, MM, Q1, Q2, ZA, CS) dan MA dibaca terpilih: header, label severitas/evidence, lokasi, mekanisme, tabel ringkas, dan beberapa snippet kunci (MAP-012, MAP-020, MAP-015, MAP-029). Snippet lain tidak diperiksa.
- Dari MM, daftar rinci 2 dari 12 simbol yang tidak dipromosikan belum saya lihat.

**Tidak dilakukan:**
- Tidak membuka file `Misora-Editor` di `8affb7c5`, tidak menjalankan probe, tidak menjalankan test.
- Tidak membaca `OPEN_ISSUES.md`, `PROJECT_STATE.md`, `CONTEXT_ROUTER.md`, symbol index, `01_ast_static_report.md`, `04_priority_watch_audit.md`, atau index `misora_parts`. Kolom "Overlap OPEN_ISSUES" bersumber dari kutipan laporan.
- Jumlah korobrasi (mis. "10 dari 13") dan klaim "tidak dibahas laporan mana pun" adalah hitungan saya dari bacaan terpilih di atas.
