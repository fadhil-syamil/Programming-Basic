#Nama : Muhammad Fadhil As-Syamil
#NIM : 2502551
#Kelas : RPL 1A

#soal 1
#Soal Leni ingin sekali mengetahui deret angka dari 1 sampai 50 
# dimana ketika bertemu dengan kelipatan 5 maka outputnya adalah “pass”. 
# Tolong bantu Leni dengan masalahnya kali ini.

#studycase 1
for i in range(1, 51):
    if i % 5 == 0:
        print("pass")
    else:
        print(i)