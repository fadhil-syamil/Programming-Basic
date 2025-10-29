'''
Nama : Muhammad Fadhil As-Syamil
NIM : 2502551
Kelas : RPL 1 A
'''
#studi kasus 3

nama = input("Masukkan Nama-mu : ")
nilai_tugas = int(input("Masukkan Nilai Tugas : "))
nilai_uts = int(input("Masukkan Nilai UTS : "))
nilai_uas = int(input("Masukkan Nilai UAS : "))

average = (nilai_tugas + nilai_uts + nilai_uas) / 3

if average >= 70 and nilai_tugas >= 60 and nilai_uts >= 60 and nilai_uas >= 60:
    print(f"Selamat {nama}, Anda Lulus tanpa remedial \n dengan nilai rata-rata {average}")

elif average >= 70 and (nilai_tugas < 60 or nilai_uts < 60 or nilai_uas < 60):
    print(f"Hai {nama}, Anda Lulus dengan remedial \n dengan nilai rata-rata {average}")

elif average < 70 and average >= 60:
    print(f"Maaf {nama}, Anda TIDAK LULUS, boleh remedial \n dengan nilai rata-rata {average}")

else:
    print(f"Maaf {nama}, Anda TIDAK LULUS dan tidak boleh remedial \n dengan nilai rata-rata {average}")


