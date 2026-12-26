---
title: Kalkulator Faraid Sederhana (Kasus Dasar)
grade: 11
semester: 3
number: 4
status: deepening
strand: Pemrograman
prerequisite: 'Buku ini Kelas 11: OOP. Sebaiknya bersamaan dengan pelajaran fikih mawaris.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Memahami urutan pengurusan harta sebelum dibagi.
2. Mengenal bagian pasti (furudh) dasar dan 'ashabah anak.
3. Menerjemahkan aturan fikih menjadi program dengan pecahan.
4. Memeriksa bahwa jumlah bagian tepat satu.
5. Menyadari batas program dan pentingnya verifikasi ustadz.

::: note Di dunia kerja
Menerjemahkan aturan (hukum, pajak, peraturan perusahaan) menjadi program yang tepat adalah pekerjaan penting di bidang teknologi. Faraid adalah latihan yang sangat baik: aturannya jelas, dan kesalahan berakibat nyata.
:::

::: warning Penting
Ilmu faraid luas dan rinci. Modul ini hanya mencakup **kasus dasar**: almarhum/almarhumah meninggalkan minimal satu anak laki-laki, dengan atau tanpa suami/istri, ayah, dan ibu. Kasus lain (tanpa anak laki-laki, ada saudara, kakek, 'aul, radd, dsb.) **tidak** ditangani. Setiap hasil wajib diperiksa ustadz ahli faraid.
:::

## 1. Urutan Sebelum Dibagi

1. Biaya pengurusan jenazah secukupnya.
2. Melunasi utang almarhum.
3. Menunaikan wasiat, paling banyak sepertiga harta (dan bukan untuk ahli waris).
4. Sisanya adalah harta warisan yang dibagi kepada ahli waris.

## 2. Bagian dalam Kasus Dasar (ada anak laki-laki)

::: table 40% -
| Ahli waris | Bagian |
|---|---|
| Suami | 1/4 |
| Istri (satu atau lebih, dibagi rata) | 1/8 |
| Ibu | 1/6 |
| Ayah | 1/6 |
| Anak-anak | Sisa ('ashabah): anak laki-laki mendapat dua kali bagian anak perempuan |
:::

## 3. Program dengan Pecahan

```
from fractions import Fraction as F

def bagi(warisan, suami=False, istri=False, ayah=False, ibu=False, L=1, P=0):
    bagian = {}
    if suami: bagian["Suami"] = F(1, 4)
    if istri: bagian["Istri"] = F(1, 8)
    if ayah:  bagian["Ayah"]  = F(1, 6)
    if ibu:   bagian["Ibu"]   = F(1, 6)
    sisa = 1 - sum(bagian.values())
    unit = sisa / (2 * L + P)          # 1 anak laki = 2 unit, 1 anak perempuan = 1 unit
    bagian["Tiap anak laki-laki"] = 2 * unit
    if P: bagian["Tiap anak perempuan"] = unit
    for nama, f in bagian.items():
        print(f"{nama:22} {str(f):>6}  Rp{round(warisan * f):,}")
```

Pakai **Fraction** agar 1/6 tidak menjadi 0,1666… yang dibulatkan. Periksa: jumlah semua bagian (dikali banyak orangnya) harus tepat 1.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Hitung pembagian dengan tangan memakai pecahan terlebih dahulu, lalu cocokkan dengan program.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Periksa kode Python pembagian warisan saya hanya dari sisi pemrograman (pecahan, pembulatan, perulangan), bukan dari sisi hukumnya: \[kode\]."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Ketentuan hukum dirujuk kepada ustadz dan kitab, bukan AI.
2. Uji dengan contoh dari buku fikih.
3. Jangan memakai program untuk kasus di luar cakupan.

## Adab: Pembagian Waris adalah Ketetapan Allah

::: adab Pembagian Waris adalah Ketetapan Allah
::: verse QS. An-Nisa': 11
يُوصِيكُمُ اللَّهُ فِي أَوْلَادِكُمْ ۖ لِلذَّكَرِ مِثْلُ حَظِّ الْأُنثَيَيْنِ
+++
Allah mensyariatkan (mewajibkan) kepadamu tentang (pembagian warisan untuk) anak-anakmu, (yaitu) bagian seorang anak laki-laki sama dengan bagian dua orang anak perempuan.
:::

::: verse HR. Al-Bukhari no. 6732, Muslim no. 1615
أَلْحِقُوا الْفَرَائِضَ بِأَهْلِهَا، فَمَا بَقِيَ فَهُوَ لِأَوْلَى رَجُلٍ ذَكَرٍ
+++
Berikanlah bagian-bagian (warisan) yang telah ditentukan kepada yang berhak, dan sisanya untuk laki-laki yang paling dekat (kekerabatannya).
:::

Pembagian waris ditetapkan langsung oleh Allah dan Rasul-Nya. Program hanya alat bantu hitung. Ketepatan hukum dirujuk kepada ahli ilmu.
:::

## Ringkasan

- Urutan: jenazah → utang → wasiat (maks. 1/3) → warisan.
- Kasus dasar (ada anak laki-laki): suami 1/4, istri 1/8, ibu 1/6, ayah 1/6.
- Sisa untuk anak, laki-laki 2× perempuan.
- Pakai Fraction dan periksa jumlah = 1.
- Hanya kasus dasar. Wajib diverifikasi ustadz.

## Latihan Mandiri

1. Batas maksimal wasiat?
2. Bagian istri bila ada anak?
3. Suami 1/4, ibu 1/6, ayah 1/6. Berapa sisa untuk anak?
4. Sisa 1/2, anak 1 laki-laki dan 2 perempuan. Bagian anak laki-laki?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** Sepertiga harta (setelah utang), dan bukan untuk ahli waris. · **2.** 1/8 · **3.** 5/12 · **4.** 1/4 (2 unit dari 4 unit)
:::
