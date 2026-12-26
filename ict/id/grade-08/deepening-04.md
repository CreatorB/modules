---
title: Teks Polos, Markdown, dan Format Terbuka
grade: 8
semester: 3
number: 4
status: deepening
strand: Perkantoran dan Dokumen
prerequisite: 'Buku ini Kelas 8: Writer Lanjut.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menjelaskan kenapa teks polos dan format terbuka tahan lama.
2. Memahami encoding UTF-8.
3. Menulis catatan dan README dengan Markdown.
4. Membedakan format terbuka dan tertutup.
5. Memilih format yang tepat untuk menyimpan, berbagi, dan mengarsipkan.

::: note Di dunia kerja
Catatan programmer, dokumentasi proyek, dan banyak aplikasi catatan memakai Markdown. Memilih format yang tepat membuat dokumen tetap bisa dibuka puluhan tahun lagi.
:::

## 1. Teks Polos: Format Paling Awet

File teks polos (.txt, .md, .csv, .py, .html) hanya berisi karakter, tanpa format tersembunyi. Bisa dibuka di aplikasi apa pun, di sistem apa pun, dan kemungkinan besar masih bisa dibuka puluhan tahun lagi. Gunakan encoding **UTF-8** agar huruf Arab dan simbol tampil benar.

## 2. Markdown

::: table 48% -
| Tulis | Hasil |
|---|---|
| `# Judul` · `## Subjudul` | Judul dan subjudul |
| `**tebal**` · `*miring*` | **tebal** · *miring* |
| `- butir` | Daftar berbutir |
| `1. langkah` | Daftar bernomor |
| `[teks](https://alamat)` | Tautan |
| <code>\`kode\`</code> | Kode dalam baris |
| `> kutipan` | Kutipan |
| `\| a \| b \|` lalu `\|---\|---\|` | Tabel |
:::

```
# Catatan Python Bab 3

## Perulangan
- `for` untuk jumlah yang diketahui
- `while` untuk syarat

> Ingat: indentasi 4 spasi.
```

## 3. Format Terbuka vs Tertutup

::: table 40% -
| Kebutuhan | Format terbuka yang dianjurkan |
|---|---|
| Dokumen yang masih diedit | ODT (atau DOCX bila diminta pihak lain) |
| Dokumen final untuk dibagikan/dicetak | PDF (untuk arsip jangka panjang: PDF/A) |
| Tabel data | CSV untuk data mentah, ODS untuk rumus |
| Gambar | PNG untuk grafis, JPG untuk foto, SVG untuk vektor |
| Catatan dan dokumentasi | TXT atau MD (UTF-8) |
:::

::: small
Format terbuka memiliki spesifikasi publik sehingga banyak aplikasi bisa membacanya. Format tertutup bergantung pada satu perusahaan. Bila aplikasinya hilang, file bisa sulit dibuka.
:::

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Tulis catatanmu sendiri dalam Markdown agar paham aturannya.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Ubah catatan berikut menjadi Markdown yang rapi dengan judul, daftar, dan tabel, tanpa mengubah isinya: \[catatan\]."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Pastikan isi tidak berubah atau bertambah.
2. Buka file .md di editor teks untuk memeriksa.
3. Simpan dalam UTF-8.

## Adab: Mencatat agar Tidak Ragu di Kemudian Hari

::: adab Mencatat agar Tidak Ragu di Kemudian Hari
::: verse QS. Al-Baqarah: 282 (potongan ayat)
وَلَا تَسْأَمُوا أَن تَكْتُبُوهُ صَغِيرًا أَوْ كَبِيرًا إِلَىٰ أَجَلِهِ ۚ ذَٰلِكُمْ أَقْسَطُ عِندَ اللَّهِ وَأَقْوَمُ لِلشَّهَادَةِ وَأَدْنَىٰ أَلَّا تَرْتَابُوا
+++
…dan janganlah kamu bosan menuliskannya, baik (utang itu) kecil maupun besar, sampai batas waktunya. Yang demikian itu lebih adil di sisi Allah, lebih dapat menguatkan kesaksian, dan lebih mendekatkan kamu kepada tidak menimbulkan keraguan.
:::

Ayat tentang pencatatan utang ini mengajarkan nilai catatan yang jelas dan awet untuk mencegah keraguan. Menyimpan catatan penting dalam format yang tahan lama adalah salah satu penerapan nilai tersebut.
:::

## Ringkasan

- Teks polos (.txt, .md, .csv) paling awet dan bisa dibuka di mana saja.
- Encoding UTF-8 untuk semua bahasa.
- Markdown: #, \*\*, -, 1., \[\](), \`kode\`, >, tabel.
- Format terbuka punya spesifikasi publik.
- Pilih format sesuai kebutuhan: ODT edit, PDF/A arsip, CSV data, PNG/SVG grafis.

## Latihan Mandiri

1. Tulis Markdown untuk teks tebal "penting".
2. Format terbaik untuk arsip dokumen final jangka panjang?
3. Encoding yang dianjurkan agar huruf Arab tampil benar?
4. Format data mentah tabel yang terbuka?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** `**penting**` · **2.** PDF/A · **3.** UTF-8 · **4.** CSV
:::
