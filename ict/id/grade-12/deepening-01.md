---
title: 'Arsitektur Sistem: Skala, Cache, dan Keandalan'
grade: 12
semester: 3
number: 1
status: deepening
strand: Rekayasa Perangkat Lunak
prerequisite: 'Buku ini Kelas 12: Deployment dan Hosting.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menjelaskan arsitektur klien–server tiga lapis.
2. Menghitung beban dan kapasitas server sederhana.
3. Memahami skala vertikal dan horizontal, serta load balancer.
4. Menjelaskan cache dan pengaruhnya terhadap beban.
5. Menghitung ketersediaan (uptime) dan mengenali titik kegagalan tunggal.

::: note Di dunia kerja
Saat aplikasi dipakai ribuan orang, arsitektur menentukan apakah ia tetap cepat atau tumbang. Arsitek perangkat lunak dan site reliability engineer adalah peran bergaji tinggi yang membutuhkan cara berpikir ini.
:::

## 1. Tiga Lapis

::: steps
- Tampilan<br><span class="small">browser/aplikasi</span>
- Logika<br><span class="small">server aplikasi (Flask)</span>
- Data<br><span class="small">basis data</span>
:::

## 2. Beban dan Kapasitas

```
Beban (permintaan/detik) = pengguna aktif bersamaan × permintaan per pengguna per detik
Server dibutuhkan        = ⌈ beban ÷ kapasitas satu server ⌉
Contoh: 500 pengguna × 0,2 = 100 permintaan/detik; kapasitas 40 → 3 server
```

## 3. Skala

::: split
::: note Vertikal (scale up)
Server diperbesar: CPU/RAM ditambah. Sederhana, tetapi ada batasnya dan tetap satu titik kegagalan.
:::
+++
::: note Horizontal (scale out)
Server ditambah. Load balancer membagi permintaan. Lebih tahan gagal, tetapi lebih rumit.
:::
:::

## 4. Cache

Cache menyimpan hasil yang sering diminta di tempat yang lebih cepat (memori, CDN). Bila rasio **hit** 80%, hanya 20% permintaan yang sampai ke basis data.

```
Permintaan ke basis data = beban × (1 − rasio hit)
```

## 5. Keandalan

::: table 30% -
| Ketersediaan | Waktu mati per tahun (365 hari) |
|---|---|
| 99% | ± 87,6 jam (3,65 hari) |
| 99,9% | ± 8,76 jam |
| 99,99% | ± 52,6 menit |
:::

- **Titik kegagalan tunggal**: komponen yang bila mati membuat seluruh sistem mati (satu server, satu basis data, satu kabel).
- Atasi dengan cadangan (redundansi), replikasi basis data, dan backup yang diuji.
- Pantau dan catat (log), siapkan prosedur pemulihan.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Gambar arsitektur dan hitung beban dengan rumus sendiri sebelum bertanya.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Berikut arsitektur aplikasi pendaftaran santri baru saya: \[gambaran\]. Di mana titik kegagalan tunggalnya dan bagaimana mengatasinya dengan biaya rendah?"*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Hitung ulang angka kapasitas yang disebut AI.
2. Pertimbangkan biaya dan kemampuan tim pesantren.
3. Pilih solusi paling sederhana yang cukup.

## Adab: Saling Menguatkan seperti Bangunan

::: adab Saling Menguatkan seperti Bangunan
::: verse HR. Al-Bukhari no. 481, Muslim no. 2585
الْمُؤْمِنُ لِلْمُؤْمِنِ كَالْبُنْيَانِ يَشُدُّ بَعْضُهُ بَعْضًا
+++
Seorang mukmin bagi mukmin lainnya bagaikan bangunan, yang sebagiannya menguatkan sebagian yang lain.
:::

Hadits ini tentang ukhuwah: kaum mukminin saling menguatkan. Sebagai renungan bagi perancang sistem: sistem yang andal tersusun dari bagian-bagian yang saling menopang dan saling menjadi cadangan. Terlebih lagi tim pengembangnya: saling membantu dan menutupi kekurangan.
:::

## Ringkasan

- Tiga lapis: tampilan, logika, data.
- Beban = pengguna × permintaan/detik. Server = ⌈beban ÷ kapasitas⌉.
- Skala vertikal vs horizontal (load balancer).
- Cache: ke basis data = beban × (1 − hit).
- Ketersediaan 99,9% ≈ 8,76 jam mati/tahun. Hindari titik kegagalan tunggal.

## Latihan Mandiri

1. 1.000 pengguna × 0,1 permintaan/detik, kapasitas 30. Berapa server?
2. Beban 200, hit cache 90%. Permintaan ke basis data?
3. Waktu mati setahun untuk 99%?
4. Contoh titik kegagalan tunggal?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** 4 server (100 ÷ 30 = 3,33 → 4) · **2.** 20 per detik · **3.** ± 87,6 jam · **4.** Hanya satu server basis data tanpa cadangan.
:::
