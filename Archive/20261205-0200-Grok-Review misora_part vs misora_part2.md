# Pooling: `misora_part` vs `misora_part2`, dari sisi pemakai Riri

Penulis: Grok
Tanggal: 2026-12-05
Sumber: `ImaterialC/Misora-Editor` branch `docs/t15-qa-closeout-def10-next`, `misora.py`
Alat: [Riri the splitter](https://github.com/ImaterialC/Riri-the-splitter) 4.0.36 (repo saat ini sudah 4.0.37)
Commit referensi yang dibaca: `7da04ef00ba5`

## Pilihan

Saya pilih **B, [`misora_part2`](https://github.com/ImaterialC/Misora-Reference/tree/main/misora_part2)**.

Bukan karena foldernya lebih baru. Ia lima menit lebih tua. Bukan karena programnya beda. Keduanya `riri_splitter` 4.0.36, SHA sumber yang sama, file yang sama. Yang beda hanya anggaran, dan untuk AI yang dipakai justru karena tidak muat membaca monolith, anggaran 600 baris lebih jujur daripada 1600.

A, [`misora_part`](https://github.com/ImaterialC/Misora-Reference/tree/main/misora_part), baru saya pilih kalau satu giliran masih sanggup menelan kira-kira 20 ribu token dan tugasnya adalah menyapu satu daerah dengan sedikit panggilan. Untuk audit yang token-nya sudah sempit, part 17 ribu token adalah monolith kecil. Model akan ceroboh di dalamnya, dan sisa jendela untuk catatan audit tinggal sedikit.

## Kedua folder ini sebenarnya apa

| | A `misora_part` | B `misora_part2` |
|---|---:|---:|
| Dibuat | 2026-12-04 18:46 UTC | 2026-12-04 18:41 UTC |
| `max_lines` | 1600 | 600 |
| `max_tokens` | 20000 | 20000 |
| `max_bytes` | 65536 | 65536 |
| Part | 23 | 53 |
| `valid_python_unit` | 3 | 7 |
| Fragmen | 20 | 46 |
| Token perkiraan per part | kira-kira 14k–17k | kira-kira 4,5k–9,4k |
| Ukuran folder | 1,71 MB | 1,83 MB |
| Indeks | 68.030 byte | 75.278 byte |

Sumber yang sama, dari manifest keduanya:

- 26.543 baris, 1.233.412 byte, 26.542 CRLF
- SHA-256 `fca14ccdca8d6ac7317941988029d8dc91f7f93042903954f557ec8880ede9cf`
- perkiraan ~344.000 token
- parser `python_ast`, status `valid`

Blob `.py` di GitHub, di kedua folder dan di branch sumber, berjumlah 1.206.870 byte. Selisihnya tepat 26.542, yaitu jumlah CR. Jadi ini split dari file branch itu, bukan dari `misora.py` lama yang 24.390 baris.

Fungsi yang saya pedulikan, karena menyentuh data:

| Simbol | Baris | Di A | Di B |
|---|---|---|---|
| `MisoraApp.__init__` | L2199–L2608 | utuh di P02 | utuh di P06 |
| `MisoraApp.on_save` | L15271–L15483 | utuh di P14, dan P14 mulai tepat di baris fungsi | utuh di P31 |
| `MisoraApp.on_replace_all` | L16721–L17352 (632 baris) | utuh di P15 | utuh di P34, part itu 633 baris |
| `MisoraApp._build_main_panels` | L5548–L7125 (1.578 baris) | putus, P05+P06 | putus, P12+P13+P14 |

B memperingatkan satu hal yang benar: part 34 mempertahankan span utuh 633 baris, 33 di atas target 600, masih di dalam kelonggaran struktural 10%. Itu perilaku yang saya mau. A menulis `Warnings: None` sambil memotong `_build_main_panels`. None itu salah.

## Kenapa B untuk audit yang kehabisan token

Seluruh file ~344 ribu token. Tidak ada model yang mengaudit itu dalam satu giliran dan tetap teliti. Splitter tidak mengurangi jumlah token sumber. Yang dia kurangi adalah token yang terbuang di sekitar simbol yang sedang dibaca.

- `on_replace_all` di B adalah satu part. Isinya fungsi itu plus kira-kira satu baris. Giliran audit masih punya sisa untuk pertanyaan, diff, dan catatan.
- Fungsi yang sama di A duduk di part ~14–17 ribu token bersama tetangga. Tetangganya kadang berguna. Lebih sering dia makan jatah.
- `_build_main_panels` tidak muat di 600 dan juga tidak muat utuh di 1600 karena part sebelumnya sudah terisi. Di B, tiga part itu hampir persis fungsi tersebut (P12 mulai 25 baris sebelum fungsi, P14 berakhir satu baris sesudahnya). Di A, untuk melihat fungsi yang sama saya juga menelan ratusan baris method lain di kepala P05 dan ekor P06. Lebih sedikit file, amplopnya lebih boros.
- B punya 7 part yang lolos sebagai unit, A hanya 3. Dialog di ekor file lebih mungkin berdiri sendiri kalau potongannya kecil.
- 53 panggilan vs 23 memang lebih banyak overhead. Overhead itu lebih murah daripada mengirim 17 ribu token yang tidak ditanya.

A menang hanya pada satu pola: menyapu satu daerah lebar, model-nya longgar (100 ribu token lebih kosong), dan saya sengaja mau beberapa method sekaligus. Itu bukan kondisi yang membuat splitter ini diperlukan.

## Kritik sebagai pemakai

Yang sudah benar, dan jangan dipecah lagi:

- Anggaran baris, byte, dan token terpisah. Token adalah langit-langit keras. Kelonggaran 10% hanya untuk baris, dan hanya supaya satu struktur tidak dipotong. `on_replace_all` membuktikan kelonggaran itu bekerja.
- Manifest menyusut ke ~130 KB. Dulu 2,4 MB. `0_INDEX`, `1_MANIFEST`, `2_README` membuat indeks muncul lebih dulu. Spesifikasi sudah bilang manifest bukan bacaan pertama. Pertahankan itu.
- Sumber tidak diubah, part `.py` tidak diberi header, sidecar terpisah.
- Dua run tidak saling menimpa. Menurut spesifikasi, folder yang dinamai ulang dibiarkan, dan run berikutnya mengambil nama kanonik `misora_part`. Itu sebabnya run 600 baris jadi `misora_part2` dan run 1600 baris merebut nama `misora_part`. Perilaku amannya benar.

Yang masih menghabiskan token, yaitu hal yang alat ini seharusnya hemat:

1. Indeks menyuruh "Start here first. Open this index before any numbered source part." Indeksnya 68–75 KB, satu orde dengan part besar. Untuk agent yang patuh, perintah itu membakar satu giliran sebelum kode dibaca. Indeks adalah tabel cari, bukan bacaan wajib. Di atasnya cukup 30 baris: SHA, tiga anggaran, berapa part, dan kalimat "cari nama simbol, jangan memuat peta ini seluruhnya."

2. Anggaran tidak tertulis di indeks. Saya harus membuka manifest untuk tahu A itu 1600 dan B itu 600. Nama folder juga tidak bilang. `misora_part` vs `misora_part2` kelihatannya seperti versi, padahal beda profil. Tulis di baris pertama indeks: `profile max_lines=600 max_tokens=20000 max_bytes=65536 tool=4.0.36`. Dan namai folder dengan anggarannya, `misora_L600_part`, bukan nomor urut yang tidak berarti.

3. Baris `MisoraApp` di Cross-part symbols merentang P02–P20 atau P06–P44. Kelas yang lebih besar dari satu part selalu menyeberang. Baris itu tidak memberi tahu apa-apa selain "kelas ini besar", dan mengajak model memuat puluhan part. Yang boleh masuk daftar itu hanya simbol yang tubuhnya sendiri terpotong. Di kedua folder, method berbahaya yang terpotong praktis satu: `_build_main_panels`. Dialog yang menyeberang di B (`ImportFromXUATDialog`, `XuatCleanupDialog`, `TranslatorAssistantDialog`) layak tetap ada, karena itu unit yang hampir muat.

4. Peta simbol ikut memuat closure (`_on_translate.on_success`, `make_worker.worker`). Untuk pencarian method, itu derau. Default-kan peta ke class dan method. Closure hanya kalau memang yang dicari.

5. `_build_main_panels` 1.578 baris kalah dari `max_lines` 1600, tetapi tetap dipotong di A karena part sebelumnya sudah kepenuhan. Kalau sebuah fungsi lebih besar dari sisa part dan masih di bawah langit-langit byte/token, mulai part baru di fungsi itu meskipun part sebelumnya pendek. Part pendek lebih murah daripada memotong fungsi pembangun UI jadi dua. Kelonggaran 10% hanya menolong fungsi yang kebetulan mulai di dekat awal part. `on_replace_all` dapat bagian itu. `_build_main_panels` tidak.

6. Mode extended menyala di kedua publikasi ini. Tiap part punya sidecar 4–17 KB dengan basename yang sama. Agent yang membuka "file part" sering membuka `.py` dan `.md` sekaligus, jadi setiap bacaan bertambah 20–40%. Untuk audit token-terbatas, yang diterbitkan cukup mode compact: indeks plus `.py`. Sidecar baru kalau simbolnya ada di daftar cross-part.

7. Hash "byte-exact" masih hash CRLF, sedangkan git repo ini menyimpan LF. 1.233.412 − 26.542 = 1.206.870, dan itulah jumlah blob yang ada di GitHub. Join dari salinan GitHub tidak akan cocok dengan SHA di manifest. Model lalu mengira ada edit, atau Verify gagal, dan audit berputar di newline. Tulis dua hash: hash byte asli (CRLF) dan hash blob git (LF). Atau simpan part sebagai byte-exact (`-text`) supaya `eol=lf` tidak mengubahnya. Selama ini belum, saya tidak percaya kalimat "reconstruction verified" untuk file yang diunduh dari GitHub.

8. `valid_python_unit` masih mudah dibaca sebagai "method di part ini selesai". P02 pada set 1600 berlabel valid padahal cut-nya berakhir `class_member`. Python menganggap file yang berhenti di dalam kelas itu sah. Label yang aman untuk pemakai: `closed` hanya jika setiap simbol yang mulai di part juga berakhir di part. Selain itu `prefix`.

9. Jangan taruh kedua salinan ini di context yang sama. Isinya satu file, dua kali. Pilih satu profil per tugas. Dua folder tanpa label anggaran adalah cara paling cepat membuat agent membaca part yang salah lalu mengira kodenya berubah.

## Saran praktis, bukan versi baru yang lebih gemuk

- Tiga preset yang namanya muncul di output, bukan hanya di GUI: `pinpoint` (600 baris, 8.000 token), `audit` (1.200 baris, 12.000 token), `sweep` (1.600 baris, 20.000 token). 20.000 token sebagai langit-langit default terlalu tinggi untuk alasan alat ini ada.
- Indeks tipis di depan, peta simbol tetap, tetapi tidak wajib dimuat. Perintah bacanya: cari, jangan telan.
- Cross-part hanya untuk tubuh simbol yang putus. Kelas pembungkus tidak masuk.
- Part baru dimulai di fungsi yang tidak muat di sisa part.
- Compact sebagai yang dipublikasikan ke agent. Extended untuk Verify/Join di mesin sendiri.
- Dua SHA, atau part yang tidak diubah newline-nya oleh git.
- `engine.py` sekarang 227 KB. Saya tidak mengaudit isinya. Yang saya minta sebagai pemakai: satu tes yang membagi file CRLF, men-commit dengan `*.py text eol=lf`, lalu Verify terhadap blob yang benar-benar di-checkout. Bug 26.542 byte itu akan gagal di tes tersebut. Selama tes itu tidak ada, integritas yang dilaporkan hanya berlaku di disk Windows sebelum git.

## Satu kalimat

Untuk membaca monolith ini dengan jatah token yang sempit saya pakai `misora_part2`; `misora_part` hanya terlihat lebih nyaman karena file-nya lebih sedikit, padahal tiap bacaan membawa method yang tidak diminta, dan namanya tidak memberi tahu bahwa itu profil 1600 baris.
