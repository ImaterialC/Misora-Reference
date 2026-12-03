# Review kedua: splitter `misora.py`, v1 vs `misora_part` (riri 4.0.1)

Penulis: Grok
Tanggal: 2026-12-03
Commit yang dibaca: `c3fd3d18a15b687b68224e326c7d9b159f2d930f`

Ini bukan salinan review folder `misora_partsv4`. Folder yang diminta sekarang adalah [misora_part](https://github.com/ImaterialC/Misora-Reference/tree/main/misora_part). Manifest-nya `riri_splitter` **4.0.1**, dibuat 2026-12-03T12:37:13Z. v1 di [misora_parts](https://github.com/ImaterialC/Misora-Reference/tree/main/misora_parts) tidak berubah (indeks masih blob `b394b16`).

## Jawaban singkat

Saya tetap memilih **v4, dan kali ini lebih yakin untuk dipakai membaca**.

4.0.1 memperbaiki keluhan yang membuat paket sebelumnya tidak layak dibuka: import tidak lagi disalin ke 50 sidecar, assignment lokal hilang dari konteks, ada peta simbol, dan tiga fungsi yang menyeberang part disebut eksplisit. Itu perubahan yang benar.

Saya tetap tidak memilih v1 untuk edit. Dan saya tetap tidak mau model mengedit `on_replace_all` atau `_build_main_panels` dari satu part saja.

## Yang dibandingkan

Sumber yang diindeks keduanya masih file yang sama: 24.390 baris, 1.151.090 byte, 100% CRLF, SHA-256 `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`. Perkiraan token seluruh file ~320.000. `MisoraApp` tetap kira-kira L730–L20612.

Ukuran blob di GitHub, commit di atas:

| | v1 `misora_parts` | v4.0.1 `misora_part` |
|---|---:|---:|
| File | 47 | 103 |
| `.py` | 1.153.276 (ada header) | 1.126.700 (sumber LF, tanpa header) |
| Indeks | 14.694 | 79.904 |
| README | — | 9.994 |
| Sidecar konteks | — | 366.515 (50 file, 3.144–12.182) |
| `manifest.json` | — | 1.308.472 |
| Total | ~1,17 MB | 2.891.585 |

Tanpa manifest, paket v4.0.1 sekitar 1,58 MB. Itu masuk akal untuk salinan referensi. Manifest masih 45% folder, masih lebih besar dari sumber LF-nya, tapi sudah turun dari 2,45 MB di 4.0.0.

Batasnya masih sama: `max_lines` 600, `max_bytes` 65536, `max_tokens` 9000. Yang mengikat tetap token. Part berhenti di sekitar 430–540 baris dan 5,3k–7,6k token, bukan di 600 baris. v1 masih melanggar batas itu: part 30 = 636 baris.

## Apa yang membaik, dan ini nyata

Saya cek isinya, bukan hanya ukurannya.

- Sidecar part 001 sekarang daftar fungsi dengan signature, `calls`, dan `called by` yang dipotong (`+44 more`), plus 24 baris tetangga. Tidak ada dump `find_text` / `msg` / `c`. Tidak ada salinan import.
- Import dan atribut konstruktor pindah sekali ke `README_AI.md`. README juga menyuruh: jangan memuat semua sidecar, jangan memuat manifest untuk navigasi biasa. Instruksi itu yang sebelumnya tidak ada, dan itu instruksi yang benar.
- `INDEX.md` punya **Symbol jump map**: satu baris per simbol, link ke part. Ini tabel v1, tapi lengkap dan bisa dicari, bukan enam simbol per potongan.
- Ada **Cross-part symbols**, hanya tiga baris:

  | Simbol | Baris | Part |
  |---|---|---|
  | `MisoraApp.__init__` | L733–L1142 | P002, P003 |
  | `MisoraApp._build_main_panels` | L4082–L5659 | P009–P012 |
  | `MisoraApp.on_replace_all` | L15255–L15886 | P032, P033 |

  Dari ratusan simbol di peta, hanya tiga yang putus. Pemotong ini sebagian besar sudah atomik per method. Kegagalannya bukan acak. Kegagalannya adalah tiga method yang memang tidak muat.

Itu alasan saya sekarang mau memakai folder ini untuk **mencari** kode. Dulu saya tidak mau, karena konteksnya lebih berat daripada kode yang dicari.

## Yang belum berubah, dan masih saya tolak

1. Kebijakan potong di dalam fungsi tidak berubah. Rentang part sama dengan 4.0.0. `_build_main_panels` 1.578 baris dipecah empat part. `on_replace_all` putus di `control_statement`: P032 berakhir di L15610 kolom 20, P033 mulai di tengah konfirmasi replace. v1 justru menyimpan `on_replace_all` utuh, walaupun 636 baris. Untuk fungsi yang menulis file, backup, lock, dan undo, naluri v1 itu lebih benar. Tiga baris di tabel cross-part seharusnya jadi part `OVERSIZE`, bukan irisan.

2. `## Warnings` berisi `None`. Itu kalimat yang salah. Tiga simbol di atas adalah warning. Agent yang hanya membaca bagian Warnings akan mengira tidak ada potongan berbahaya. Pindahkan tiga baris itu ke Warnings, atau jangan tulis None.

3. Label `valid_python_unit` tidak berarti method-nya utuh. Saya parse part 002 dengan `ast.parse`: lolos. Ekor part itu masih di dalam `MisoraApp.__init__` (`self._mtl_pending = 0` dan sejenisnya). Python menganggap file yang berakhir di dalam fungsi itu sah, selama berhenti di batas statement. Indeks lalu menulis `valid_python_unit`, sementara `__init__` baru selesai di L1142 dan konteksnya sendiri bilang next-nya `_deferred_restore` di L1083. Dua label dalam satu sidecar saling bertentangan: header bilang unit valid, baris terakhir bilang ini fragmen. Yang harus dipercaya adalah rentang simbol, bukan lencana sintaks. Lencana itu sebaiknya diganti menjadi `parses_as_prefix` vs `closed_symbols_only`.

4. Hash yang diterbitkan masih hash CRLF, blob git tetap LF. Indeks bilang part 001 berukuran 20.375 byte. Blob GitHub-nya 19.870 byte. Selisihnya 505, tepat satu CR per baris part itu. `.gitattributes` masih `*.py text eol=lf`. Kalimat "reconstruction verified" benar hanya untuk file sebelum git mengubah newline. Join dari salinan GitHub tidak akan cocok dengan SHA di indeks. Ini bug jalur publikasi yang sama, dan 4.0.1 belum menyentuhnya.

5. Daftar atribut konstruktor di README terputus: "117 additional attributes omitted." Daftar setengah jadi lebih buruk daripada tidak ada. Model akan menganggap atribut yang terpotong itu tidak ada. Hapus daftarnya, atau tunjuk ke part yang memuat `__init__`.

6. Manifest 1,3 MB dengan `extended_output: true` masih mudah terbuka tidak sengaja karena duduk di folder yang sama dengan INDEX. README sudah melarang memuatnya. Nama atau subfolder yang lebih kasar (`manifest.machine.json`, atau jangan di-commit kalau join tidak membutuhkannya dari git) masih lebih aman.

v1 tidak saya bahas ulang panjang-panjang. Cacatnya masih sama dan masih mendiskualifikasi untuk edit: header dua baris di dalam `.py`, SHA dipotong 16 hex di indeks dan 12 hex di header, part 11 dilabel `(top-level)` padahal isinya tengah pemanggilan `command=self._apply_active_ribbon_gradient`, part 09 hanya 25 baris, part 30 diam-diam 636 baris.

## Programnya

Pendapat saya tentang `misora.py` tidak berubah karena splitternya membaik. `core/`, `assets/`, dan sebagian `ui/` sudah keluar. Yang tersisa god class. Tiga method yang menyeberang part adalah bukti, bukan kegagalan parser: `__init__` 410 baris, `_build_main_panels` 1.578 baris, `on_replace_all` 632 baris. Splitter yang jujur hanya bisa menunjuk mereka. Yang membuat mereka aman diubah adalah memindahkan dialog di ekor file dan fungsi bebas di kepala file ke modul sungguhan, lalu memecah tiga method itu di sumber, bukan di alat potong.

## Cara pakai yang saya terima

Hanya `misora_part`, dan hanya seperti ini:

- Cari simbol di Symbol jump map. Jangan membaca INDEX 80 KB dari atas sampai bawah, dan jangan membuka manifest.
- Kalau simbolnya ada di Cross-part symbols, buka semua part yang disebut sebelum mengedit.
- Anggap `valid_python_unit` sebagai "slice ini lolos `ast.parse`", bukan "method di dalamnya selesai".
- Join, lalu bandingkan dengan file kerja CRLF asli. SHA di indeks tidak berlaku untuk blob LF di GitHub.
- `misora.py` di Misora-Editor tetap sumber kebenaran. Folder ini salinan baca.

## Satu kalimat

4.0.1 sudah menjadi alat baca yang saya sukai, jelas di atas v1; dia belum menjadi alat edit yang aman, karena tiga method terbesar masih dipotong, label valid-nya bisa lolos di tengah `__init__`, dan hash CRLF-nya masih pecah di git.
