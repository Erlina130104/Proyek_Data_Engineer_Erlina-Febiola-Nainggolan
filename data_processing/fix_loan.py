import pandas as pd
import random
from datetime import timedelta

print("Fixing loans.csv...")

# Baca file yang udah ada
df_customers = pd.read_csv('customers.csv')
df_vehicles = pd.read_csv('vehicles.csv')

# Status bayar
STATUS_BAYAR = ['lancar', 'telat_1-7_hari', 'telat_8-30_hari', 'telat_>30_hari']

# Generate loans BARU
loans = []

for idx, vehicle in df_vehicles.iterrows():
    customer = df_customers[df_customers['customer_id'] == vehicle['customer_id']].iloc[0]
    
    # PENTING: dealer_id HARUS antara 1-50!
    dealer_id = random.randint(1, 50)  # ← FIX DI SINI!
    
    harga_mobil = vehicle['harga_mobil']
    dp = harga_mobil * random.uniform(0.2, 0.3)
    pokok_pinjaman = harga_mobil - dp
    tenor_bulan = random.choice([24, 36, 48, 60])
    cicilan_per_bulan = pokok_pinjaman / tenor_bulan
    sisa_tenor = random.randint(1, tenor_bulan)
    
    status = random.choices(STATUS_BAYAR, weights=[70, 15, 10, 5])[0]
    
    # Tanggal kontrak random dalam 3 tahun terakhir
    import datetime
    start_date = datetime.date.today() - datetime.timedelta(days=3*365)
    end_date = datetime.date.today()
    days_diff = (end_date - start_date).days
    random_days = random.randint(0, days_diff)
    tanggal_kontrak = start_date + datetime.timedelta(days=random_days)
    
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

df_loans = pd.DataFrame(loans)

# Save (overwrite file lama)
df_loans.to_csv('loans.csv', index=False)

print(f" loans.csv FIXED! ({len(df_loans)} rows)")
print(f" dealer_id range: {df_loans['dealer_id'].min()} - {df_loans['dealer_id'].max()}")
print(" Sekarang bisa di-import!")