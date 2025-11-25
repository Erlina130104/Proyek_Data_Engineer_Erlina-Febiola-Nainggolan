# Folder simulation

## Deskripsi
Folder ini berisi script untuk simulasi event streaming menggunakan konsep Apache Kafka. Simulasi ini menunjukkan bagaimana sistem payment processing real-time bekerja di industri automotive financing.

## File dalam Folder

### 1. kafka_payment_simulation.py
Script Python untuk simulasi event streaming payment processing.

**Fungsi Utama:**
- Generate payment events secara random
- Simulate event streaming dengan interval waktu tertentu
- Process payment events secara parallel
- Write events ke file CSV untuk tracking

### 2. kafka_payment_events.csv
File CSV yang berisi log dari payment events yang telah diproses.

**Kolom:**
- event_id: ID unik event
- event_timestamp: Waktu event terjadi
- loan_id: ID pinjaman terkait
- customer_id: ID nasabah
- payment_amount: Jumlah pembayaran
- payment_method: Metode pembayaran (transfer, e-wallet, dll)
- event_status: Status event (success, failed, pending)
- processed_by: Service yang memproses event

## Konsep Event Streaming

### Arsitektur Real-time Processing
Dalam sistem automotive financing yang sesungguhnya, ketika customer melakukan pembayaran, event tersebut akan diproses secara parallel oleh berbagai service:

1. **Accounting Service**
   - Update saldo pinjaman
   - Catat transaksi ke general ledger
   - Generate receipt

2. **Risk Analysis Service**
   - Update risk score customer
   - Evaluasi payment behavior
   - Trigger alert jika ada anomali

3. **Notification Service**
   - Kirim notifikasi pembayaran berhasil ke customer
   - Kirim reminder untuk pembayaran berikutnya
   - Update dashboard customer

4. **Analytics Service**
   - Update metrik NPL ratio
   - Calculate collection rate
   - Generate daily report

## Cara Penggunaan

### Prasyarat
Pastikan Anda sudah menginstall library yang dibutuhkan:
```bash
pip install pandas
```

### Menjalankan Simulasi
```bash
python kafka_payment_simulation.py
```

Parameter yang dapat disesuaikan dalam script:
- `num_events`: Jumlah payment events yang akan digenerate
- `event_interval`: Interval waktu antar events (dalam detik)
- `failure_rate`: Persentase kemungkinan payment gagal

## Detail Simulasi

### 1. Event Generation
- Generate random payment events dengan data realistis
- Setiap event memiliki loan_id yang valid
- Payment amount bervariasi sesuai dengan monthly payment

### 2. Event Processing
- Simulate processing time untuk setiap service
- Random failure untuk menunjukkan error handling
- Parallel processing dengan multi-threading concept

### 3. Event Logging
- Setiap event dicatat ke file CSV
- Timestamp akurat untuk tracking
- Status event (success/failed) untuk monitoring

### 4. Event Monitoring
- Print summary statistics setiap N events
- Calculate success rate
- Show average processing time

## Output

### Console Output
```
[2024-11-25 16:30:15] Processing Event #1
  Loan ID: L00123
  Amount: Rp 5,000,000
  Status: SUCCESS
  Processing Time: 1.2s

[2024-11-25 16:30:17] Processing Event #2
  Loan ID: L00456
  Amount: Rp 3,500,000
  Status: FAILED - Payment gateway timeout
  Processing Time: 2.5s

=== Summary (100 events) ===
Success Rate: 95%
Average Processing Time: 1.5s
```

### CSV Output
File `kafka_payment_events.csv` berisi log lengkap dari semua events yang telah diproses.

## Perbedaan dengan Implementasi Real Kafka

### Simulasi ini:
- Menggunakan Python standard library
- Single machine processing
- File-based event logging

### Implementasi real dengan Apache Kafka:
- Distributed message broker
- Horizontal scalability
- Event persistence dan replay capability
- Consumer groups untuk parallel processing
- Fault tolerance dan high availability

## Catatan
- Simulasi ini dibuat untuk keperluan pembelajaran dan portfolio
- Dalam implementasi production, perlu menggunakan message broker yang sesungguhnya seperti Apache Kafka atau RabbitMQ
- Event processing dalam simulasi ini adalah synchronous, sedangkan dalam sistem real harus asynchronous