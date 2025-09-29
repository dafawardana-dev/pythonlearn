class Anggota:
    def __init__ (self, nama, email):
        self.nama = nama
        self.email = email
        self.status = False

    def aktifkan(self):
        pass
    
    def nonaktifkan(self):
        pass

    def info(self):
        pass

class Komunitas:

    def __init__(self, nama):
        self.nama = nama
        self.anggota = []

    def tambah_anggota(self, anggota):
        pass

    def jumlah_anggota_aktif(self):
        pass

    def tampilkan_anggota_aktif(self):
        pass

andi = Anggota("Andi", "andi@email.com")
budi = Anggota("Budi", "budi@email.com")
citra = Anggota("Citra", "citra@email.com")

komunitas = Komunitas("Komunitas Python Indonesia")
print(f"Jumlah anggota aktif: {komunitas.jumlah_anggota_aktif()}")
komunitas.tampilkan_anggota_aktif()