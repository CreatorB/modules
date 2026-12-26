---
title: Graf dan Rute Terpendek
grade: 10
semester: 3
number: 3
status: deepening
strand: Algoritma
prerequisite: 'Buku ini Kelas 10: Pendalaman Struktur Data.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Mengenal simpul, sisi, bobot, dan arah pada graf.
2. Menyajikan graf dengan dictionary di Python.
3. Mencari rute terpendek dengan tabel (cara Dijkstra) secara manual.
4. Menulis program rute terpendek.
5. Mengenali penerapan graf di peta, jaringan, dan logistik.

::: note Di dunia kerja
Aplikasi peta, jaringan internet, pengiriman barang, dan rekomendasi pertemanan semuanya memakai graf. Algoritma rute terpendek adalah salah satu algoritma paling banyak dipakai di dunia.
:::

## 1. Istilah Graf

::: table 24% -
| Istilah | Contoh di pesantren |
|---|---|
| Simpul (node) | Asrama, Masjid, Kelas, Dapur, Lab |
| Sisi (edge) | Jalan antara dua tempat |
| Bobot | Waktu tempuh dalam menit |
| Berarah | Jalan satu arah (bila ada) |
:::

## 2. Menyimpan Graf di Python

```
graf = {
  "Asrama": {"Masjid": 4, "Dapur": 2},
  "Masjid": {"Asrama": 4, "Kelas": 3},
  "Dapur":  {"Asrama": 2, "Kelas": 6},
  "Kelas":  {"Masjid": 3, "Dapur": 6, "Lab": 2},
  "Lab":    {"Kelas": 2},
}
```

## 3. Cara Dijkstra dengan Tabel

1. Beri jarak 0 pada titik awal, ∞ pada yang lain.
2. Pilih simpul belum dikunjungi dengan jarak terkecil.
3. Perbarui jarak tetangganya bila lewat simpul ini lebih dekat.
4. Tandai simpul itu selesai. Ulangi sampai tujuan selesai.
5. Telusuri balik untuk mendapat rutenya.

```
import heapq
def terpendek(graf, awal, tujuan):
    antre = [(0, awal, [awal])]
    selesai = set()
    while antre:
        jarak, u, rute = heapq.heappop(antre)
        if u == tujuan: return jarak, rute
        if u in selesai: continue
        selesai.add(u)
        for v, w in graf[u].items():
            if v not in selesai:
                heapq.heappush(antre, (jarak + w, v, rute + [v]))

print(terpendek(graf, "Asrama", "Lab"))   # (9, ['Asrama', 'Masjid', 'Kelas', 'Lab'])
```

::: small
Bobot harus bernilai positif agar cara Dijkstra benar.
:::

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Isi tabel Dijkstra dengan tangan terlebih dahulu agar paham alurnya.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Periksa tabel langkah Dijkstra saya untuk graf ini: \[graf\] \[tabel\]. Tunjukkan langkah pertama yang salah saja."*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Bandingkan hasil dengan program.
2. Cek kembali bobot yang kamu salin.
3. Pahami kenapa rute itu terpendek.

## Adab: Petunjuk Arah dari Allah

::: adab Petunjuk Arah dari Allah
::: verse QS. An-Nahl: 16
وَعَلَامَاتٍ ۚ وَبِالنَّجْمِ هُمْ يَهْتَدُونَ
+++
Dan (Dia ciptakan) tanda-tanda (penunjuk jalan). Dan dengan bintang-bintang mereka mendapat petunjuk.
:::

Allah menjadikan tanda-tanda alam sebagai penunjuk arah bagi manusia. Alat navigasi modern adalah kelanjutan dari pemanfaatan nikmat itu. Bersyukurlah dan gunakan untuk kebaikan.
:::

## Ringkasan

- Graf: simpul, sisi, bobot, arah.
- Simpan dengan dictionary bersarang.
- Dijkstra: pilih jarak terkecil, perbarui tetangga, ulangi.
- Bobot harus positif.
- Dipakai di peta, jaringan, logistik.

## Latihan Mandiri

1. A–B 2, B–C 3, A–C 6. Rute terpendek A ke C?
2. Apa arti bobot pada graf peta?
3. Kenapa Dijkstra memilih simpul berjarak terkecil dulu?
4. Struktur Python untuk menyimpan graf?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** A–B–C = 5 · **2.** Jarak atau waktu tempuh. · **3.** Karena jaraknya pasti sudah final (bobot positif). · **4.** Dictionary bersarang (daftar ketetanggaan).
:::
