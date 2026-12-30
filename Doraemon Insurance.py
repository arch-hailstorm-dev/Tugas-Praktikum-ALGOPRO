class Policy:
    def __init__(self, nama, usia, uang_pertanggungan):
        self.nama = nama
        self.usia = usia
        self.uang_pertanggungan = uang_pertanggungan

    def hitung_premi(self):
        # Premi dasar = 2% dari uang pertanggungan
        premi = 0.02 * self.uang_pertanggungan

        # Jika usia > 50 tahun, premi naik 30%
        if self.usia > 50:
            premi *= 1.30

        return premi

    def tampilkan_info(self):
        print(f"Nama peserta       : {self.nama}")
        print(f"Usia               : {self.usia} tahun")
        print(f"Uang Pertanggungan : Rp{self.uang_pertanggungan:,.0f}")
        print(f"Premi              : Rp{self.hitung_premi():,.0f}")


class Claim:
    def __init__(self, jumlah, keterangan="Klaim"):
        self.jumlah = jumlah
        self.keterangan = keterangan

    def __add__(self, other):
        # Memastikan objek yang dijumlahkan sesama Claim
        if not isinstance(other, Claim):
            return NotImplemented

        total_jumlah = self.jumlah + other.jumlah
        gabungan_keterangan = f"{self.keterangan} + {other.keterangan}"
        # Mengembalikan instance Claim baru agar bisa dijumlahkan berantai (a + b + c)
        return Claim(total_jumlah, gabungan_keterangan)

    def __str__(self):
        return f"Rp{self.jumlah:,.0f} ({self.keterangan})"