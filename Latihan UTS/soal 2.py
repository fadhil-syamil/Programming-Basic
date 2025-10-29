# Sistem Pencatatan Pendapatan Harian Ganjil & Genap

print("SISTEM PENCATATAN PENDAPATAN HARIAN")
print("Masukkan angka negatif untuk berhenti")
print("")

# Variabel untuk menyimpan total
total_ganjil = 0
total_genap = 0
hari = 1

# Loop terus menerus sampai user masukkan angka negatif
while True:
    # Cek apakah hari ganjil atau genap
    if hari % 2 == 1:
        print("Hari ke-" + str(hari) + " (Ganjil)")
    else:
        print("Hari ke-" + str(hari) + " (Genap)")
    
    # Minta input pendapatan
    pendapatan = int(input("Masukkan pendapatan: "))
    
    # Kalau negatif, berhenti
    if pendapatan < 0:
        break
    
    # Kalau hari ganjil, tambahkan ke total_ganjil
    if hari % 2 == 1:
        total_ganjil = total_ganjil + pendapatan
    # Kalau hari genap, tambahkan ke total_genap
    else:
        total_genap = total_genap + pendapatan
    
    # Naikkan hari
    hari = hari + 1

# Tampilkan hasil
print("")
print("HASIL:")
print("Total Pendapatan Hari Ganjil:", total_ganjil)
print("Total Pendapatan Hari Genap:", total_genap)
print("Total Pendapatan Keseluruhan:", total_ganjil + total_genap)