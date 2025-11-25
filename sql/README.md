# Folder sql

## Deskripsi
Folder ini berisi file SQL yang digunakan untuk membuat struktur database dan menjalankan berbagai query analitik untuk sistem portfolio pinjaman kendaraan TAFS.

## File dalam Folder
- `tafs_loan.sql` - File SQL lengkap yang berisi DDL (Data Definition Language) untuk pembuatan tabel dan DML (Data Manipulation Language) untuk query analitik

## Struktur Database

### 1. Tabel dealers
Menyimpan informasi dealer Toyota yang bekerjasama.

**Kolom:**
- dealer_id (PRIMARY KEY)
- dealer_code
- dealer_name
- city
- province
- contact_person
- phone_number

### 2. Tabel customers
Menyimpan data nasabah yang mengajukan pembiayaan.

**Kolom:**
- customer_id (PRIMARY KEY)
- full_name
- nik (UNIQUE)
- date_of_birth
- address
- phone_number
- email
- risk_score

### 3. Tabel vehicles
Menyimpan informasi kendaraan yang dibiayai.

**Kolom:**
- vehicle_id (PRIMARY KEY)
- brand
- model
- year
- price
- vehicle_type

### 4. Tabel loans
Menyimpan data pinjaman yang diberikan kepada nasabah.

**Kolom:**
- loan_id (PRIMARY KEY)
- customer_id (FOREIGN KEY → customers)
- vehicle_id (FOREIGN KEY → vehicles)
- dealer_id (FOREIGN KEY → dealers)
- loan_amount
- down_payment
- interest_rate
- loan_term_months
- monthly_payment
- loan_date
- status

### 5. Tabel payments
Menyimpan riwayat pembayaran cicilan.

**Kolom:**
- payment_id (PRIMARY KEY)
- loan_id (FOREIGN KEY → loans)
- payment_date
- due_date
- amount_due
- amount_paid
- payment_status
- days_overdue

## Query Analitik yang Tersedia

### 1. NPL Ratio Analysis
Menghitung persentase customer dengan pembayaran bermasalah (Non-Performing Loan).

**Output:**
- Total loans
- NPL count
- NPL ratio percentage

### 2. Top 10 High Risk Customers
Mengidentifikasi customer dengan risiko kredit tertinggi berdasarkan payment behavior.

**Kriteria:**
- Days overdue
- Number of late payments
- Risk score
- Outstanding amount

### 3. Dealer Performance Analysis
Menganalisis produktivitas dan kualitas pinjaman dari setiap dealer.

**Metrik:**
- Total loans disbursed
- Total loan amount
- Average loan size
- Default rate per dealer
- Collection rate

### 4. Monthly Payment Trend
Melihat trend pembayaran bulanan untuk monitoring collection performance.

**Metrik:**
- Total payments per month
- Average payment amount
- Payment success rate
- Comparison month-over-month

### 5. Customer Segmentation
Mengelompokkan customer berdasarkan payment behavior untuk strategi collection yang lebih efektif.

**Segmen:**
- Good customers (selalu bayar tepat waktu)
- Medium risk (kadang telat tapi tidak lebih dari 30 hari)
- High risk (sering telat lebih dari 30 hari)
- Default (telat lebih dari 90 hari)

### 6. Loan Portfolio Overview
Dashboard view untuk melihat gambaran umum portfolio pinjaman.

**Metrik:**
- Total outstanding loans
- Average interest rate
- Loan distribution by vehicle type
- Loan distribution by term length

### 7. Vehicle Type Performance
Menganalisis kendaraan mana yang memiliki payment performance terbaik.

**Metrik:**
- Default rate by vehicle type
- Average loan amount by vehicle type
- Popularity by vehicle model

### 8. Collection Effectiveness
Mengukur efektivitas collection berdasarkan aging buckets.

**Aging Buckets:**
- Current (0 days)
- 1-30 days overdue
- 31-60 days overdue
- 61-90 days overdue
- 90+ days overdue

## Cara Penggunaan

### Setup Database
1. Buka DBeaver atau psql
2. Connect ke PostgreSQL server
3. Buat database baru:
```sql
CREATE DATABASE tafs_loan_db;
```
4. Connect ke database yang baru dibuat
5. Execute file tafs_loan.sql untuk membuat struktur tabel

### Menjalankan Query Analitik
1. Pastikan data sudah diimport ke semua tabel
2. Buka file tafs_loan.sql
3. Copy query yang ingin dijalankan
4. Paste di query editor DBeaver
5. Execute query untuk melihat hasil analisis

### Menggunakan Query Results
- Export hasil query ke CSV untuk reporting
- Visualisasi data menggunakan tools BI (Tableau, Power BI)
- Gunakan hasil analisis untuk decision making

## Best Practices

### Query Performance
- Pastikan index sudah dibuat pada kolom yang sering digunakan untuk JOIN atau WHERE clause
- Gunakan EXPLAIN ANALYZE untuk mengecek query performance
- Hindari SELECT * jika tidak semua kolom dibutuhkan

### Data Maintenance
- Jalankan VACUUM dan ANALYZE secara periodik
- Monitor table size dan index size
- Archive data lama jika tidak diperlukan

### Security
- Gunakan role-based access control
- Jangan hardcode credentials di dalam script
- Enable SSL untuk koneksi database

## Contoh Output Query

### NPL Ratio
```
total_loans | npl_count | npl_ratio
-----------+-----------+-----------
    1000   |    120    |   12.00%
```

### Top High Risk Customers
```
customer_name      | total_overdue_days | npl_count | risk_level
------------------+--------------------+-----------+------------
John Doe          |        245         |     8     |   CRITICAL
Jane Smith        |        189         |     6     |   HIGH
...
```

## Catatan Penting
- Backup database sebelum menjalankan query yang mengubah data
- Test query di development environment terlebih dahulu
- Monitor query performance untuk query yang berjalan lama
- Dokumentasikan setiap perubahan pada query untuk keperluan audit