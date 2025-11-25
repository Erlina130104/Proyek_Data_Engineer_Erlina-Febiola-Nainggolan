# TAFS Vehicle Loan Portfolio Analytics System

Sistem analitik untuk monitoring portfolio pinjaman kendaraan dengan fokus pada analisis kredit bermasalah (NPL) dan manajemen risiko.

## Deskripsi Project

Project ini adalah simulasi sistem analitik yang biasa dipakai perusahaan financing untuk memantau portfolio pinjaman kendaraan mereka. Sistemnya bisa tracking customer mana yang bayar lancar, mana yang telat, sampai analisis dealer mana yang paling produktif.

**Kenapa bikin project ini?**
- Pengen belajar database design yang real-world use case
- Tertarik sama domain automotive financing
- Latihan skill SQL dan data analytics
- Memahami bagaimana perusahaan financing manage risk

## Fitur Utama

### 1. Database Management
- 5 tabel yang saling terhubung (customers, vehicles, loans, payments, dealers)
- Relasi antar tabel pakai foreign key
- Validation rules untuk data integrity
- Handle 10,000+ records dengan performa query cepat

### 2. Data Generation
- Generate data realistis pakai Python & Faker
- Business logic untuk hitung DP, risk score, payment status
- Export/import data lewat CSV

### 3. Analytics & Reporting
- NPL ratio calculation
- Customer risk segmentation
- Dealer performance analysis
- Payment trend monitoring

## Tech Stack

- **Database:** PostgreSQL
- **Programming:** Python 3.x
- **Libraries:** Pandas, Faker, psycopg2
- **Tools:** DBeaver, Git

## Database Schema

```
customers
├── customer_id (PK)
├── name
├── age
├── phone
├── address
└── risk_score

vehicles
├── vehicle_id (PK)
├── brand
├── model
├── year
└── price

loans
├── loan_id (PK)
├── customer_id (FK)
├── vehicle_id (FK)
├── dealer_id (FK)
├── loan_amount
├── down_payment
├── interest_rate
├── loan_term
└── loan_date

payments
├── payment_id (PK)
├── loan_id (FK)
├── payment_date
├── amount
└── status

dealers
├── dealer_id (PK)
├── dealer_name
├── location
└── phone
```

## Cara Install & Setup

### Prerequisites
- PostgreSQL (versi 12 atau lebih baru)
- Python 3.8+
- DBeaver atau PostgreSQL client lainnya

### Step 1: Clone Repository
```bash
git clone https://github.com/Erlina130104/tafs-analytics.git
cd tafs-analytics
```

### Step 2: Setup Database
```bash
# Masuk ke PostgreSQL
psql -U postgres

# Buat database baru
CREATE DATABASE tafs_db;

# Keluar dari psql
\q
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup Environment
```bash
# Copy file .env.example jadi .env
cp .env.example .env

# Edit .env, isi dengan config database kamu
DB_HOST=localhost
DB_PORT=5432
DB_NAME=tafs_db
DB_USER=postgres
DB_PASSWORD=your_password
```

### Step 5: Jalankan Script
```bash
# Buat tabel-tabel di database
python scripts/create_tables.sql

# Generate data dummy
python scripts/generate_data.py

# Import data ke database
python scripts/import_data.py
```

## Cara Pakai

### Generate Data Baru
```bash
python scripts/generate_data.py --records 10000
```

### Run Analytics Query
Buka DBeaver, connect ke database `tafs_db`, terus jalankan query yang ada di folder `sql/analytics/`

Contoh query yang tersedia:
- `npl_ratio.sql` - Hitung NPL ratio
- `top_risk_customers.sql` - Customer paling berisiko
- `dealer_performance.sql` - Performa masing-masing dealer
- `payment_trends.sql` - Trend pembayaran bulanan

### Lihat Sample Output
```bash
python scripts/run_analytics.py
```

## Contoh Analytics

### NPL Ratio Calculation
```sql
SELECT 
    COUNT(CASE WHEN p.status = 'overdue' THEN 1 END) * 100.0 / COUNT(*) as npl_ratio
FROM payments p
JOIN loans l ON p.loan_id = l.loan_id
WHERE p.payment_date >= CURRENT_DATE - INTERVAL '30 days';
```

### Top 10 Risk Customers
```sql
SELECT 
    c.customer_id,
    c.name,
    c.risk_score,
    COUNT(p.payment_id) as total_payments,
    COUNT(CASE WHEN p.status = 'overdue' THEN 1 END) as overdue_count
FROM customers c
JOIN loans l ON c.customer_id = l.customer_id
JOIN payments p ON l.loan_id = p.loan_id
GROUP BY c.customer_id, c.name, c.risk_score
ORDER BY c.risk_score DESC, overdue_count DESC
LIMIT 10;
```

## Struktur Folder

```
tafs-analytics/
│
├── data/
│   ├── raw/                 # Data CSV hasil generate
│   └── processed/           # Data yang udah di-clean
│
├── sql/
│   ├── schema/              # Script create tables
│   └── analytics/           # Query untuk analisis
│
├── scripts/
│   ├── generate_data.py     # Generate data dummy
│   ├── import_data.py       # Import data ke database
│   └── run_analytics.py     # Jalankan query analytics
│
├── docs/
│   └── business_rules.md    # Dokumentasi business logic
│
├── .env.example             # Template environment variables
├── requirements.txt         # Python dependencies
└── README.md               # File ini
```

## Yang Dipelajari dari Project Ini

### Database Design
- Cara bikin ERD (Entity Relationship Diagram)
- Normalisasi database sampai 3NF
- Implementasi foreign key dan constraints
- Index optimization untuk performa query

### SQL Skills
- Complex JOIN (INNER, LEFT, RIGHT)
- Aggregate functions dan GROUP BY
- Subquery dan CTE (Common Table Expression)
- Window functions untuk ranking

### Data Processing
- ETL pipeline dari scratch
- Data validation dan cleaning
- Handle missing values
- Business logic implementation

### Business Understanding
- Automotive financing flow
- NPL calculation methodology
- Risk scoring model
- Collection management

## Future Improvements

Beberapa hal yang pengen ditambahkan ke depannya:
- [ ] Dashboard visualisasi pakai Streamlit
- [ ] API endpoint buat akses data
- [ ] Automated testing
- [ ] Data warehouse schema (star schema)
- [ ] Machine learning model untuk predict NPL
- [ ] Integration dengan payment gateway simulation

## Notes

- Data yang dipakai di project ini adalah data dummy yang di-generate otomatis
- Business rules disesuaikan dengan praktik umum di industri automotive financing
- Angka-angka seperti interest rate dan loan term mengikuti standar market
- Project ini purely untuk learning purpose

## Author

**Erlina Febiola Nainggolan**
- Email: erlinanainggolan130104@gmail.com
- GitHub: [@Erlina130104](https://github.com/Erlina130104)

## License

Project ini bebas dipakai untuk keperluan learning. Kalau mau pakai atau modify, silakan fork repository ini.

---

**Last Updated:** November 2025