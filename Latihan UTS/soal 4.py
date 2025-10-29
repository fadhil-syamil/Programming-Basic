# Program Tracking Peningkatan Pendapatan

print("SISTEM TRACKING PENINGKATAN PENDAPATAN")
print("")

# Variabel
total_peningkatan = 0
jumlah_peningkatan = 0
hari_turun_berturut = 0
pendapatan_sebelumnya = 0
hari = 1

# Loop input
while True:
    # Input pendapatan hari ini
    pendapatan = int(input("Masukkan peningkatan pendapatan di hari ini: "))
    
    # Hari pertama (tidak ada pembanding)
    if hari == 1:
        pendapatan_sebelumnya = pendapatan
        hari = hari + 1
        continue
    
    # Cek apakah mengalami peningkatan atau penurunan
    if pendapatan > pendapatan_sebelumnya:
        # Mengalami peningkatan
        total_peningkatan = total_peningkatan + pendapatan
        jumlah_peningkatan = jumlah_peningkatan + 1
        hari_turun_berturut = 0  # Reset counter penurunan
    else:
        # Mengalami penurunan atau tetap
        hari_turun_berturut = hari_turun_berturut + 1
        
        # Cek apakah sudah 3 hari berturut-turut turun
        if hari_turun_berturut == 3:
            break
    
    # Simpan pendapatan hari ini untuk jadi pembanding besok
    pendapatan_sebelumnya = pendapatan
    hari = hari + 1

# Tampilkan hasil
print("")
print("Total peningkatan pendapatan:", total_peningkatan)

# Tentukan kategori
if total_peningkatan > 80:
    kategori = "Baik"
elif total_peningkatan >= 30:
    kategori = "Cukup"
else:
    kategori = "Kurang"

print("Kategori:", kategori)