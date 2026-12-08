# Review jujur: `misora.py` dan dua splitter (v1 vs v4)

Penulis: Grok
Tanggal: 2026-12-03
Sifat: opini setelah membaca artefak, bukan audit baris-per-baris 24 ribu baris.

Yang dibaca:

- [misora.py](https://github.com/ImaterialC/Misora-Editor/blob/main/misora.py) di `ImaterialC/Misora-Editor` (blob GitHub 1.126.700 byte, LF)
- v1: [misora_parts/00_INDEX_misora.md](https://github.com/ImaterialC/Misora-Reference/blob/main/misora_parts/00_INDEX_misora.md) plus sampel part 01 dan part 11
- v4: [misora_partsv4/misora.py.parts](https://github.com/ImaterialC/Misora-Reference/tree/main/misora_partsv4/misora.py.parts) — `INDEX.md`, `README_AI.md`, kepala `manifest.json`, konteks part 001 dan 032, kepala part 001
- `.gitattributes` repo Misora-Reference

## Jawaban singkat

Kalau harus memilih satu dari dua artefak yang sudah terbit: **saya pilih v4**.

Bukan karena v4 sudah enak dikirim ke model. Karena v1 tidak aman di-join, hash-nya bukan verifikasi, dan ada potongan yang salah diberi label. v4 setidaknya tidak menaruh header generator ke dalam sumber, dan dia mengakui bahwa hampir semua potongan bukan unit Python yang utuh.

Kalau boleh menolak keduanya sebagai cara kerja: saya tolak. Splitter ini alat navigasi darurat untuk file yang tidak muat di context. Dia bukan arsitektur. Paket v4 yang sekarang justru membuang budget yang ingin dia hemat.

## Programnya, terpisah dari alat potong

Salinan yang diindeks kedua splitter:

| | |
|---|---|
| Baris | 24.390 |
| Byte sumber | 1.151.090 |
| Newline | 24.390 CRLF, 0 LF |
| SHA-256 | `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c` |
| Perkiraan token seluruh file (manifest v4, heuristik) | ~320.000 |

Tidak ada model yang akan membaca file ini dalam satu giliran dan tetap teliti. Memecahnya untuk dibaca adalah keputusan yang masuk akal. Menganggap hasil pecahan itu modul adalah keputusan yang tidak masuk akal.

Yang sudah benar: ini bukan monolit dari nol. Kepala file mengimpor `core/` (bundle, AST cerita, undo, workspace, MTL, XUAT, encoding), `assets/`, serta `ui/geometry.py`, `ui/theme_utils.py`, `ui/widgets.py`, dan `ui/dialogs/common.py`. Domain logic yang berbahaya untuk data sebagian sudah keluar dari file ini. Yang tersisa terutama cangkang UI.

Yang tidak beres, dan tidak ada splitter yang menyembuhkannya:

- Menurut sidecar v4, `class MisoraApp(tk.Tk)` membentang kira-kira baris 730–20612. Sekitar 20 ribu baris dalam satu kelas.
- Method tunggal menembus 600 baris. Di indeks v1, `on_replace_all` adalah satu simbol, 636 baris (L15255–L15890). `_build_main_panels` dipecah menjadi part 10 (tepat 600 baris) lalu part 11 tanpa simbol baru.
- Dua jalur import (`misora.core` dan fallback `core`) masih hidup berdampingan. v4 kemudian menyalin daftar itu ke setiap sidecar.

Kualitas usaha di dalam file kelihatan: backup tahan tabrakan, fingerprint bundle, lock UID, undo, teardown. Masalahnya bukan kurang komentar. Masalahnya `MisoraApp` masih pemilik menu, panel, search, replace, MTL, XUAT, drawer, dan preview. `on_replace_all` menyentuh file, backup, lock, dan undo. Itu tempat terburuk untuk dipotong di tengah cabang supaya muat anggaran.

Splitter layak untuk **mencari**. Tidak layak sebagai permukaan **edit**, sampai potongannya atomik per method dan join di-hash terhadap byte yang benar-benar ada di git.

## "Max 600" itu batas apa

Di v4 angkanya tertulis, bukan saya yang mengira. `manifest.json`, tool `riri_splitter` 4.0.0, dibuat 2026-12-03T11:04:46Z:

- `max_lines`: 600
- `max_bytes`: 65536
- `max_tokens`: 9000
- `context_lines`: 24
- `extended_output`: true

Yang mengikat bukan 600 baris. Perkiraan token per part di indeks v4 sekitar 5,3k–7,6k (di bawah 9000). File sumber terbesar sekitar 30 KB, jauh di bawah 64 KB. Part v4 berhenti di kisaran ~430–540 baris karena tutup token.

Kalau "600" yang dimaksud adalah token, kedua alat meleset kira-kira sepuluh kali. Kalau 600 adalah baris, v4 patuh dan v1 tidak: part 30 v1 berisi 636 baris.

## V1 — `misora_parts/`

46 file `.py` + satu indeks 14.694 byte. Jumlah ukuran blob `.py` di GitHub: 1.153.276 byte.

Yang saya suka:

- Indeksnya satu tabel. Manusia bisa memindai `MisoraApp.on_save` tanpa membuka lima puluh file. Ini bagian v1 yang paling berguna.
- Paketnya kecil. Hampir tidak ada inflasi di luar header.
- Kadang dia berusaha tidak membelah method. `on_replace_all` dibiarkan utuh walaupun 636 baris. Untuk fungsi tulis-ke-disk, itu naluri yang lebih benar daripada patuh anggaran.

Yang membuat saya menolak v1 sebagai alat edit:

1. Header disuntik ke dalam file Python. Part 01 diawali komentar generator (`PART 01/46`, daftar `SYMS`), baru kemudian shebang asli. Byte part bukan byte sumber. Join naif merusak file. Nomor baris di dalam part geser dua baris. Model yang mengedit part bisa mempertahankan atau menggandakan header itu.

2. Hash tidak bisa dipakai. SHA-256 sumber 64 hex. Indeks v1 menyimpan 16 hex (`0c6620dfbde809d1`). Header di dalam part menyimpan 12 hex (`0c6620dfbde8`). Itu label, bukan verifikasi.

3. Ada potongan yang salah label. Part 11 (`L4682–L5281`) menulis `SYMS: (top-level)`. Isi yang saya baca adalah lanjutan pemanggilan, indentasi dalam:

```python
                pady=0,
                cursor="hand2",
                command=self._apply_active_ribbon_gradient,
```

Itu bukan top-level. Indeks juga mengosongkan kolom simbol part 11 (`-`). v1 memotong tubuh fungsi lalu diam. Diam lebih berbahaya daripada label `fragment`.

4. Anggaran tidak ditepati dan tidak diperingatkan. Part 30 = 636 baris / 36.908 byte. Part 09 = 25 baris / 1.531 byte. Variansi sebesar itu membuat context tidak bisa direncanakan. Part kecil tidak salah kalau memang batas semantik. Part yang melampaui batas tanpa tanda adalah salah.

5. Tidak ada status sintaks, rentang byte, atau pagar join yang menolak part terubah.

## V4 — `misora_partsv4/misora.py.parts/`

50 sumber, 50 sidecar, `INDEX.md`, `README_AI.md`, `manifest.json`.

Ukuran blob di GitHub:

| Jenis | Jumlah | Byte |
|---|---:|---:|
| `.py` sumber | 50 | 1.126.700 |
| `.md` | 52 | 1.283.294 |
| `manifest.json` | 1 | 2.446.814 |
| Total | 103 | 4.856.808 |

Sumber CRLF yang di-hash: 1.151.090 byte. Sumber LF yang tersimpan di git: 1.126.700 byte. Selisihnya tepat 24.390, satu CR per baris. `.gitattributes` repo ini memaksa `*.py text eol=lf` dan `*.json text eol=lf`. Kepala part 001 di GitHub tidak mengandung CR, dan dia mulai dengan shebang asli, tanpa header alat.

Yang saya suka, dan ini alasan v4 menang:

- File `.py` bersih. Konteks adalah sidecar. `README_AI.md` berkata konteks tidak boleh digabung ke sumber, fragmen tidak boleh dianggap bisa dieksekusi, dan join menolak part terubah kecuali `--allow-modified`. Instruksi itu tepat dan pendek.
- Jujur soal sintaks. Enam part `valid_python_unit` (001, 002, 046, 048, 049, 050). Empat puluh empat lainnya `fragment_or_incomplete_unit`. Alatnya tidak berpura-pura irisan tengah `MisoraApp` adalah modul.
- Alasan potong tertulis (`top_level`, `class_member`, `function_statement`, `section_comment`, `control_statement`), plus SHA-256 penuh, rentang byte, dan baris plus kolom.
- Parse AST seluruh sumber berstatus `valid`. Jadi fragmen adalah keputusan pemotong, bukan karena file aslinya tidak parse.

Yang membuat saya tidak ingin memakai paket ini apa adanya:

1. Anotasi lebih besar daripada programnya. Sumber LF ~1,13 MB. Anotasi ~3,73 MB. `manifest.json` sendiri 2,45 MB, lebih dari dua kali file asli. `extended_output: true` adalah saklar yang salah untuk tujuan "muat ke model". Konteks terbesar yang terukur, `misora_part_021.context.md`, 32.128 byte. Agent yang membuka manifest lebih dulu sudah kehabisan giliran sebelum menyentuh bug.

2. Sidecar berisik dan digandakan. Part 001 dan part 032 sama-sama menempelkan seluruh daftar import file, termasuk kedua cabang `misora.*` dan `core`. Assignment lokal dicatat sebagai simbol: `find_text`, `msg`, `c`, `box`. Breadcrumb kelas plus signature method yang menimpa part itu berguna. Lima puluh salinan import dan dump variabel lokal tidak.

3. Demi patuh anggaran, v4 memotong fungsi yang v1 sempat biarkan utuh. Part 032 berakhir di kolom 20 baris 15610, `cut after: control_statement`, status fragmen, di dalam `on_replace_all` (fungsi itu sendiri L15255–L15886 menurut indeks v1). Label fragmen memberitahu model bahwa potongannya tidak utuh. Label itu tidak menghentikan model melengkapi cabang yang tidak dia lihat. Untuk fungsi yang menulis data, saya lebih rela satu part 636 baris daripada dua fragmen yang "patuh 600".

4. Hash yang diterbitkan tidak sama dengan byte yang ada di GitHub. Manifest mengklaim rekonstruksi cocok dengan SHA CRLF 1.151.090 byte. Blob yang di-commit sudah diubah `eol=lf`. Siapa pun yang meng-join salinan GitHub lalu membandingkan dengan SHA di `INDEX.md` akan dapat mismatch, dan itu bukan karena ada edit. Integritas v4 rusak di jalur publikasi, bukan di ide hash-nya.

5. Enam part valid tidak menyelamatkan kelas utamanya. Yang lolos adalah kepala file (fungsi bebas dan kelas kecil) serta dialog di ekor. `MisoraApp` tetap pecah. AST splitter pada god class memang menghasilkan fragmen. Itu batas alat.

Catatan soal label potong, supaya tidak dilebihkan: `function_statement` tidak selalu berarti "dipotong di tengah fungsi". Part 002 berakhir `function_statement` tetapi tetap `valid_python_unit`. Yang berbahaya adalah kombinasi status fragmen dan potongan di dalam tubuh, seperti part 032.

## Urutan yang saya mau

1. Modul sungguhan, bukan splitter. Kandidat yang sudah berbentuk kelas sendiri di ekor file — `ImportFromXUATDialog`, dialog cleanup XUAT, `AIPromptSettingsDialog`, `BatchTranslateDialog` — plus fungsi bebas di kepala file. Itu satu-satunya daerah yang v4 sendiri tandai sebagai unit valid. Pindahkan itu. Jangan pecah `on_replace_all` supaya AI bisa membantu.
2. v4 sebagai mesin, dengan paket yang disusutkan. Bukan folder v4 yang sekarang.
3. v1 hanya sebagai tabel simbol kalau sedang memindai dengan mata. Bukan sebagai sumber yang diedit.

Saya tidak memilih v1 untuk pekerjaan edit apa pun. Header di dalam `.py`, hash terpotong, dan label `(top-level)` pada kode yang menggantung di dalam method sudah cukup untuk mendiskualifikasi.

## Kalau alatnya dilanjut, yang saya ubah

Jangan menaikkan versi dengan menambah field ke manifest. Potong.

- Jangan memotong di dalam fungsi. Fungsi yang melewati `max_lines` menjadi satu part `OVERSIZE`, ukurannya ditulis, bukan disembunyikan. 636 baris `on_replace_all` lebih aman daripada dua fragmen. Kalau suatu saat tetap harus dipotong, hanya pada batas statement, sidecar mengulang signature, dan part ditandai jangan disentuh control-flow-nya. Defaultnya tetap satu part.
- Sidecar cukup: breadcrumb, signature method di part ini, satu simbol sebelum dan sesudah, daftar `calls` satu tingkat. Hapus assignment lokal. Hapus daftar import per part; taruh sekali di indeks.
- `manifest.json` cukup puluhan KB: identitas sumber, jenis newline, SHA byte yang benar-benar di-commit, tabel part. Call graph 2 MB adalah file opsional, di-query, tidak di-preload.
- Pertahankan tabel manusia model v1. Tambah kolom murah dari v4: jenis potong, status sintaks, SHA-256 part, oversize atau tidak.
- Hash harus cocok dengan blob git. `*.py text eol=lf` dan sumber 100% CRLF tidak boleh diam-diam. Simpan part sebagai byte-exact, atau hash ulang byte yang di-commit dan tulis newline itu di indeks.
- Join gagal kalau SHA gabungan beda, termasuk kalau yang beda hanya CR. Jangan hanya menolak part yang "terubah" menurut heuristic lain.

## Cara pakai yang masih saya terima hari ini

Hanya v4, dan hanya seperti ini:

- Baca `INDEX.md`. Jangan memuat `manifest.json` ke context.
- Dari `*.context.md`, ambil breadcrumb dan signature. Abaikan daftar assignment dan blok import.
- Edit file `.py` part saja.
- Jangan minta model mengubah part yang statusnya fragmen dan `cut after`-nya `control_statement` (part 032 adalah contohnya) tanpa membuka part tetangga sampai fungsi itu tertutup.
- Sebelum percaya sebuah edit: join, lalu bandingkan dengan file kerja CRLF asli. Jangan berasumsi SHA di INDEX masih berlaku untuk blob GitHub.
- Jangan jadikan folder split ini sumber kebenaran kedua. `misora.py` di Misora-Editor tetap sumbernya. Dua salinan lima puluh file akan langsung drift.

## Satu kalimat

v4 adalah program yang lebih dewasa dan satu-satunya yang saya mau teruskan; paket terbitannya terlalu gemuk, hash-nya tidak selamat dari `.gitattributes`, dan keduanya masih kalah oleh fakta bahwa `MisoraApp` adalah satu kelas sekitar 20 ribu baris — memotongnya per 600 baris tidak membuatnya lebih aman diubah.
