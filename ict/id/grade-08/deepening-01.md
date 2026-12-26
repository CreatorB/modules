---
title: Merawat Perangkat dan Troubleshooting
grade: 8
semester: 3
number: 1
status: deepening
strand: Perangkat dan Sistem
prerequisite: 'Buku ini Kelas 8: Hardware.'
theory: 'Di kelas: 5'' pembuka · 25'' materi · 10'' kuis kilat. Mandiri: ± 60'' membaca contoh + latihan mandiri'
practicum: 'Di kelas: lembar praktikum (Bank Soal). Mandiri: kerjakan Level 1–2 lembar praktikum bila diberikan guru'
---

## Target Bab

Setelah bab ini, kamu bisa:

1. Menerapkan metode diagnosis masalah yang runtut.
2. Menangani masalah umum: tidak menyala, layar hitam, lambat, internet putus, printer.
3. Memakai alat bawaan Windows: Task Manager, ipconfig, ping.
4. Melakukan perawatan rutin dan backup sebelum perbaikan.
5. Memperlakukan sampah elektronik dengan bertanggung jawab.

::: note Di dunia kerja
Teknisi IT support adalah pintu masuk karier TI yang banyak lowongannya. Di rumah dan pesantren pun, orang yang bisa memperbaiki masalah komputer sangat membantu.
:::

## 1. Metode Diagnosis

::: steps
- Kenali gejala<br><span class="small">apa persisnya?</span>
- Apa yang berubah?<br><span class="small">sebelum rusak</span>
- Dugaan<br><span class="small">dari yang paling sederhana</span>
- Uji satu per satu
- Catat dan cegah
:::

::: small
Mulailah dari penyebab yang **paling sederhana dan murah**: kabel, tombol, colokan, pengaturan. Banyak "kerusakan" ternyata kabel longgar.
:::

## 2. Masalah Umum

::: table 24% -
| Gejala | Periksa berurutan |
|---|---|
| PC tidak menyala | Stopkontak dan kabel daya → saklar PSU di belakang → tombol power → lampu indikator |
| Menyala tetapi layar hitam | Monitor menyala? → kabel video → pilihan input monitor (HDMI/VGA) → RAM terpasang baik (oleh guru) |
| Sangat lambat | Task Manager (Ctrl+Shift+Esc): CPU/memori/disk 100%? → aplikasi startup → ruang disk penuh → pembaruan berjalan |
| Internet tidak bisa | Kabel/Wi-Fi → `ipconfig` (ada alamat IP?) → `ping 8.8.8.8` (jalur keluar) → `ping google.com` (DNS) |
| Printer tidak mencetak | Daya dan kertas → printer default yang benar → antrean cetak macet (hapus) → driver |
:::

## 3. Perawatan Rutin

- Bersihkan debu dan jaga ventilasi. Panas berlebih memperpendek umur perangkat.
- Pasang pembaruan sistem dan jalankan Windows Security.
- Kosongkan ruang disk: hapus file sementara, pindahkan arsip.
- **Backup sebelum memperbaiki apa pun.** Instal ulang sistem dilakukan hanya setelah data aman, dengan izin pemilik.

## 4. Sampah Elektronik

Baterai, ponsel, dan papan sirkuit mengandung bahan berbahaya. Jangan dibuang ke tempat sampah biasa atau dibakar. Perbaiki bila bisa, hibahkan bila masih layak, dan serahkan ke pengumpul limbah elektronik bila rusak total.

## Cara Manual vs Cara dengan AI

::: split
::: note Cara manual (wajib dikuasai)
Ikuti metode diagnosis dan catat setiap langkah yang sudah dicoba sebelum bertanya.
:::
+++
::: note Cara dengan AI
Contoh prompt:<br>*"Laptop Windows saya lambat. Task Manager menunjukkan Disk 100%. Ini yang sudah saya coba: \[daftar\]. Apa langkah pemeriksaan berikutnya yang aman?"*
:::
:::

**Cek sebelum memakai jawaban AI:**

1. Jangan menjalankan perintah yang tidak kamu pahami.
2. Jangan membuka casing atau mengubah BIOS tanpa guru.
3. Backup dulu sebelum langkah besar.

## Adab: Tidak Membuat Kerusakan

::: adab Tidak Membuat Kerusakan
::: verse QS. Ar-Rum: 41
ظَهَرَ الْفَسَادُ فِي الْبَرِّ وَالْبَحْرِ بِمَا كَسَبَتْ أَيْدِي النَّاسِ لِيُذِيقَهُم بَعْضَ الَّذِي عَمِلُوا لَعَلَّهُمْ يَرْجِعُونَ
+++
Telah tampak kerusakan di darat dan di laut disebabkan perbuatan tangan manusia, supaya Allah merasakan kepada mereka sebagian dari (akibat) perbuatan mereka, agar mereka kembali (ke jalan yang benar).
:::

Merawat perangkat agar awet, memperbaiki daripada membuang, dan tidak membuang limbah elektronik sembarangan adalah bagian dari menjauhi kerusakan di bumi. Perangkat lab juga amanah yang harus dijaga.
:::

## Ringkasan

- Diagnosis: gejala → apa yang berubah → dugaan sederhana dulu → uji satu per satu → catat.
- Alat bawaan: Task Manager, ipconfig, ping.
- Backup sebelum memperbaiki.
- Perawatan: debu, pembaruan, ruang disk.
- Limbah elektronik diserahkan ke pengumpul, bukan dibuang biasa.

## Latihan Mandiri

1. ping 8.8.8.8 berhasil, ping google.com gagal. Dugaan masalahnya?
2. Pintasan membuka Task Manager?
3. Langkah wajib sebelum instal ulang sistem?
4. Monitor menyala tapi "No Signal". Apa yang dicek?

::: answers
**Kunci latihan mandiri** (cocokkan setelah mengerjakan): **1.** DNS · **2.** Ctrl+Shift+Esc · **3.** Backup data dan izin pemilik. · **4.** Kabel video dan pilihan input monitor.
:::
