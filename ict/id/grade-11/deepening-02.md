---
title: Testing Otomatis
grade: 11
semester: 3
number: 2
status: deepening
strand: Rekayasa Perangkat Lunak
prerequisite: 'Buku ini Kelas 11: OOP dan Flask.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menjelaskan manfaat pengujian otomatis.
2. Menulis uji dengan assert dan modul unittest.
3. Merancang kasus uji: normal, batas, dan masukan salah.
4. Menerapkan siklus uji → kode → perbaiki (TDD sederhana).
5. Memakai uji untuk mencegah bug muncul kembali (regresi).

::: note Di dunia kerja
Perusahaan perangkat lunak menjalankan ribuan uji otomatis setiap kali kode diubah. Programmer yang menulis uji dipercaya untuk mengubah sistem penting tanpa merusaknya.
:::

## 1. Kenapa Uji Otomatis?

- Mengecek ulang secara manual itu lambat dan mudah terlewat.
- Uji otomatis berjalan dalam hitungan detik setiap kali kode diubah.
- Uji juga menjadi dokumentasi: menunjukkan perilaku yang diharapkan.

## 2. assert dan unittest

```
def predikat(nilai):
    if not 0 <= nilai <= 100: raise ValueError("nilai di luar 0-100")
    if nilai >= 90: return "A"
    if nilai >= 80: return "B"
    if nilai >= 70: return "C"
    return "D"

import unittest
class UjiPredikat(unittest.TestCase):
    def test_normal(self):    self.assertEqual(predikat(85), "B")
    def test_batas(self):
        self.assertEqual(predikat(90), "A")
        self.assertEqual(predikat(89), "B")
        self.assertEqual(predikat(0), "D")
    def test_salah(self):
        with self.assertRaises(ValueError): predikat(101)

if __name__ == "__main__": unittest.main()
```

## 3. Merancang Kasus Uji

::: table 22% -
| Jenis | Contoh untuk predikat() |
|---|---|
| Normal | 85 → B, 72 → C |
| Batas | 90, 89, 80, 79, 70, 69, 0, 100 |
| Salah/aneh | −1, 101 → error |
:::

::: small
Kebanyakan bug bersembunyi di **batas**: ≥ tertukar dengan >, atau 0 dan 100 terlupa.
:::

## 4. Siklus Uji Dulu

::: steps
- Tulis uji<br><span class="small">gagal (merah)</span>
- Tulis kode secukupnya
- Uji lulus<br><span class="small">(hijau)</span>
- Rapikan kode
- Ulangi
:::

Saat menemukan bug, tulis dulu uji yang membuktikan bug itu, baru perbaiki. Bug yang sama tidak akan kembali tanpa ketahuan.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Rancang sendiri kasus batas dari spesifikasi. Bagian ini membutuhkan pemahaman aturan, bukan sekadar kode.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Untuk fungsi dengan spesifikasi ini: \[spesifikasi\], kasus batas apa saja yang mungkin terlewat oleh daftar uji saya: \[daftar\]?"*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Pastikan uji tambahan dari AI sesuai spesifikasi asli.
2. Jalankan semua uji.
3. Jangan mengubah uji hanya agar lulus.

## Adab: Memeriksa Berulang dengan Rendah Hati

::: adab Memeriksa Berulang dengan Rendah Hati
::: verse QS. Al-Mulk: 3–4
مَّا تَرَىٰ فِي خَلْقِ الرَّحْمَٰنِ مِن تَفَاوُتٍ ۖ فَارْجِعِ الْبَصَرَ هَلْ تَرَىٰ مِن فُطُورٍ ﴿٣﴾ ثُمَّ ارْجِعِ الْبَصَرَ كَرَّتَيْنِ يَنقَلِبْ إِلَيْكَ الْبَصَرُ خَاسِئًا وَهُوَ حَسِيرٌ
+++
Tidak akan kamu lihat sesuatu yang tidak seimbang pada ciptaan Tuhan Yang Maha Pengasih. Maka lihatlah sekali lagi, adakah kamu lihat sesuatu yang cacat? Kemudian ulangi pandangan(mu) sekali lagi (dan) sekali lagi, niscaya pandanganmu akan kembali kepadamu tanpa menemukan cacat dan ia (pandanganmu) dalam keadaan letih.
:::

Ayat ini menegaskan kesempurnaan ciptaan Allah yang tidak bercacat walau diperiksa berulang kali. Sebagai renungan: karya manusia justru penuh kekurangan, maka kita perlu rendah hati dan memeriksanya berulang-ulang.
:::

## Ringkasan

- Uji otomatis cepat, konsisten, dan menjadi dokumentasi.
- assert dan unittest (assertEqual, assertRaises).
- Kasus: normal, batas, salah.
- Siklus: uji gagal → kode → lulus → rapikan.
- Bug ditemukan → tulis uji dulu → perbaiki (cegah regresi).

## Latihan Mandiri

1. Sebutkan kasus batas untuk aturan "lulus bila nilai ≥ 75".
2. Metode unittest untuk memeriksa error?
3. Apa arti regresi?
4. Bolehkah mengubah uji supaya lulus?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** 74, 75 (dan 0, 100) · **2.** `assertRaises` · **3.** Bug lama muncul lagi setelah kode diubah. · **4.** Tidak, kecuali spesifikasinya memang berubah.
:::
