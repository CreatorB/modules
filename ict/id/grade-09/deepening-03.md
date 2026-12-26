---
title: 'Aksesibilitas: Teknologi untuk Semua Orang'
grade: 9
semester: 3
number: 3
status: deepening
strand: Desain dan Komunikasi
prerequisite: 'Buku ini Kelas 9: HTML dan CSS.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Mengenal beragam kebutuhan pengguna: netra, low vision, buta warna, rungu, motorik.
2. Menerapkan prinsip dokumen dan web yang aksesibel.
3. Menulis teks alternatif gambar yang baik.
4. Menghitung dan memeriksa rasio kontras warna.
5. Mengaudit dan memperbaiki dokumen atau halaman web.

::: note Di dunia kerja
Banyak negara dan lembaga mewajibkan situs dan dokumen yang aksesibel. Desainer dan pengembang yang paham aksesibilitas membuat produk yang bisa dipakai lebih banyak orang.
:::

## 1. Siapa yang Terbantu?

::: table 18% 36% -
| Kebutuhan | Kesulitan | Solusi |
|---|---|---|
| Tunanetra | Tidak melihat layar, memakai pembaca layar | Teks alternatif, heading berurutan, tautan deskriptif |
| Low vision | Huruf kecil dan kontras rendah sulit dibaca | Huruf cukup besar, kontras tinggi, bisa diperbesar |
| Buta warna | Sulit membedakan merah–hijau | Jangan mengandalkan warna saja, tambah ikon/teks |
| Tunarungu | Tidak mendengar audio video | Subtitle dan transkrip |
| Motorik | Sulit memakai mouse | Semua fungsi bisa dengan keyboard |
:::

## 2. Dokumen Writer yang Aksesibel

- Pakai **Styles** Heading 1, 2, 3 secara berurutan, bukan sekadar huruf tebal besar.
- Beri teks alternatif gambar: klik kanan gambar → Properties → Options → Alternative (Text only).
- Gunakan Tools → Check Accessibility (LibreOffice versi baru) untuk menemukan masalah.
- Tabel memakai baris judul. Tautan berbunyi jelas ("Formulir Pendaftaran", bukan "klik di sini").

## 3. Web yang Aksesibel

```
<html lang="id">
<img src="masjid.jpg" alt="Santri shalat berjamaah di masjid pesantren">
<label for="nama">Nama</label> <input id="nama">
<button>Kirim</button>   <!-- bukan <div> yang diberi klik -->
```

## 4. Teks Alternatif yang Baik

Jelaskan **isi dan fungsi** gambar secara singkat. ✘ "gambar1.jpg" ✘ "foto" ✔ "Grafik setoran hafalan naik dari 3 menjadi 5 halaman per pekan". Gambar hiasan cukup diberi alt kosong.

## 5. Rasio Kontras

Standar internasional aksesibilitas web (WCAG) menganjurkan rasio kontras teks biasa minimal **4,5 : 1**. Rumus: (L terang + 0,05) ÷ (L gelap + 0,05), dengan L adalah luminans relatif warna (0 = hitam, 1 = putih).

```
def lum(hexwarna):
    r, g, b = (int(hexwarna[i:i+2], 16) / 255 for i in (1, 3, 5))
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def kontras(a, b):
    l1, l2 = sorted([lum(a), lum(b)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)

print(round(kontras("#777777", "#FFFFFF"), 2))   # 4.48 → sedikit di bawah 4,5
```

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Audit dokumenmu sendiri dengan daftar periksa dan coba navigasi hanya dengan keyboard.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Tuliskan teks alternatif singkat (maksimal 15 kata) untuk gambar yang saya jelaskan: \[penjelasan gambar\]."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Pastikan alt sesuai isi gambar yang sebenarnya.
2. Uji dengan pembaca layar bila tersedia (misal NVDA).
3. Periksa kontras dengan perhitungan.

## Adab: Tidak Mengabaikan Orang yang Berkebutuhan Khusus

::: adab Tidak Mengabaikan Orang yang Berkebutuhan Khusus
::: verse QS. 'Abasa: 1–4
عَبَسَ وَتَوَلَّىٰ ﴿١﴾ أَن جَاءَهُ الْأَعْمَىٰ ﴿٢﴾ وَمَا يُدْرِيكَ لَعَلَّهُ يَزَّكَّىٰ ﴿٣﴾ أَوْ يَذَّكَّرُ فَتَنفَعَهُ الذِّكْرَىٰ
+++
Dia (Muhammad) bermuka masam dan berpaling, karena seorang buta telah datang kepadanya. Tahukah engkau, barangkali ia ingin menyucikan dirinya (dari dosa), atau ia ingin mendapatkan pengajaran yang memberi manfaat kepadanya?
:::

Ayat ini turun berkenaan dengan sahabat tunanetra Abdullah bin Ummi Maktum yang datang ingin belajar. Allah menegur agar orang yang ingin belajar tidak diabaikan karena keterbatasannya. Membuat teknologi yang bisa dipakai semua orang adalah wujud kepedulian ini.
:::

## Ringkasan

- Kebutuhan beragam: netra, low vision, buta warna, rungu, motorik.
- Writer: Styles heading, alt text, Check Accessibility, tautan jelas.
- Web: lang, alt, label, tombol asli, navigasi keyboard.
- Alt text menjelaskan isi dan fungsi gambar.
- Kontras teks minimal 4,5 : 1.

## Latihan Mandiri

1. Alt text yang baik untuk foto kegiatan lomba kaligrafi?
2. Kenapa informasi tidak boleh hanya dibedakan dengan warna?
3. Rasio kontras minimal teks biasa?
4. Elemen HTML yang benar untuk tombol?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** Misal: "Santri menulis kaligrafi di lomba Maulid pesantren" · **2.** Penyandang buta warna tidak bisa membedakannya. · **3.** 4,5 : 1 · **4.** `<button>`
:::
