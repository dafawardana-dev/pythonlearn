arsip_surat = [
    {"judul": "Surat Permohonan Izin", "kategori": "Izin", "nomor": "S-001"},
    {"judul": "Laporan Keuangan Bulan Januari", "kategori": "Keuangan", "nomor": "L-001"},
    {"judul": "Undangan Rapat Bulanan", "kategori": "Administrasi", "nomor": "U-001"},
    {"judul": "Nota Pembelian ATK", "kategori": "Keuangan", "nomor": "N-001"},
    {"judul": "Surat Keterangan Kerja", "kategori": "Izin", "nomor": "S-002"},
]


def Show_Data () :
    for d in arsip_surat:
        print(f" [{d['nomor']}] {d['judul']} ({d['kategori']})")
        
def Search():
    kata_kunci = "keuangan"
    hasil_keuangan = [d for d in arsip_surat if kata_kunci.lower() in d["kategori"].lower()]
    total_keuangan = len(hasil_keuangan)
    for d in hasil_keuangan :
        print(d['judul'])

def Kategori():
    key_kategori = "izin"
    hasil_kategori = [k for k in arsip_surat if key_kategori.lower() in k["kategori"].lower()]    
    for k in hasil_kategori:
        print(f"- {k['judul']}")

def Sum_Category():
    key_list = ["izin","keuangan","administrasi"]
    for key in key_list :
        hasil_kategori = [k for k in arsip_surat if key.lower() in k["kategori"].lower()]
        print (f"{key.capitalize()} : {len(hasil_kategori)} surat") 

print("=== SEMUA SURAT ===")
Show_Data()
print("=== CARI 'keuangan' ===")
Search()
print("=== KATEGORI: Izin ===")
Kategori()
print("=== JUMLAH PER KATEGORI ===")
Sum_Category()