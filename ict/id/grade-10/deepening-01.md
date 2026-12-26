---
title: 'Statistika untuk Keputusan: Sebaran dan Korelasi'
grade: 10
semester: 3
number: 1
status: deepening
strand: Data dan Analisis
prerequisite: 'Buku ini Kelas 10: Pivot dan Visualisasi Data.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menghitung rata-rata, median, modus, jangkauan, dan simpangan baku.
2. Memahami pengaruh pencilan (outlier) terhadap rata-rata.
3. Mengukur korelasi dan membaca arahnya.
4. Menjelaskan kenapa korelasi tidak sama dengan sebab-akibat.
5. Mengenali bias sampel dalam kesimpulan data.

::: note Di dunia kerja
Keputusan di bisnis, kesehatan, pendidikan, dan pemerintahan didasarkan pada data. Analis yang paham statistika dasar tidak mudah tertipu angka dan tidak menyesatkan orang lain.
:::

## 1. Ukuran Pemusatan dan Sebaran

::: table 24% 46% -
| Ukuran | Arti | Calc |
|---|---|---|
| Rata-rata (mean) | Jumlah ÷ banyak data | `=AVERAGE()` |
| Median | Nilai tengah setelah diurutkan | `=MEDIAN()` |
| Modus | Nilai yang paling sering muncul | `=MODE()` |
| Jangkauan | Terbesar − terkecil | `=MAX()-MIN()` |
| Simpangan baku | Rata-rata jauhnya data dari rata-rata | `=STDEVP()` (populasi) |
:::

## 2. Pencilan

Data uang saku 7 santri: 50, 55, 60, 60, 65, 70, **500** (ribu). Rata-ratanya 122,9 ribu, padahal hampir semua di bawah 70 ribu. Median 60 ribu lebih menggambarkan kebanyakan santri. Bila ada pencilan, laporkan median juga.

## 3. Korelasi

Koefisien korelasi **r** bernilai −1 sampai 1. Mendekati 1: naik bersama. Mendekati −1: satu naik, yang lain turun. Mendekati 0: tidak ada hubungan garis lurus. Di Calc: `=CORREL(A2:A9;B2:B9)`. Di Python 3.10+: `statistics.correlation(x, y)`.

## 4. Korelasi Bukan Sebab

::: note Contoh klasik
Penjualan es teh berkorelasi dengan jumlah santri yang sakit kepala. Apakah es teh menyebabkan sakit kepala? Belum tentu. Bisa jadi keduanya disebabkan **cuaca panas** (variabel ketiga). Untuk membuktikan sebab perlu percobaan yang dirancang, bukan sekadar korelasi.
:::

## 5. Bias Sampel

Survei kepuasan kantin yang hanya ditanyakan kepada santri yang sedang jajan di kantin akan cenderung positif. Sampel harus mewakili seluruh kelompok.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Hitung rata-rata, median, dan korelasi di Calc sendiri, lalu tafsirkan dengan kata-katamu.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Data saya menunjukkan korelasi 0,8 antara jam main gawai dan nilai. Variabel ketiga apa saja yang mungkin menjelaskan hubungan ini?"*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Cek ulang perhitungan dengan Calc.
2. Jangan menyimpulkan sebab-akibat hanya dari korelasi.
3. Data santri asli tidak diunggah ke AI.

## Adab: Larangan Menyimpulkan Sebab dari Kebetulan (Thiyarah)

::: adab Larangan Menyimpulkan Sebab dari Kebetulan (Thiyarah)
::: verse HR. Abu Dawud no. 3910, At-Tirmidzi no. 1614; At-Tirmidzi berkata: hasan shahih
الطِّيَرَةُ شِرْكٌ، الطِّيَرَةُ شِرْكٌ
+++
Thiyarah itu syirik, thiyarah itu syirik.
:::

Thiyarah adalah menganggap sial atau menyimpulkan nasib dari kejadian yang kebetulan, seperti arah terbang burung. Islam melarangnya karena menyandarkan sebab kepada yang bukan sebab. Pelajaran bagi pengolah data: jangan menetapkan sebab tanpa bukti yang sah, dan yakini bahwa segala sesuatu terjadi dengan takdir Allah.
:::

## Ringkasan

- Mean, median, modus, jangkauan, simpangan baku.
- Pencilan menarik rata-rata. Laporkan median juga.
- Korelasi r: −1 sampai 1.
- Korelasi ≠ sebab. Waspadai variabel ketiga.
- Sampel harus mewakili.

## Latihan Mandiri

1. Median dari 3, 9, 4, 7, 5?
2. Data 10, 10, 12, 50. Mana yang lebih mewakili, mean atau median?
3. r = −0,9 berarti?
4. Penjualan payung dan jumlah orang basah berkorelasi. Variabel ketiganya?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** 5 · **2.** Median (11), karena 50 adalah pencilan. · **3.** Hubungan kuat berlawanan arah. · **4.** Hujan.
:::
