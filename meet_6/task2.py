'''
Nama : Muhammad Fadhil As-Syamil
NIM : 2502551
Kelas : RPL 1 A
'''
#Pernyataan Berkondisi
#Menentukan Bilangan Ganjil atau Genap dan Positif atau Negatif
angka = int(input("Masukkan Angka : "))

if angka % 2 == 0:
    jenis = "genap"
else:
    jenis = "ganjil"

if angka > 0:
    sifat = "positif"
elif angka < 0:
    sifat = "negatif"
else:
    sifat = "nol"

print(f"{angka} adalah bilangan {jenis} dan {sifat}")