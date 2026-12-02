class Penulis:
    def __init__(self, nama):
        self.nama = nama

    def info_penulis(self):
        return f"Penulis: {self.nama}"

class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition

    def info_buku(self):
        return f"Judul: {self.judul} | {self.penulis.info_penulis()}"

# Demonstrasi mengakses data penulis dari objek buku
penulis_1 = Penulis("Andrea Hirata")
buku_1 = Buku("Laskar Pelangi", penulis_1)

print(buku_1.info_buku())
print("Nama penulis langsung dari objek buku:", buku_1.penulis.nama)