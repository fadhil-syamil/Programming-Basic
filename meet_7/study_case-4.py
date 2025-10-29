#Nama : Muhammad Fadhil As-Syamil
#NIM : 2502551
#Kelas : RPL 1A

#soal 4
#Tampilkan deret angka dari 1 sampai 80 dimana yang ditampilkan hanya yang kelipatan 3 dan 5 saja.

#task 4
for i in range(1, 81):
    if i % 3 == 0 or i % 5 == 0:
        print(i, end=' ')