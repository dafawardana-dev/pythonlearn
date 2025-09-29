import random
nama = ["Ucup", "Otong", "Dudung"]
# nama.append("dafa")
angka = range(4)

siswa = {
    "nama" : "dafa",
    "umur" : 23
}

print("===== if else dengan module random ====")

angka = random.randrange(1, 6)
print (f"angka yang di hasilkan : {angka}")
if angka % 2 == 0 :
    print("GENAP")
else :
    print("GANJIL")

print("===== if else cek user ====")
user = "admin"
dafa = "dafa"

if user == "admin" and dafa == "dafa" :
    print(f"silahkan masuk : {dafa}")
else :
    print("anda bukan admin atau belum terdaftar")

print("==== perulangan for ====")

umur = [23, 22, 21]

for u in umur:
    print(f"- {u}")

biodata = "nama saya muhammad dafa"
if 23 in umur :
    print ("yes, {23}thats right")

print("==== tes enumerate ===")
for i, name in enumerate(nama, 1):
    print(f"{i}. {name}")

print("===== fungsi ======")

def format_nomor_arsip(kode, urutan):
    return f"{kode}/{urutan:04d}"

nomor = format_nomor_arsip("INV", 5)
print(nomor)

print("===== fungsi hitung gaji ======")

def hitung_gaji(tunjangan, pokok):
    pokok_hpp = pokok * (11/100)
    pokok_setelah_hpp = pokok - pokok_hpp
    total = pokok_setelah_hpp + tunjangan
    return total

gaji = hitung_gaji(4000000, 2000000)
print(f" total gaji bersih yang diterima adalah : {int(gaji)}")

print("======= tes dict ")
dokumen = {
    "judul": "Laporan Keuangan",
    "nomor": "LK/2024/001",
    "tanggal": "2024-03-15",
    "kategori": "Keuangan"
}

print("Judul:", dokumen["judul"])
dokumen["status"] = "Selesai"  # tambah data

# Loop key-value
for kunci, nilai in dokumen.items():
    print(f"{kunci}: {nilai}")

print("====== coba oop ===")
class Dokumen:
    def __init__(self, judul, nomor):
        self.judul = judul
        self.nomor = nomor

    def info(self):
        return f"{self.nomor} - {self.judul}"

# Pakai
d1 = Dokumen("Laporan Bulanan", "LB/001")
print(d1.info())

print("==== tes arsip ===")
arsip = [
    {"judul": "Surat Izin", "nomor": "SI/001"},
    {"judul": "Laporan Proyek", "nomor": "LP/002"},
    {"judul": "Nota Pembelian", "nomor": "NP/003"}
]

kata_kunci = "Laporan"
hasil = [d for d in arsip if kata_kunci.lower() in d["judul"].lower()]

print("Hasil pencarian:")
for d in hasil:
    print(f"- {d['nomor']}: {d['judul']}")