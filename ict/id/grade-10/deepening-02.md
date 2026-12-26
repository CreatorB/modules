---
title: 'Struktur Data: Stack, Queue, dan Tree'
grade: 10
semester: 3
number: 2
status: deepening
strand: Pemrograman
prerequisite: 'Buku ini Kelas 10: Python Dictionary dan File.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menjelaskan kenapa pemilihan struktur data penting.
2. Memakai stack (LIFO) untuk undo dan pemeriksaan tanda kurung.
3. Memakai queue (FIFO) untuk antrean.
4. Memahami tree pada folder, HTML, dan silsilah.
5. Memilih struktur data yang tepat untuk suatu masalah.

::: note Di dunia kerja
Struktur data adalah dasar semua perangkat lunak dan materi wajib wawancara kerja programmer. Memilih struktur yang tepat membuat program cepat dan rapi.
:::

## 1. Stack: Terakhir Masuk, Pertama Keluar (LIFO)

Seperti tumpukan piring: yang terakhir ditaruh, diambil pertama. Dipakai pada tombol Undo, tombol Back browser, dan pemeriksaan tanda kurung.

```
tumpukan = []
tumpukan.append(3)   # push
tumpukan.append(7)
tumpukan.pop()       # pop → 7, sisa [3]
```

```
def seimbang(teks):
    pasangan = {")": "(", "]": "[", "}": "{"}
    s = []
    for ch in teks:
        if ch in "([{": s.append(ch)
        elif ch in pasangan:
            if not s or s.pop() != pasangan[ch]: return False
    return len(s) == 0

print(seimbang("{[()]}"), seimbang("([)]"))   # True False
```

## 2. Queue: Pertama Masuk, Pertama Keluar (FIFO)

Seperti antrean wudhu atau antrean cetak printer.

```
from collections import deque
antre = deque(["Ali", "Budi"])
antre.append("Cahya")      # masuk antrean di belakang
antre.popleft()            # keluar dari depan → "Ali"
```

## 3. Tree: Struktur Bercabang

```
TIK/                       <html>
├── Kelas7/                 ├── <head>
│   └── poster.svg          └── <body>
└── Kelas8/                     ├── <h1>
    └── data.ods                └── <p>
```

Satu **akar**, bercabang ke **anak**, berakhir di **daun**. Kedalaman tree adalah jumlah tingkat dari akar ke daun terjauh.

## 4. Memilih Struktur Data

::: table 55% -
| Kebutuhan | Struktur |
|---|---|
| Urutan data, akses berdasarkan nomor | List |
| Cari berdasarkan kunci (NIS → nama) | Dictionary |
| Batalkan langkah terakhir | Stack |
| Layani sesuai urutan datang | Queue |
| Data bertingkat (folder, organisasi) | Tree |
:::

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Telusuri operasi stack dan queue dengan kertas sebelum menulis kode.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Jelaskan kapan saya sebaiknya memakai deque daripada list biasa untuk antrean di Python, dengan contoh singkat."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Uji kode dengan contoh kecil.
2. Pahami alasannya, bukan hanya kodenya.
3. Bandingkan dengan dokumentasi resmi Python.

## Adab: Ilmu Mengangkat Derajat

::: adab Ilmu Mengangkat Derajat
::: verse QS. Al-Mujadilah: 11
يَرْفَعِ اللَّهُ الَّذِينَ آمَنُوا مِنكُمْ وَالَّذِينَ أُوتُوا الْعِلْمَ دَرَجَاتٍ
+++
Allah akan mengangkat (derajat) orang-orang yang beriman di antaramu dan orang-orang yang diberi ilmu beberapa derajat.
:::

Materi abstrak seperti struktur data menuntut kesabaran. Ayat ini memotivasi bahwa iman dan ilmu yang bermanfaat mengangkat derajat seseorang di sisi Allah.
:::

## Ringkasan

- Stack (LIFO): append/pop. Undo, Back, tanda kurung.
- Queue (FIFO): deque, append/popleft. Antrean.
- Tree: akar, anak, daun, kedalaman.
- Pilih: list, dict, stack, queue, tree sesuai kebutuhan.

## Latihan Mandiri

1. Stack: push 1, push 2, pop, push 3. Isi akhir?
2. Queue: masuk A, B, C, lalu keluar satu. Siapa yang keluar?
3. Apakah "(\]" seimbang?
4. Struktur yang cocok untuk riwayat Undo?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** \[1, 3\] · **2.** A · **3.** Tidak · **4.** Stack
:::
