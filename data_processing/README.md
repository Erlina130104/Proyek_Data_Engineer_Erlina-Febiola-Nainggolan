# Folder data_processing

## Deskripsi
Folder ini berisi script untuk melakukan processing dan cleaning data. Script ini digunakan untuk memperbaiki atau mengupdate data yang sudah ada di database atau dalam file CSV.

## File dalam Folder
- `fix_loan.py` - Script untuk memperbaiki data pinjaman yang tidak konsisten atau tidak sesuai dengan business rules

## Tujuan Processing

### Data Cleaning
- Memperbaiki data yang tidak konsisten
- Menghapus duplikasi data
- Mengisi missing values dengan nilai yang sesuai

### Data Validation
- Memastikan semua foreign key valid
- Memastikan nilai numerik berada dalam range yang wajar
- Memastikan format data sesuai dengan spesifikasi

### Business Rules Implementation
- Menghitung ulang monthly payment jika ada perubahan loan amount atau interest rate
- Memastikan down payment minimal 20% dari harga kendaraan
- Memastikan loan term berada dalam range 12-60 bulan

## Cara Penggunaan

### Prasyarat
Pastikan Anda sudah menginstall library yang dibutuhkan:
```bash
pip install pandas numpy
```

### Menjalankan Script
```bash
python fix_loan.py
```

## Proses yang Dilakukan fix_loan.py

### 1. Load Data
- Membaca file loans.csv dari folder data_mentah_hasil_generate
- Membaca data referensi dari file lain jika dibutuhkan (customers, vehicles)

### 2. Validasi Data
- Cek apakah loan_amount valid (harus positif)
- Cek apakah down_payment berada dalam range 20-30% dari vehicle price
- Cek apakah interest_rate berada dalam range 8-15%
- Cek apakah monthly_payment dihitung dengan benar

### 3. Perbaikan Data
- Menghitung ulang monthly_payment menggunakan formula yang benar
- Memperbaiki loan_amount yang tidak sesuai
- Update status pinjaman berdasarkan payment history

### 4. Output
- Menyimpan hasil perbaikan ke file baru atau mengupdate file yang sudah ada
- Generate log file yang berisi informasi tentang data yang diperbaiki

## Formula Perhitungan

### Monthly Payment
```
monthly_payment = (loan_amount * (interest_rate / 12)) / (1 - (1 + (interest_rate / 12)) ^ -loan_term_months)
```

### Down Payment Validation
```
down_payment >= vehicle_price * 0.20
down_payment <= vehicle_price * 0.30
```

## Output
Script akan menghasilkan:
- File CSV yang sudah diperbaiki
- Log file berisi detail perbaikan yang dilakukan
- Summary report tentang jumlah record yang diperbaiki

## Contoh Log Output
```
=== Data Processing Log ===
Date: 2024-11-25 16:45:30

Total records processed: 1000
Records with errors: 45
Records fixed: 45

Error Details:
- Invalid monthly_payment calculation: 30 records
- Down payment below minimum: 10 records
- Interest rate out of range: 5 records

All errors have been fixed successfully.
Processing completed in 2.3 seconds.
```

## Catatan
- Backup data sebelum menjalankan script untuk menghindari kehilangan data
- Review log file setelah processing selesai
- Jika ada perubahan besar, lakukan validasi manual terhadap sample data
- Script ini dapat dimodifikasi sesuai kebutuhan validasi tambahan