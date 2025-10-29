#Nama : Muhammad Fadhil As-Syamil
#NIM : 2502551
#Kelas : RPL 1A

#soal 2
#Buat program yang dapat menginputkan sejumlah n untuk diisi nama-nama hewan,
# kemudian mencetak kembali hewan yang telah diinputkan tersebut
'''
Contoh:
Input: 
masukkan jumlah hewan yang akan diinput : 3 
Output: 
hewan ke-1 adalah ayam 
hewan ke-2 adalah bebek
 hewan ke-3 adalah cacing
 '''

#task 2
n = int(input("masukkan jumlah hewan yang akan diinput : "))
for i in range(1, n+1):
    hewan = input(f"masukkan nama hewan ke-{i} : ")
    print(f"hewan ke-{i} adalah {hewan}")