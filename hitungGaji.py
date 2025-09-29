# cara 1 
def hitung_gaji(nama, gaji):
    tunjangan = gaji * (20/100)
    gaji_kotor = gaji + tunjangan
    pajak = gaji_kotor * (5/100)
    total = gaji_kotor - pajak
    print(f"Nama{' ':9}: {nama}")
    print(f"{'Gaji Pokok':12} : Rp {int(gaji):,}")
    print(f"{'Tunjangan':12} : Rp {int(tunjangan):,}")
    print(f"{'Total Kotor':12} : Rp {int(gaji_kotor):,}")
    print(f"{'Pajak (5%)':12} : Rp {int(pajak):,}")
    print("------------------------------")
    print(f"{'Gaji Bersih':12} : Rp {int(total):,}")

print("==== SLIP GAJI ====")
gaji = hitung_gaji("Budi Santoso",5000000)

# cara dua
print("\n--------------Cara Dua----------------")
def Calculate(gaji_pokok):
    tunjangan = gaji_pokok * (20/100)
    gaji_kotor = gaji_pokok + tunjangan
    pajak = gaji_kotor * (5/100)
    total = gaji_kotor - pajak
    return {
        "gaji_pokok" : gaji_pokok,
        "gaji_kotor" : gaji_kotor,
        "pajak" : pajak,
        "tunjangan" : tunjangan,
        "total" : total
    }

def Show(nama, datagaji):
    print(f"Nama{' ':9}: {nama}")
    print(f"{'Gaji Pokok':12} : Rp {int(datagaji['gaji_pokok']):,}")
    print(f"{'Tunjangan':12} : Rp {int(datagaji['tunjangan']):,}")
    print(f"{'Total Kotor':12} : Rp {int(datagaji['gaji_kotor']):,}")
    print(f"{'Pajak (5%)':12} : Rp {int(datagaji['pajak']):,}")
    print("------------------------------")
    print(f"{'Gaji Bersih':12} : Rp {int(datagaji['total']):,}")

hasil = Calculate(5000000)
Show("Budi Santoso", hasil)