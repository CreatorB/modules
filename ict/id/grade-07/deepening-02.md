---
title: 'Logika: DAN, ATAU, BUKAN, dan Tabel Kebenaran'
grade: 7
semester: 3
number: 2
status: deepening
strand: Berpikir Komputasional
prerequisite: 'Buku ini Kelas 7: Berpikir Komputasional dan Scratch.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Mengenali pernyataan (proposisi) yang bernilai benar atau salah.
2. Memakai DAN, ATAU, BUKAN dengan tepat.
3. Menyusun tabel kebenaran untuk 2–3 pernyataan.
4. Memahami jika–maka dan hukum De Morgan.
5. Menerapkan logika di spreadsheet, pemrograman, dan pencarian.

::: note Di dunia kerja
Logika adalah bahasa dasar komputer: rumus spreadsheet, kode program, filter data, dan aturan sistem. Orang yang logikanya rapi lebih jarang membuat kesalahan aturan.
:::

## 1. Pernyataan

Pernyataan adalah kalimat yang bisa dinilai **Benar (B)** atau **Salah (S)**. "Hari ini Jumat" adalah pernyataan. "Tolong tutup pintu" bukan pernyataan.

## 2. Tiga Operator Dasar

| p | q | p DAN q | p ATAU q | BUKAN p |
|---|---|---|---|---|
| B | B | B | B | S |
| B | S | S | B | S |
| S | B | S | B | B |
| S | S | S | S | B |

- **DAN** benar hanya jika **keduanya** benar.
- **ATAU** benar jika **minimal satu** benar.
- **BUKAN** membalik nilai.

## 3. Tabel Kebenaran 3 Pernyataan

Dengan 3 pernyataan ada 2 × 2 × 2 = **8 baris**. Isi kolom bantu langkah demi langkah, misalnya hitung (p DAN q) dulu, baru ATAU r.

## 4. Jika–Maka

"Jika hujan, maka lapangan basah" hanya **salah** bila hujan benar terjadi tetapi lapangan tidak basah. Bila tidak hujan, pernyataan itu dianggap tidak dilanggar.

## 5. Hukum De Morgan

```
BUKAN (p DAN q)  sama dengan  (BUKAN p) ATAU (BUKAN q)
BUKAN (p ATAU q) sama dengan  (BUKAN p) DAN (BUKAN q)
```

## 6. Di Mana Logika Dipakai

::: table 22% -
| Tempat | Contoh |
|---|---|
| Calc | `=AND(B2>=75; C2="lunas")`, `=OR(...)`, `=NOT(...)` |
| Scratch/Python | `if nilai >= 75 and hadir >= 80:` |
| Mesin pencari | kata1 kata2 (DAN), kata1 OR kata2, kata1 -kata2 (BUKAN) |
:::

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Susun tabel kebenaran sendiri dengan pensil. Inilah latihan berpikir runtut.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Periksa tabel kebenaran saya untuk (p DAN q) ATAU r. Tunjukkan baris yang salah saja, jangan beri seluruh jawaban: \[tabel\]."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Hitung ulang baris yang ditunjuk AI.
2. Ingat aturan dasar: DAN butuh keduanya benar.
3. Bandingkan dengan rumus Calc.

## Adab: Memakai Akal untuk Memahami Tanda-Tanda Allah

::: adab Memakai Akal untuk Memahami Tanda-Tanda Allah
::: verse QS. Ar-Ra'd: 4 (potongan ayat)
إِنَّ فِي ذَٰلِكَ لَآيَاتٍ لِّقَوْمٍ يَعْقِلُونَ
+++
Sungguh, pada yang demikian itu terdapat tanda-tanda (kebesaran Allah) bagi kaum yang mengerti (berakal).
:::

Al-Qur'an berulang kali mengajak manusia memakai akal. Berpikir runtut dan logis adalah bagian dari mensyukuri akal, selama tetap tunduk kepada wahyu.
:::

## Ringkasan

- Pernyataan bernilai B atau S.
- DAN: keduanya B. ATAU: minimal satu B. BUKAN: membalik.
- 3 pernyataan → 8 baris tabel kebenaran.
- Jika–maka salah hanya bila sebab B dan akibat S.
- De Morgan: BUKAN (p DAN q) = BUKAN p ATAU BUKAN q.

## Latihan Mandiri

1. p = B, q = S. Berapa nilai p DAN q?
2. p = B, q = S. Berapa nilai p ATAU q?
3. Berapa baris tabel kebenaran untuk 4 pernyataan?
4. Ubah dengan De Morgan: BUKAN (hujan ATAU angin).

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** S · **2.** B · **3.** 16 baris (2⁴) · **4.** (BUKAN hujan) DAN (BUKAN angin)
:::
