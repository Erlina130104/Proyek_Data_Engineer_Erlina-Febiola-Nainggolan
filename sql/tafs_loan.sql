-- Cek jumlah data di semua tabel
SELECT 'dealers' AS table_name, COUNT(*) AS total_rows FROM dealers
UNION ALL
SELECT 'customers', COUNT(*) FROM customers
UNION ALL
SELECT 'vehicles', COUNT(*) FROM vehicles
UNION ALL
SELECT 'loans', COUNT(*) FROM loans
UNION ALL
SELECT 'payments', COUNT(*) FROM payments;

select 
	nama,
	umur,
	kota,
	pekerjaan,
	gaji_per_bulan
from customers 
limit 10;

select 
	status_bayar,
	COUNT(*) as jumlah,
	ROUND(COUNT(*) * 100.0 / sum(COUNT(*)) OVER(), 2) as persentase
from loans 
group by status_bayar 
order by jumlah desc;
 
select 
	c.nama,
	c.kota,
	l.status_bayar,
	l.sisa_tenor,
	l.cicilan_per_bulan,
	(l.sisa_tenor * l.cicilan_per_bulan) as total_sisa_hutang
from loans l
join customers c on l.customer_id = c.customer_id 
where l.status_bayar != 'lancar'
order by total_sisa_hutang desc
limit 10;

select 
	tipe_mobil,
	COUNT(*) as jumlah_terjual,
	AVG(harga_mobil) as rata_rata_harga
from vehicles 
group by tipe_mobil 
order by jumlah_terjual desc;

select
	d.dealer_name,
	d.dealer_city,
	COUNT(l.loan_id) as total_loans,
	SUM(l.harga_mobil) as total_sales,
	AVG(l.dp) as rata_rata_dp
from dealers d
left join loans l on d.dealer_id = l.dealer_id 
group by d.dealer_id, d.dealer_name, d.dealer_city 
order by total_loans desc
limit 10;

select 
	case 
		when c.umur < 30 then 'Muda (<30)'
		when c.umur between 30 and 45 then 'Dewasa (30-45)'
		else 'Senior (>45)'
	end as kategori_umur,
	l.status_bayar,
	COUNT(*) as jumlah
from loans l
join customers c on l.customer_id = c.customer_id
group by kategori_umur, l.status_bayar
order by kategori_umur, l.status_bayar;

select 
	TO_CHAR(DATE_TRUNC('month', tanggal_bayar), 'YYYY-MM') AS bulan,
	COUNT(*) as jumlah_pembayaran,
	SUM(jumlah_bayar) as total_collected,
	sum(denda) as total_denda
from payments 
group by bulan
order by bulan desc 
limit 13;

-- Rata-rata keterlambatan per status
	SELECT
	    CASE 
	        WHEN p.keterlambatan_hari = 0 THEN 'Lancar'
	        WHEN p.keterlambatan_hari BETWEEN 1 AND 7 THEN 'Telat 1-7 hari'
	        WHEN p.keterlambatan_hari BETWEEN 8 AND 30 THEN 'Telat 8-30 hari'
	        WHEN p.keterlambatan_hari > 30 THEN 'Telat >30 hari'
	    END AS kategori_keterlambatan,
	    COUNT(*) AS jumlah_pembayaran,
	    AVG(p.keterlambatan_hari) AS rata_rata_telat_hari,
	    MAX(p.keterlambatan_hari) AS telat_maksimal
	FROM payments p
	JOIN loans l ON p.loan_id = l.loan_id
	GROUP BY kategori_keterlambatan
	ORDER BY rata_rata_telat_hari DESC;
	 
-- Segmentasi customer: Good, Average, Bad
SELECT 
    c.customer_id,
    c.nama,
    l.status_bayar,
    COUNT(p.payment_id) AS total_payments,
    AVG(p.keterlambatan_hari) AS avg_late_days,
    CASE 
        WHEN l.status_bayar = 'lancar' AND AVG(p.keterlambatan_hari) <= 3 THEN 'Good Customer'
        WHEN l.status_bayar IN ('telat_1-7_hari', 'telat_8-30_hari') THEN 'Average Customer'
        ELSE 'Bad Customer'
    END AS customer_segment
FROM customers c
JOIN loans l ON c.customer_id = l.customer_id
LEFT JOIN payments p ON l.loan_id = p.loan_id
GROUP BY c.customer_id, c.nama, l.status_bayar
ORDER BY customer_segment, avg_late_days DESC;

-- Summary untuk Executive Dashboard
SELECT 
    (SELECT COUNT(*) FROM customers) AS total_customers,
    (SELECT COUNT(*) FROM loans) AS total_loans,
    (SELECT SUM(pokok_pinjaman) FROM loans) AS total_outstanding,
    (SELECT COUNT(*) FROM loans WHERE status_bayar = 'lancar') AS lancar,
    (SELECT COUNT(*) FROM loans WHERE status_bayar != 'lancar') AS bermasalah,
    ROUND(
        (SELECT COUNT(*) FROM loans WHERE status_bayar != 'lancar') * 100.0 / 
        (SELECT COUNT(*) FROM loans), 2
    ) AS npl_ratio_persen;