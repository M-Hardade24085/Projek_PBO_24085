# =========================================
# Proyek PBO: Sistem Manajemen Kendaraan
# Dibuat oleh: M Hardade Ahmad
# =========================================

class Kendaraan:
    def __init__(self, jenis, merk, tahun):
        self.jenis = jenis
        self.merk = merk
        self.tahun = tahun

    def info(self):
        return f"{self.jenis} | {self.merk} | Tahun {self.tahun}"


class ManajemenKendaraan:
    def __init__(self):
        self.data_kendaraan = []

    def tambah_kendaraan(self, kendaraan):
        self.data_kendaraan.append(kendaraan)

    def tampilkan_data(self):
        print("\n=== DATA KENDARAAN ===")
        for i, kendaraan in enumerate(self.data_kendaraan, start=1):
            print(f"{i}. {kendaraan.info()}")
        print("=====================")


# ===== Program Utama =====
kendaraan1 = Kendaraan("Motor", "Yamaha", 2022)
kendaraan2 = Kendaraan("Mobil", "Toyota", 2021)

manajemen = ManajemenKendaraan()
manajemen.tambah_kendaraan(kendaraan1)
manajemen.tambah_kendaraan(kendaraan2)

manajemen.tampilkan_data()
