class Produk:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga
        

    
class Keranjang:
    def __init__(self):
        self.produk = []        

    def tambah_item(self, produk):        
        self.produk.append(produk)
        # print(f"{produk.nama} berhasil ditambahkan ke keranjang.")

    def hapus_item(self, nama_produk):
        for i, produk in enumerate(self.produk):
            if produk.nama == nama_produk:
                self.produk.pop(i)
        
      #  print(f"{nama_produk} berhasil dihapus dari keranjang.")
    def total_harga(self):        
        return sum(item.harga for item in self.produk)

    def tampilkan(self):
        print("==== KERANJANG BELANJA ====")
        for i, item in enumerate(self.produk, start=1):
            print(f"{i}. {item.nama} - Rp {item.harga:,.0f}")
        print("-----------------------------")
        print(f"Total Harga: Rp {self.total_harga():,.0f}") 

buku = Produk("Buku Python", 75000)
laptop = Produk("Laptop", 10000000)

keranjang = Keranjang()
keranjang.tambah_item(buku)
keranjang.tambah_item(buku)
keranjang.tambah_item(laptop)

keranjang.tampilkan()