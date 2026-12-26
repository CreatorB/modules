---
title: Pemodelan dan Simulasi
grade: 11
semester: 3
number: 5
status: deepening
strand: Berpikir Komputasional
prerequisite: 'Buku ini Kelas 10: Pendalaman Statistika dan Struktur Data (queue).'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menjelaskan model sebagai penyederhanaan kenyataan.
2. Menentukan variabel, aturan, dan asumsi model.
3. Membuat simulasi antrean dengan Python.
4. Menguji skenario "bagaimana jika".
5. Memvalidasi model dengan data nyata.

::: note Di dunia kerja
Simulasi dipakai untuk merancang bandara, rumah sakit, lalu lintas, pabrik, hingga keuangan. Dengan simulasi, keputusan diuji di komputer sebelum menghabiskan biaya di dunia nyata.
:::

## 1. Apa Itu Model?

Model adalah **penyederhanaan** kenyataan untuk menjawab satu pertanyaan. Peta adalah model kota. Rumus antrean adalah model tempat wudhu. Model selalu memiliki **asumsi**, misalnya semua santri wudhu tepat 2 menit.

::: table 22% -
| Unsur | Contoh antrean wudhu |
|---|---|
| Pertanyaan | Berapa kran agar semua selesai sebelum iqamah? |
| Variabel | Jumlah santri, jumlah kran, lama wudhu, jarak kedatangan |
| Aturan | Santri memakai kran yang paling cepat kosong |
| Asumsi | Lama wudhu sama, tidak ada yang menyerobot |
:::

## 2. Simulasi Sederhana

```
import math
def semua_datang_bersama(n, k, durasi):
    selesai = math.ceil(n / k) * durasi
    tunggu = sum((i // k) * durasi for i in range(n)) / n
    return selesai, tunggu

def datang_bertahap(n, k, durasi, jeda):
    kosong = [0.0] * k          # kapan setiap kran kosong
    tunggu = []
    for i in range(n):
        tiba = i * jeda
        j = kosong.index(min(kosong))
        mulai = max(tiba, kosong[j])
        tunggu.append(mulai - tiba)
        kosong[j] = mulai + durasi
    return max(kosong), sum(tunggu) / n

print(semua_datang_bersama(40, 6, 2))     # (14, ...)
```

## 3. Skenario "Bagaimana Jika"

- Bagaimana jika kran ditambah 2?
- Bagaimana jika santri datang bertahap, bukan bersamaan?
- Bagaimana jika lama wudhu acak antara 1,5–3 menit? (pakai `random` dengan `random.seed()` agar bisa diulang)

## 4. Validasi

Bandingkan hasil model dengan pengamatan nyata: catat waktu antrean sebenarnya. Bila jauh berbeda, perbaiki asumsi. Model yang belum divalidasi jangan dijadikan satu-satunya dasar keputusan.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Tentukan sendiri variabel dan asumsi model dari pengamatan langsung di lokasi.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Saya memodelkan antrean wudhu dengan asumsi \[asumsi\]. Asumsi mana yang paling mungkin tidak sesuai kenyataan dan bagaimana mengujinya?"*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Uji kode simulasi dengan kasus kecil yang bisa dihitung manual.
2. Validasi dengan data pengamatan.
3. Sebutkan asumsi dalam laporan.

## Adab: Merenungkan Ciptaan dan Tidak Menganggapnya Sia-Sia

::: adab Merenungkan Ciptaan dan Tidak Menganggapnya Sia-Sia
::: verse QS. Ali 'Imran: 191
وَيَتَفَكَّرُونَ فِي خَلْقِ السَّمَاوَاتِ وَالْأَرْضِ رَبَّنَا مَا خَلَقْتَ هَٰذَا بَاطِلًا سُبْحَانَكَ فَقِنَا عَذَابَ النَّارِ
+++
…dan mereka memikirkan tentang penciptaan langit dan bumi (seraya berkata), "Ya Tuhan kami, tidaklah Engkau menciptakan semua ini sia-sia. Mahasuci Engkau, lindungilah kami dari azab neraka."
:::

Memodelkan alam dan kehidupan adalah bagian dari tafakkur. Semakin kita mencoba memodelkan sesuatu, semakin terasa betapa rumit dan teraturnya ciptaan Allah, dan betapa sederhananya model buatan manusia.
:::

## Ringkasan

- Model = penyederhanaan untuk satu pertanyaan, dengan asumsi.
- Unsur: pertanyaan, variabel, aturan, asumsi.
- Simulasi antrean: kran paling cepat kosong.
- Skenario bagaimana jika; random dengan seed.
- Validasi dengan data nyata.

## Latihan Mandiri

1. 40 santri datang bersamaan, 5 kran, 2 menit. Kapan semua selesai?
2. Apa itu asumsi model?
3. Kenapa memakai random.seed?
4. Langkah setelah membuat model?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** 16 menit · **2.** Anggapan penyederhanaan, misal lama wudhu selalu sama. · **3.** Agar hasil acak bisa diulang persis. · **4.** Validasi dengan data nyata.
:::
