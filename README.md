# Simulasi Visual Knapsack Problem (Brute Force)

Aplikasi ini dibuat untuk memenuhi Tugas Mata Kuliah Desain & Analisis Algoritma. Program ini mensimulasikan penyelesaian **Knapsack Problem** menggunakan algoritma **Brute Force** dengan antarmuka grafis (GUI) interaktif berbasis Python (Tkinter).

## 👨‍🎓 Identitas Mahasiswa

| Atribut | Detail |
| :--- | :--- |
| **Nama** | Muhammad Hilmi |
| **NPM** | 4524210066 |
| **Problem** | Knapsack Problem |
| **Algorithm** | Brute Force |
| **Tanggal** | 5 Desember 2025 |

---

## 📖 Deskripsi Masalah

**Knapsack Problem** adalah masalah optimasi kombinatorik: <br/>
Diberikan sekumpulan barang, masing-masing dengan bobot (*weight*) dan nilai (*value*), tentukan barang mana saja yang harus dimasukkan ke dalam koleksi (tas) sehingga total nilai setinggi mungkin tanpa melebihi batas kapasitas total bobot.

Aplikasi ini menggunakan pendekatan **Brute Force**, yang berarti:
1. Menghasilkan **SEMUA** kemungkinan kombinasi barang ($2^n$ kombinasi).
2. Mengecek apakah total berat kombinasi tersebut $\le$ Kapasitas Tas.
3. Memilih kombinasi valid dengan total harga tertinggi.

---

## 🚀 Fitur Aplikasi

Aplikasi ini tidak hanya menampilkan hasil akhir, tetapi memvisualisasikan proses pencarian solusi:

1.  **Step-by-Step Execution:** Pengguna bisa melihat setiap langkah pemeriksaan kombinasi (Next Step / Previous Step).
2.  **Visual Log:** Panel log berwarna untuk membedakan status kombinasi:
    *   🔴 **Invalid:** Berat melebihi kapasitas.
    *   🟢 **Valid:** Masuk akal, tapi bukan yang terbaik.
    *   🔵 **New Record:** Kombinasi valid dengan nilai tertinggi sejauh ini.
3.  **Code & Pseudocode Viewer:** Menampilkan *source code* Python dan *pseudocode* algoritma secara berdampingan dengan penyorotan sintaks (syntax highlighting).
4.  **Auto Run:** Mode otomatis untuk menjalankan simulasi hingga selesai.
5.  **Data Real-time:** Menampilkan barang yang sedang dicek, total berat, dan total harga pada setiap iterasi.

---

## 🛠️ Struktur File

*   `main.py`: Berisi logika inti algoritma Brute Force.
*   `ui.py`: Berisi kode antarmuka pengguna (GUI) menggunakan `tkinter`. Mengatur layout, tombol, tabel, dan sinkronisasi dengan logika algoritma.

---

## ⚙️ Cara Menjalankan Program

### Prasyarat
Pastikan **Python 3.x** sudah terinstall di komputer Anda. Modul `tkinter` biasanya sudah terinstall secara otomatis bersama Python.

### Langkah-langkah
1.  Pastikan file `main.py` dan `ui.py` berada dalam satu folder yang sama.
2.  Buka terminal/command prompt di folder tersebut.
3.  Jalankan perintah berikut:

```bash
python ui.py
```

---

## 🧠 Penjelasan Algoritma (Brute Force)

Dalam kode `main.py`, algoritma bekerja sebagai berikut:

1.  Misalkan ada **n** barang. Total kemungkinan kombinasi adalah **$2^n$**.
2.  Kita melakukan loop dari `0` sampai `2^n - 1`.
3.  Setiap angka dalam loop direpresentasikan dalam **biner** (Bitmasking).
    *   Contoh: Jika iterasi ke-5 (biner `00101`), artinya barang ke-1 dan ke-3 diambil (bit 1), sedangkan barang lainnya tidak (bit 0).
4.  Hitung total berat dan nilai untuk subset tersebut.
5.  Simpan sebagai solusi terbaik jika:
    *   Total Berat $\le$ Kapasitas.
    *   Total Nilai $>$ Nilai Terbaik Saat Ini.

**Kompleksitas Waktu:** $O(2^n)$ — Sangat akurat namun lambat untuk jumlah data (n) yang sangat besar.

---

## 📸 Preview

Aplikasi menampilkan:
*   **Kiri:** Konfigurasi masalah, daftar barang, kontrol tombol, dan log proses.
*   **Kanan:** Source code asli dan Pseudocode yang di-*highlight* sesuai langkah yang sedang berjalan.

---
*Dibuat dengan Python & Tkinter.*
