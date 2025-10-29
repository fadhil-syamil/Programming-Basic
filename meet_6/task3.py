'''
Nama : Muhammad Fadhil As-Syamil
NIM : 2502551
Kelas : RPL 1 A
'''
#studi kasus 1
nilai = int(input("Masukkan Nilai : "))

if (nilai >= 90 and nilai < 101):
    print("Selamat Nilai Kamu A")

elif (90 > nilai >= 80 and nilai < 101):
    print("Selamat Nilai Kamu B")

elif (80 > nilai >= 70 and nilai < 101):
    print("Selamata Nilai kamu C")

elif (nilai < 70 and nilai < 101):
    print("Selamat Nilai kamu D")
    
elif (nilai > 100):
    print("Nilai melebihi batas")


