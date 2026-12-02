import math

class Bentuk:
    def luas(self):
        return 0

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2

class Lingkaran(Bentuk):
    def __init__(self, radius):
        self.radius = radius

    def luas(self):
        return math.pi * (self.radius ** 2)

# Demonstrasi pemanggilan method luas() dari masing-masing objek
bentuk_umum = Bentuk()
persegi = Persegi(5)
lingkaran = Lingkaran(7)

print(f"Luas Bentuk umum: {bentuk_umum.luas()}")
print(f"Luas Persegi: {persegi.luas():.2f}")
print(f"Luas Lingkaran: {lingkaran.luas():.2f}")