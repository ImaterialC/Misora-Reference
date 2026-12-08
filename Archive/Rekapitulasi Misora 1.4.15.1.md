================================================================================
MISORA: STORY EDITOR — BUKU CATATAN AKTIF (TERSARING & URUT PRIORITAS)
================================================================================
Diperbarui   : 2026-12-03 (sinkron dengan main @ c15b2b65 / PR #3)
Baseline Kode: v1.4.15.17 @ 84da761c (638 tes otomatis, 0 gagal non-fixture)
Rilis Publik : 1.4.15 (v1.5.0 CANCELLED / NOT RELEASED / NOT AUTHORIZED)
Fase Proyek  : FEATURE FREEZE — Wave 0, Wave 1 & Wave 2 (T-03, T-08a) SELESAI
Arsip Selesai: docs/archive/ISSUE_HISTORY.md & docs/research/POST_T04_AUDIT.md
================================================================================

[1] BUG & LAPORAN AKTIF (URUT PRIORITAS — WAJIB REPRO / PERBAIKAN DULU)
--------------------------------------------------------------------------------

[T-15] [P1 — WAJIB SEGERA] (ex ITEM-02 · REPORTED + NEEDS-REPRO di v1.4.15.17)
  Copy/Paste Eksternal & Pindah File Merusak Metadata / Menyalin Box File Lama
  - Dilaporkan pada : v1.4.15.11 (wajib repro ulang pada live v1.4.15.17)
  - Langkah Repro   :
      1. Buka file/project A, Copy All Box termasuk Box 0 (metadata).
      2. Paste ke website atau Notepad (di luar Misora).
      3. Pindah ke file/project B, Copy All Box termasuk Box 0.
      4. Paste ke website/Notepad saat jendela Misora sedang inactive.
      5. Aktual: box dari project A tersalin ke project B & merusak metadata.

[T-16] [P2] (ex ITEM-05 · REPORTED + NEEDS-REPRO di v1.4.15.17)
  Popup Informasi XUAT Karakter Sedikit Muncul Tidak Relevan Saat Save
  - Gejala : Intermittent/sulit direproduksi; saat Save tiba-tiba muncul popup
             informasi terjemahan XUAT berkarakter sedikit yang tidak nyambung.
  - Aksi   : Audit seluruh pemanggil popup/peringatan XUAT di jalur on_save.

[T-08b] [P2] (MAP-043 · CONFIRMED + PARTIAL-QA · TERKUNCI KE T-08)
  Tata Letak Snapped Half-Screen (~960px @ 100% DPI / ~768px @ 125% DPI)
  - Status QA (v1.4.15.17): M-3..M-5 PASS (status bar & switch view aman);
                            M-1 & M-2 NOT PASS (butuh redesain ribbon T-08).
  - Penutupan: Menunggu redesain ribbon T-08 pasca-Feature Freeze lalu QA ulang.

================================================================================
[2] PROPOSAL UX, SAFETY GUARD & FITUR AKTIF (TERTAHAN FEATURE FREEZE)
--------------------------------------------------------------------------------

--- PRIORITAS P2 (UX INTI & ANTI-FREEZE) ---

[T-08] [P2] (u-11 · membuka kunci T-08b M-1/M-2)
  Redesain Ribbon 4 Baris Responsif (Info / View Nav / MTL-AI-Edit / NGUI)
  - Stabilkan posisi Prev/Next, uji di 768p / 125% DPI, evaluasi opsi sembunyi
    View-type & kopel visibilitas Title/Subtitle. Wajib mockup & sign-off Lead.

[T-17] [P2] (ex ITEM-03)
  Pre-Scan Warning + Dialog Pemilih 4 Scope Sebelum Menjalankan Replace All
  - Tampilkan peringatan SEBELUM scan dimulai (bukan sesudah) agar pengguna
    baru tidak terkena freeze saat tak sengaja menscan Whole Game / BepInEx.

[T-18] [P2] (ex ITEM-04 · pasangan T-17 & T-22)
  Penambahan Scope ke-4 pada Replace: Current File (1 File Aktif Saja)
  - 4 scope tegas: (1) Current File, (2) Project / Opened Files,
    (3) Selected Folder, (4) Whole Game / Translation Root.

[T-19] [P2] (ex ITEM-01 · selaraskan dengan T-09)
  Select All Secara Default Wajib Menyertakan Box 0 (Metadata)
  - Tidak ada alasan UX untuk mengecualikan Box 0 saat memilih semua box.

--- PRIORITAS P3 (TERMINOLOGI, BATCH INJECT & WORKFLOW) ---

[T-05] [P3] (u-01 · pasangan T-22)
  Redesain Path & Penamaan Folder Konfigurasi
  - Pisahkan Game Folder, RedirectedResources, dan XUnity.AutoTranslator Text
    Folder tanpa asumsi framework tunggal (BepInEx / Daring Tact).

[T-22] [P3] (ex ITEM-08 · selaraskan dengan T-05)
  Penyeragaman Istilah "Project" vs "Game" / "Game Folder"
  - "Project" = sesi file yang dibuka (.misora), status dirty & terjemahannya.
  - "Game" / "Game Folder" = seluruh direktori terjemahan Priconne Re:TL.

[T-21] [P3] (ex ITEM-06)
  Ubah Istilah "Apply" Menjadi "Inject" untuk Alur .unity3d (Ctrl+Shift+S)
  - Membedakan injeksi biner .unity3d dari apply teks biasa di seluruh UI.

[T-20] [P3] (ex ITEM-07)
  Fitur Batch "Inject All" untuk Seluruh Project (Semua Opened Files)
  - Wajib dialog peringatan pra-eksekusi yang menampilkan daftar jelas:
    (a) file dirty yang akan di-inject, dan (b) file bersih yang di-skip.

[T-06] [P3] (u-03a)
  Pisahkan Direktori Default Save untuk .misora vs Inject .unity3d (Ctrl+Shift+S)

[T-06b] [P3] (MAP-046 · REPORTED + NEEDS-REPRO / PROPOSAL)
  Cek Perilaku Close (x) & Proposal Prompt Simpan .misora Saat Tutup Terakhir

[T-09] [P3] (u-12 · cek irisan S11e & T-19)
  Kontrol Eksplisit Insert Box / Replace Box / Tri-State Select All Box

[T-10] [P3] (u-06 · dibangun di atas kontrak T-03)
  Highlight Visual Level-Seleksi Kartu di All Script (Berdampingan Active Box)

--- PRIORITAS P4 (POLISH) ---

[T-07] [P4] (u-07 · kerjakan setelah T-08/T-09 stabil)
  Perluas Lazy Tooltip 350 ms ke Label/Panel Informatif Terpilih

================================================================================
[3] MANUAL QA LEGACY YANG MASIH TERTUNDA (NEEDS-REPRO / MANUAL-PENDING)
--------------------------------------------------------------------------------
- Verifikasi repro T-15 (P1) & T-16 (P2) di v1.4.15.17.
- Verifikasi laporan v1.4.0: Ribbon Cut setelah navigasi & Paste Box (2 view).
- Konfirmasi repro Q-04.1.2 / Q-04.1.3 (MAP-046).
- Smoke test S11c (Undo pasca-Import XUAT), S11d (Q-08 Synopsis Undo/Redo,
  Q-11 DeepL Globe), dan Import XUAT pada folder nyata BepInEx\Translation\en\Text.

================================================================================
[4] WAVE 3 — DEAD CODE VERIFICATION-ONLY (P4 · DEC-20 · NOL IZIN HAPUS)
--------------------------------------------------------------------------------
- [MAP-050] 4 metode misleading (clear_jp_keys, _copy_single_card_dialogue,
            _on_cont_mousewheel, _resize_cont_canvas) + 8 metode pasif (-> DEF-10).
- [MAP-051] _ReplaceRowProxy (verifikasi nol pemanggil aktif sebelum charter).
- [STAB-EXTRA-03] Blok finally no-op di XuatCleanupDialog.
- [MAP-052] DILINDUNGI PERMANEN