# Todo List Application

## 1. Tujuan Aplikasi
Aplikasi Todo List ini dibuat untuk membantu pengguna dalam mengelola daftar tugas sehari-hari dengan fitur kategori, penyimpanan data secara lokal menggunakan SQLite, serta tampilan web yang interaktif dan mudah digunakan.

## 2. Tech Stack yang Digunakan
- Bahasa Pemrograman: Python 3
- Framework Web: Flask
- Database: SQLite
- Template Engine: Jinja2 (bawaan Flask)
- Editor: Nano/Vim (opsional)

## 3. Fitur-fitur Aplikasi

### Functional Requirements
- Menambah tugas baru dengan kategori (misal: Pribadi, Umum).
- Menampilkan daftar tugas yang tersimpan.
- Menyimpan data tugas secara persist di database SQLite.
- Memiliki kolom tanggal pembuatan tugas dan tanggal penyelesaian.
- Menghapus tugas yang sudah selesai (opsional fitur tambahan).

### Non-Functional Requirements
- Aplikasi berjalan secara lokal di sistem operasi Debian (atau lainnya yang mendukung Python).
- Web server berjalan menggunakan Flask dengan performa ringan.
- User interface sederhana dan mudah digunakan.
- Data tersimpan secara lokal tanpa perlu koneksi internet.

## 4. Cara Instalasi dan Menjalankan Aplikasi

### Prasyarat
- Python 3 sudah terinstall di sistem
- Pip sudah terinstall
- Virtual environment (opsional tapi disarankan)

### Langkah Instalasi

1. Clone atau download repository project ke komputer kamu.

2. Masuk ke folder project:

```bash
cd todo-project
