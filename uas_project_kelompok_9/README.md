# Sistem Donasi Bantuan Bencana (CLI)

## Deskripsi Proyek

Sistem Donasi Bantuan Bencana adalah aplikasi **berbasis Command Line Interface (CLI)** yang dibangun menggunakan **Python** dengan penerapan **Object-Oriented Programming (OOP)** secara menyeluruh serta **Layered Architecture**. Aplikasi ini bertujuan untuk membantu proses pengelolaan donasi bantuan bencana alam yang sering terjadi di Indonesia, baik berupa **logistik** maupun **dana**.

Proyek ini dikembangkan untuk memenuhi kebutuhan **Ujian Akhir Semester (UAS)** dengan mengacu pada modul pembelajaran yang telah ditentukan.

---

## Tujuan Aplikasi

- Mengelola data donatur dan bantuan
- Mencatat transaksi donasi secara terstruktur
- Menerapkan konsep OOP (Encapsulation, Inheritance, Polymorphism)
- Menerapkan prinsip **SOLID**
- Menggunakan **logging** sebagai pencatatan aktivitas sistem

---

## Arsitektur Sistem

Aplikasi ini menggunakan **Layered Architecture** yang memisahkan tanggung jawab setiap bagian sistem:

```
models        → Representasi entitas/data
repositories  → Penyimpanan data (simulasi List/Dict)
services      → Logika bisnis & aturan sistem
utils         → Fungsi bantu (formatter, logger)
main.py       → Entry point / Orchestrator
```

---

## Struktur Folder

```
UAS_Enviro_Kelompok_X/
│
├── models/
│   ├── user.py            # Class User, Donatur, Relawan
│   ├── bantuan.py         # Class Bantuan, BantuanLogistik, BantuanDana
│   └── donasi.py          # Class Donasi
│
├── repositories/
│   ├── base_repository.py # Abstract Repository (DIP)
│   └── bantuan_repository.py
│
├── services/
│   └── donasi_service.py  # Logika bisnis donasi
│
├── utils/
│   ├── formatter.py       # Format rupiah & waktu
│   └── logger.py          # Konfigurasi logging
│
├── main.py                # Aplikasi utama (CLI)
└── README.md              # Dokumentasi proyek
```

---

## Penerapan Konsep OOP

### 1. Class & Object

- `User`, `Donatur`, `Relawan`
- `Bantuan`, `BantuanLogistik`, `BantuanDana`
- `Donasi`

### 2. Enkapsulasi

- Seluruh atribut penting menggunakan **private attribute (`__`)**
- Akses data melalui **getter & setter**
- Validasi data (contoh: stok tidak boleh negatif)

### 3. Inheritance

- `Donatur` dan `Relawan` mewarisi `User`
- `BantuanLogistik` dan `BantuanDana` mewarisi `Bantuan`
- Menggunakan `super()` untuk konstruktor induk

### 4. Polymorphism

- Method `get_role()` dioverride pada class turunan
- Method `info()` dioverride sesuai jenis bantuan

---

## Penerapan Prinsip SOLID

- **SRP (Single Responsibility Principle)**
  Setiap class memiliki satu tanggung jawab utama

- **OCP (Open/Closed Principle)**
  Class dapat diperluas tanpa mengubah kode existing

- **DIP (Dependency Inversion Principle)**
  Service bergantung pada abstraksi (`BaseRepository`), bukan implementasi konkret

---

## Library & Fitur Pendukung

- `datetime` → mencatat waktu donasi
- `logging` → menggantikan `print()` untuk pencatatan aktivitas sistem

  - INFO: aktivitas normal
  - WARNING / ERROR: potensi masalah

---

## Cara Menjalankan Aplikasi

1. Pastikan Python versi **3+** terinstall
2. Masuk ke folder proyek
3. Jalankan perintah di:

```bash
python main.py
```

Aplikasi akan menampilkan simulasi proses donasi melalui CLI.

---

## Contoh Output

```
INFO - Donasi berhasil ditambahkan
Donasi oleh zhico | Jumlah: 10 | Waktu: 2025-02-11 10:30:22
Logistik: 10 unit
```

---

## Refleksi & Pengembangan Lanjutan

- Aplikasi ini dapat dikembangkan dengan:

  - Menu CLI interaktif
  - Penyimpanan database
  - Fitur distribusi bantuan ke korban
  - Laporan donasi

---

## nama anggota kelompok

- Nama : Erfyan Saputra------------------[2411102441090]
  zhico saputra--------------------------[2411102441108]
  krisna ahmad jaya----------------------[2411102441120]
  Angelina Zakia Putri Dianita-----------[2411102441014]
  Dana amalia----------------------------[2411102441041]
  Mozha Olifvia Rushaniar----------------[2411102441248]
  Nayla dwi yuniar sopyan----------------[2411102441025]
- Proyek: UAS Pemrograman Berorientasi Objek
- Tema : Sistem Donasi Bantuan Bencana

---
