---
title: Rekursi dan Kompleksitas Algoritma
grade: 11
semester: 3
number: 1
status: deepening
strand: Algoritma
prerequisite: 'Buku ini Kelas 11: Searching dan Sorting.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menjelaskan rekursi: kasus dasar dan kasus rekursif.
2. Menulis fungsi rekursif sederhana.
3. Mengenali bahaya rekursi tanpa kasus dasar dan pemborosan perhitungan.
4. Membaca notasi O: O(1), O(log n), O(n), O(n log n), O(n²).
5. Memilih algoritma berdasarkan pertumbuhan jumlah langkah.

::: note Di dunia kerja
Programmer profesional menilai algoritma dari seberapa cepat ia melambat ketika data membesar. Rekursi dan notasi O adalah materi wajib di kuliah informatika dan wawancara kerja.
:::

## 1. Rekursi

Fungsi rekursif memanggil dirinya sendiri untuk versi masalah yang lebih kecil, sampai mencapai **kasus dasar** yang langsung diketahui jawabannya.

```
def faktorial(n):
    if n <= 1:              # kasus dasar
        return 1
    return n * faktorial(n - 1)   # kasus rekursif

def jumlah_digit(n):
    if n < 10: return n
    return n % 10 + jumlah_digit(n // 10)

print(faktorial(5), jumlah_digit(2026))   # 120 10
```

::: warning Tanpa kasus dasar
Fungsi akan memanggil dirinya terus sampai Python berhenti dengan `RecursionError`. Pastikan setiap panggilan bergerak mendekati kasus dasar.
:::

## 2. Rekursi yang Boros

```
def fib(n):                       # 0, 1, 1, 2, 3, 5, 8, ...
    return n if n < 2 else fib(n - 1) + fib(n - 2)
# fib(30) memanggil fungsi lebih dari 2,6 juta kali karena menghitung ulang hal yang sama
```

Solusinya: simpan hasil yang sudah dihitung (memoization), misalnya dengan `@functools.lru_cache`, atau ubah ke perulangan biasa.

## 3. Notasi O: Seberapa Cepat Melambat?

::: table 14% 16% 36% -
| Notasi | Nama | Contoh | Langkah bila n = 1.000.000 |
|---|---|---|---|
| O(1) | Konstan | Ambil data dari dictionary | 1 |
| O(log n) | Logaritmik | Binary search | ± 20 |
| O(n) | Linear | Linear search, menjumlah list | 1.000.000 |
| O(n log n) |  | Pengurutan yang baik (sort Python) | ± 20.000.000 |
| O(n²) | Kuadratik | Bubble sort, dua perulangan bersarang | 1.000.000.000.000 |
:::

Pada data kecil semua terasa cepat. Pada data besar, perbedaan O(n log n) dan O(n²) bisa berarti detik melawan berhari-hari.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Telusuri pohon panggilan rekursi di kertas untuk n kecil sebelum menjalankan program.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Berapa kompleksitas (notasi O) fungsi saya ini dan bagian mana yang membuatnya lambat? Jelaskan alasannya: \[kode\]."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Buktikan dengan mengukur waktu untuk beberapa ukuran n.
2. Pahami alasannya, bukan sekadar label O.
3. Uji hasil fungsi tetap benar setelah dioptimalkan.

## Adab: Allah Tidak Membebani di Luar Kemampuan

::: adab Allah Tidak Membebani di Luar Kemampuan
::: verse QS. Al-Baqarah: 286
لَا يُكَلِّفُ اللَّهُ نَفْسًا إِلَّا وُسْعَهَا
+++
Allah tidak membebani seseorang melainkan sesuai dengan kesanggupannya.
:::

Ayat ini tentang taklif syariat yang selalu sesuai kemampuan hamba. Sebagai renungan: rekursi mengajarkan memecah masalah besar menjadi bagian yang sanggup diselesaikan. Kerjakan bagian demi bagian dengan sungguh-sungguh, jangan putus asa melihat besarnya masalah.
:::

## Ringkasan

<ul><li>Rekursi: kasus dasar + kasus rekursif yang mendekati dasar.</li><li>Tanpa kasus dasar → RecursionError.</li><li>Rekursi boros (fib) diperbaiki dengan memoization atau perulangan.</li><li>O(1) &lt; O(log n) &lt; O(n) &lt; O(n log n) &lt; O(n²).</li><li>Pilih algoritma berdasarkan pertumbuhan langkah.</li></ul>

## Latihan Mandiri

1. Apa kasus dasar faktorial?
2. Hasil jumlah\_digit(907)?
3. Kompleksitas binary search?
4. Dua perulangan bersarang sepanjang n biasanya berkompleksitas?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** n ≤ 1 → 1 · **2.** 16 · **3.** O(log n) · **4.** O(n²)
:::
