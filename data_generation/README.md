# Folder data_generation

## Deskripsi
Folder ini berisi script untuk generate data realistis yang digunakan dalam sistem analitik portfolio pinjaman kendaraan TAFS. Script ini menghasilkan data customer, dealer, kendaraan, pinjaman, dan pembayaran secara otomatis.

## File dalam Folder
- `generate_all_data.py` - Script utama untuk generate seluruh data yang dibutuhkan sistem

## Cara Penggunaan

### Prasyarat
Pastikan Anda sudah menginstall library yang dibutuhkan:
```bash
pip install pandas faker
```

### Menjalankan Script
```bash
python generate_all_data.py
```

Script akan menghasilkan 5 file CSV yang akan disimpan di folder `data_mentah_hasil_generate`:
- customers.csv (data nasabah)
- dealers.csv (data dealer Toyota)
- vehicles.csv (data kendaraan yang dibiayai)
- loans.csv (data pinjaman)
- payments.csv (riwayat pembayaran)

## Detail Proses Generation

### 1. Data Customer
- Generate informasi nasabah dengan nama lengkap, NIK, tanggal lahir, alamat, nomor telepon
- Validasi umur minimal 21 tahun
- Risk score dihitung berdasarkan profil customer

### 2. Data Dealer
- Generate 50 dealer Toyota dengan lokasi berbeda di Indonesia
- Setiap dealer memiliki kode unik, nama, dan informasi kontak

### 3. Data Vehicle
- Generate berbagai model Toyota (Avanza, Fortuner, Innova, dll)
- Harga kendaraan sesuai range pasar
- Tahun produksi antara 2020-2024

### 4. Data Loan
- Nominal pinjaman dihitung otomatis berdasarkan harga kendaraan
- Down Payment (DP) 20-30% dari harga kendaraan
- Tenor pinjaman 12-60 bulan
- Interest rate 8-15% per tahun
- Status pinjaman: active, completed, default

### 5. Data Payment
- Generate riwayat pembayaran bulanan untuk setiap pinjaman
- Status pembayaran: current, overdue (telat 1-90 hari), default (telat lebih dari 90 hari)
- Amount paid bervariasi sesuai dengan status pembayaran

## Output
Semua file CSV yang dihasilkan siap untuk diimport ke database PostgreSQL untuk keperluan analisis lebih lanjut.

## Catatan
- Total data yang dihasilkan: 10,000+ records
- Data yang dihasilkan sudah melalui validasi business rules
- Format data sudah disesuaikan dengan struktur tabel di database