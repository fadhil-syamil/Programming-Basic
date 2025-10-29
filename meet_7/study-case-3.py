#Nama : Muhammad Fadhil As-Syamil
#NIM : 2502551
#Kelas : RPL 1A

#soal 3
#Buat program yang meminta user memasukkan n bilangan, lalu tampilkan mana saja bilangan genap dan mana yang ganjil.
'''
Contoh:
Input 
Bilangan ke - 1 : 5
Bilangan ke - 2 : 8

Output:
Bilangan 5 adalah ganjil
Bilangan 8 adalah genap
'''

#task 3
n = int(input("masukkan jumlah bilangan yang akan diinput : "))
for i in range(1, n+1):
    bilangan = int(input(f"Bilangan ke - {i} : "))
    if bilangan % 2 == 0:
        print(f"Bilangan {bilangan} adalah genap")
    else:
        print(f"Bilangan {bilangan} adalah ganjil")