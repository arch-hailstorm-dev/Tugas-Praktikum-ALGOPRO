from doraemon_insurance import Policy, Claim

# a & b. Membuat dua instance Policy (Nobita dan Shizuka)
# Usia Shizuka dibuat > 50 tahun agar kedua kondisi perhitungan premi teruji
polis_nobita = Policy("Nobita", 10, 100_000_000)
polis_shizuka = Policy("Shizuka", 55, 200_000_000)

print("=== DATA POLIS DORAEMON INSURANCE ===")
polis_nobita.tampilkan_info()
print()
polis_shizuka.tampilkan_info()

# c & d. Membuat beberapa instance Claim dan menjumlahkannya dengan operator +
klaim_1 = Claim(5_000_000, "Rawat Jalan Nobita")
klaim_2 = Claim(12_000_000, "Rawat Inap Shizuka")
klaim_3 = Claim(3_000_000, "Pemeriksaan Gigi Nobita")

total_klaim = klaim_1 + klaim_2 + klaim_3

print("\n=== DAFTAR & TOTAL KLAIM ===")
print(f"Klaim 1     : {klaim_1}")
print(f"Klaim 2     : {klaim_2}")
print(f"Klaim 3     : {klaim_3}")
print(f"Total Klaim : Rp{total_klaim.jumlah:,.0f}")