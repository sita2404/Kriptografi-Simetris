
# SecureCRUD
### Implementasi Kriptografi Simetris Stream XOR pada Database MySQL

## 1. Deskripsi Proyek

SecureCRUD merupakan aplikasi web sederhana berbasis Python dan Flask
yang mengimplementasikan kriptografi simetris menggunakan algoritma
Stream XOR untuk mengamankan data mahasiswa yang disimpan dalam
database MySQL.

Aplikasi ini menyediakan fitur CRUD (Create, Read, Update, Delete)
dengan proses enkripsi sebelum data disimpan dan dekripsi ketika
data ditampilkan.

## 2. Teknologi yang Digunakan

- Python
- Flask
- MySQL
- XAMPP
- MySQL Connector
- HTML
- CSS
- Bootstrap 5
- SHA-256 dan HMAC-SHA256

## 3. Fitur Aplikasi

- Create: Menambahkan data mahasiswa.
- Read: Menampilkan data mahasiswa.
- Update: Memperbarui data mahasiswa.
- Delete: Menghapus data mahasiswa.
- Encrypt: Mengenkripsi data menggunakan Stream XOR.
- Decrypt: Mengembalikan ciphertext menjadi plaintext.
- Integrity Verification: Memeriksa integritas data menggunakan HMAC.

## 4. Konsep Kriptografi

Aplikasi menggunakan operasi XOR untuk proses enkripsi dan dekripsi.

Rumus enkripsi:

C = P XOR K

Rumus dekripsi:

P = C XOR K

Keterangan:
- P = Plaintext
- K = Keystream
- C = Ciphertext

Keystream dibangkitkan menggunakan HMAC-SHA256
dengan secret key, nonce, dan counter.

## 5. Struktur Database

Nama database: securecrud_db

Nama tabel: mahasiswa

Kolom:
- id
- nonce
- nama_ciphertext
- nim_ciphertext
- email_ciphertext
- auth_tag
- created_at
- updated_at

## 6. Instalasi dan Konfigurasi

### Persyaratan
- Python 3
- XAMPP
- MySQL
- Git

### Langkah instalasi

1. Clone repository:

   git clone URL_REPOSITORY

2. Masuk ke folder proyek:

   cd SecureCRUD

3. Buat virtual environment:

   python -m venv venv

4. Aktifkan virtual environment:

   Windows Git Bash:
   source venv/Scripts/activate

   Windows CMD:
   venv\Scripts\activate.bat

5. Instal dependensi:

   pip install -r requirements.txt

6. Buat database melalui phpMyAdmin.

7. Import file database/securecrud.sql.

8. Salin .env.example menjadi .env.

9. Isi SECRET_KEY dan FLASK_SECRET_KEY
   menggunakan kunci acak yang berbeda.

10. Sesuaikan konfigurasi MySQL pada .env.

## 7. Menjalankan Aplikasi

Pastikan MySQL XAMPP sudah berjalan.

Jalankan:

python main.py

Buka browser:

http://127.0.0.1:5000

## 8. Pengujian

Pengujian dilakukan terhadap:

- Enkripsi dan dekripsi.
- Operasi CRUD.
- Penggunaan nonce.
- Verifikasi integritas ciphertext.
- Pengujian kunci berbeda.
- Pemeriksaan ciphertext pada MySQL.

## 9. Database

Dump database tersedia pada:

database/securecrud.sql

## 10. Catatan Keamanan

Proyek ini dibuat untuk tujuan pembelajaran implementasi
kriptografi Stream XOR.

Implementasi ini bukan pengganti algoritma enkripsi
terautentikasi standar untuk penggunaan produksi.

