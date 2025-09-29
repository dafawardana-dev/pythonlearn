class Product: 

    def __init__(self, nama, harga ):
        self.nama = nama
        self.harga = harga
        self.diskon = []
        

    def add_discount(self, persen):
        self.diskon.append(persen)

    def discount(self):
        total = self.harga * ( sum(self.diskon) / 100)
        return self.harga - total
    
    def info(self):
        return f"{self.nama}: Rp {self.discount():,.0f}"

laptop = Product("Laptop", 10000000)
laptop.add_discount(10)  
print(laptop.info())  