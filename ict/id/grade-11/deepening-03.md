---
title: Program Arah Kiblat dan Waktu Zuhur
grade: 11
semester: 3
number: 3
status: deepening
strand: Pemrograman
prerequisite: 'Buku ini Kelas 11: Python lanjut (fungsi dan modul math).'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Memahami koordinat lintang dan bujur.
2. Menghitung arah kiblat dengan rumus trigonometri bola.
3. Memahami perkiraan waktu zuhur dari bujur, zona waktu, dan perata waktu.
4. Menulis program dan membandingkannya dengan data resmi.
5. Menyadari batas program belajar dibanding penetapan resmi ahli falak.

::: note Di dunia kerja
Aplikasi jadwal shalat dan penunjuk kiblat dipakai jutaan muslim. Di baliknya ada matematika, astronomi, dan pemrograman yang harus akurat. Contoh nyata pemrograman yang melayani ibadah.
:::

## 1. Koordinat

Lintang (φ): derajat utara (+) atau selatan (−) khatulistiwa. Bujur (λ): derajat timur (+) atau barat (−) Greenwich. Ka'bah berada di sekitar **21,4225° LU, 39,8262° BT**.

## 2. Rumus Arah Kiblat

```
q = atan2( sin(Δλ),  cos φ · tan φk − sin φ · cos Δλ )
Δλ = λk − λ      (φk, λk = koordinat Ka'bah)
Hasil dalam derajat, diukur dari arah UTARA searah jarum jam (0–360°)
```

```
import math
KAABA = (21.4225, 39.8262)
def kiblat(lat, lon):
    p1, l1 = math.radians(lat), math.radians(lon)
    p2, l2 = map(math.radians, KAABA)
    dl = l2 - l1
    q = math.atan2(math.sin(dl), math.cos(p1)*math.tan(p2) - math.sin(p1)*math.cos(dl))
    return math.degrees(q) % 360

print(round(kiblat(-6.2088, 106.8456), 2))   # Jakarta
```

::: small
Untuk Jakarta hasilnya sekitar **295.15°**, yaitu sedikit ke utara dari arah barat. Arah ini mengikuti lingkaran besar (jalur terpendek di permukaan bumi), bukan garis lurus di peta datar.
:::

## 3. Perkiraan Waktu Zuhur

```
Zuhur ≈ 12.00 + (zona × 15 − bujur) × 4 menit − perata waktu + ihtiyath
zona: WIB = 7, WITA = 8, WIT = 9 · perata waktu (equation of time) berubah setiap hari
ihtiyath (kehati-hatian) misalnya +2 menit
```

Waktu shalat lain (Asar, Magrib, Isya, Subuh) memerlukan rumus ketinggian matahari yang lebih panjang. Itu bisa menjadi proyek lanjutan.

## 4. Memeriksa Hasil

- Bandingkan jadwalmu dengan jadwal resmi Kementerian Agama untuk kota yang sama.
- Arah kiblat dapat dicek saat **Rashdul Qiblah**: dua kali setahun (sekitar 27–28 Mei dan 15–16 Juli) matahari tepat di atas Ka'bah. Di tempat yang saat itu masih melihat matahari, arah kiblat adalah arah dari ujung bayangan benda tegak menuju bendanya (menghadap matahari).
- Kompas dipengaruhi besi dan listrik di sekitarnya, jadi kalibrasi dan jauhkan dari logam.

::: warning Batas program ini
Program ini untuk belajar. Penetapan arah kiblat masjid dan jadwal resmi dilakukan oleh ahli falak dan Kementerian Agama. Bila hasilmu berbeda jauh, ikuti yang resmi dan tanyakan kepada ustadz.
:::

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Hitung kiblat satu kota dengan kalkulator ilmiah mengikuti rumus, lalu bandingkan dengan program.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Jelaskan langkah demi langkah rumus arah kiblat atan2 untuk siswa SMA, termasuk kenapa hasilnya perlu di-mod 360."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Cocokkan hasil program dengan sumber resmi.
2. Periksa satuan: radian di dalam fungsi trigonometri.
3. Jangan memakai program ini untuk menetapkan kiblat masjid.

## Adab: Shalat Tepat Waktu dan Menghadap Kiblat

::: adab Shalat Tepat Waktu dan Menghadap Kiblat
::: verse QS. An-Nisa': 103
إِنَّ الصَّلَاةَ كَانَتْ عَلَى الْمُؤْمِنِينَ كِتَابًا مَّوْقُوتًا
+++
Sesungguhnya shalat itu adalah kewajiban yang ditentukan waktunya atas orang-orang yang beriman.
:::

::: verse QS. Al-Baqarah: 144
فَوَلِّ وَجْهَكَ شَطْرَ الْمَسْجِدِ الْحَرَامِ ۚ وَحَيْثُ مَا كُنتُمْ فَوَلُّوا وُجُوهَكُمْ شَطْرَهُ
+++
Maka hadapkanlah wajahmu ke arah Masjidil Haram. Dan di mana saja kamu berada, hadapkanlah wajahmu ke arahnya.
:::

Ilmu hisab dan falak berkembang di dunia Islam antara lain untuk melayani ibadah: menentukan waktu shalat dan arah kiblat. Memakai ilmu dan teknologi untuk menyempurnakan ibadah adalah amal yang mulia, disertai rujukan kepada ahlinya.
:::

## Ringkasan

- Lintang (+ utara), bujur (+ timur). Ka'bah ± 21,42° LU, 39,83° BT.
- Kiblat = atan2(sin Δλ, cos φ tan φk − sin φ cos Δλ), dari utara searah jarum jam.
- Zuhur ≈ 12.00 + (zona×15 − bujur)×4 menit − perata waktu + ihtiyath.
- Cek dengan jadwal Kemenag dan Rashdul Qiblah.
- Penetapan resmi oleh ahli falak dan Kemenag.

## Latihan Mandiri

1. Satuan sudut yang dipakai fungsi math.sin di Python?
2. Kenapa hasil atan2 di-mod 360?
3. Zona waktu WITA dalam rumus zuhur?
4. Kapan Rashdul Qiblah terjadi?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** Radian · **2.** Agar hasil berada di 0–360° (bukan negatif). · **3.** 8 · **4.** Sekitar 27–28 Mei dan 15–16 Juli.
:::
