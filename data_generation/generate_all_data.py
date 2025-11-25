from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta
import uuid

fake = Faker('id_ID')

print("="*60)
print("TAFS LOAN DATA GENERATOR")
print("="*60)

# 1. GENERATE DEALERS (50 dealers)
print("\n Generating 50 dealers...")

def generate_dealers(n=50):
    dealers = []
    cities = ['Jakarta', 'Bandung', 'Surabaya', 'Medan', 'Semarang', 
              'Makassar', 'Palembang', 'Tangerang', 'Depok', 'Bekasi']
    
    for i in range(n):
        city = random.choice(cities)
        dealer = {
            'dealer_id': i + 1,
            'dealer_name': f'Toyota {city} {random.choice(["Pusat", "Utara", "Selatan", "Barat", "Timur"])}',
            'dealer_city': city,
            'dealer_address': fake.address(),
            'dealer_phone': fake.phone_number()
        }
        dealers.append(dealer)
    
    return pd.DataFrame(dealers)

df_dealers = generate_dealers(50)
df_dealers.to_csv('dealers.csv', index=False)
print(f" dealers.csv created! ({len(df_dealers)} rows)")

# 2. GENERATE CUSTOMERS (1000 customers)
print("\n👥 Generating 1000 customers...")

def generate_customers(n=1000):
    customers = []
    
    for i in range(n):
        tanggal_lahir = fake.date_of_birth(minimum_age=21, maximum_age=65)
        umur = (datetime.now().date() - tanggal_lahir).days // 365
        
        customer = {
            'customer_id': str(uuid.uuid4()),
            'nama': fake.name(),
            'tanggal_lahir': tanggal_lahir,
            'umur': umur,
            'jenis_kelamin': random.choice(['Laki-laki', 'Perempuan']),
            'alamat': fake.address(),
            'kota': fake.city(),
            'telepon': fake.phone_number(),
            'email': fake.email(),
            'pekerjaan': fake.job(),
            'gaji_per_bulan': fake.random_int(min=3000000, max=20000000)
        }
        customers.append(customer)
    
    return pd.DataFrame(customers)

df_customers = generate_customers(1000)
df_customers.to_csv('customers.csv', index=False)
print(f" customers.csv created! ({len(df_customers)} rows)")

# 3. GENERATE VEHICLES (1000 vehicles)
print("\n Generating 1000 vehicles...")

MOBIL_TOYOTA = {
    'Avanza': 200000000,
    'Innova': 350000000,
    'Fortuner': 500000000,
    'Alphard': 800000000,
    'Yaris': 250000000,
    'Camry': 600000000,
    'Corolla': 450000000,
    'Rush': 280000000,
    'Voxy': 400000000,
    'Sienta': 300000000
}

WARNA = ['Putih', 'Hitam', 'Silver', 'Merah', 'Abu-abu', 'Biru']

def generate_vehicles(df_customers):
    vehicles = []
    
    for idx, customer in df_customers.iterrows():
        tipe = random.choice(list(MOBIL_TOYOTA.keys()))
        harga = MOBIL_TOYOTA[tipe]
        
        vehicle = {
            'vehicle_id': idx + 1,
            'customer_id': customer['customer_id'],
            'tipe_mobil': tipe,
            'tahun_beli': fake.random_int(min=2020, max=2024),
            'harga_mobil': harga,
            'plat_nomor': f"B {fake.random_int(min=1000, max=9999)} {fake.random_uppercase_letter()}{fake.random_uppercase_letter()}{fake.random_uppercase_letter()}",
            'warna': random.choice(WARNA)
        }
        vehicles.append(vehicle)
    
    return pd.DataFrame(vehicles)

df_vehicles = generate_vehicles(df_customers)
df_vehicles.to_csv('vehicles.csv', index=False)
print(f" vehicles.csv created! ({len(df_vehicles)} rows)")

# 4. GENERATE LOANS (1000 loans)
print("\n Generating 1000 loans...")

STATUS_BAYAR = ['lancar', 'telat_1-7_hari', 'telat_8-30_hari', 'telat_>30_hari']

def generate_loans(df_customers, df_vehicles, df_dealers):
    loans = []
    
    for idx, vehicle in df_vehicles.iterrows():
        customer = df_customers[df_customers['customer_id'] == vehicle['customer_id']].iloc[0]
        dealer_id = random.randint(1, len(df_dealers))
        
        harga_mobil = vehicle['harga_mobil']
        dp = harga_mobil * random.uniform(0.2, 0.3)  # DP 20-30%
        pokok_pinjaman = harga_mobil - dp
        tenor_bulan = random.choice([24, 36, 48, 60])
        cicilan_per_bulan = pokok_pinjaman / tenor_bulan
        sisa_tenor = random.randint(1, tenor_bulan)
        
        # Status bayar weighted (70% lancar, 15% telat dikit, 10% telat sedang, 5% telat parah)
        status = random.choices(STATUS_BAYAR, weights=[70, 15, 10, 5])[0]
        
        tanggal_kontrak = fake.date_between(start_date='-3y', end_date='today')
        
        loan = {
            'loan_id': idx + 1,
            'customer_id': vehicle['customer_id'],
            'vehicle_id': vehicle['vehicle_id'],
            'dealer_id': dealer_id,
            'tanggal_kontrak': tanggal_kontrak,
            'harga_mobil': harga_mobil,
            'dp': dp,
            'pokok_pinjaman': pokok_pinjaman,
            'tenor_bulan': tenor_bulan,
            'cicilan_per_bulan': cicilan_per_bulan,
            'sisa_tenor': sisa_tenor,
            'status_bayar': status
        }
        loans.append(loan)
    
    return pd.DataFrame(loans)

df_loans = generate_loans(df_customers, df_vehicles, df_dealers)
df_loans.to_csv('loans.csv', index=False)
print(f" loans.csv created! ({len(df_loans)} rows)")


# 5. GENERATE PAYMENTS (5000-10000 payments)
print("\n Generating payment history...")

def generate_payments(df_loans):
    payments = []
    payment_id = 1
    
    for idx, loan in df_loans.iterrows():
        tenor_sudah_bayar = loan['tenor_bulan'] - loan['sisa_tenor']
        tanggal_kontrak = pd.to_datetime(loan['tanggal_kontrak'])
        
        for tenor_ke in range(1, tenor_sudah_bayar + 1):
            # Tanggal jatuh tempo (tiap bulan dari tanggal kontrak)
            tanggal_jatuh_tempo = tanggal_kontrak + timedelta(days=30 * tenor_ke)
            
            # Generate keterlambatan berdasarkan status
            if loan['status_bayar'] == 'lancar':
                keterlambatan = random.choices([0, 1, 2], weights=[90, 8, 2])[0]
            elif loan['status_bayar'] == 'telat_1-7_hari':
                keterlambatan = random.randint(0, 7)
            elif loan['status_bayar'] == 'telat_8-30_hari':
                keterlambatan = random.randint(8, 30)
            else:  # telat_>30_hari
                keterlambatan = random.randint(31, 90)
            
            tanggal_bayar = tanggal_jatuh_tempo + timedelta(days=keterlambatan)
            
            # Hitung denda (misal: Rp 50,000 per hari)
            denda = keterlambatan * 50000 if keterlambatan > 0 else 0
            
            jumlah_bayar = loan['cicilan_per_bulan'] + denda
            
            status = 'lunas' if keterlambatan <= 3 else 'terlambat'
            
            payment = {
                'payment_id': payment_id,
                'loan_id': loan['loan_id'],
                'tanggal_bayar': tanggal_bayar.date(),
                'jumlah_bayar': jumlah_bayar,
                'tenor_ke': tenor_ke,
                'status': status,
                'keterlambatan_hari': keterlambatan,
                'denda': denda
            }
            payments.append(payment)
            payment_id += 1
    
    return pd.DataFrame(payments)

df_payments = generate_payments(df_loans)
df_payments.to_csv('payments.csv', index=False)
print(f" payments.csv created! ({len(df_payments)} rows)")

