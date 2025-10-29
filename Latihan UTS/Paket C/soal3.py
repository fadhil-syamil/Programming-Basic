# Program Analisis Peningkatan Nilai Mahasiswa
# Menggunakan: input, output, tipe data, operator, pengkondisian, perulangan

print("=== Program Analisis Peningkatan Nilai Mahasiswa ===\n")

# Inisialisasi variabel
nilai_sebelumnya = None  # Menyimpan nilai kuis sebelumnya (tipe data: integer/None)
total_peningkatan = 0    # Total nilai yang meningkat (tipe data: integer)
counter_tidak_meningkat = 0  # Menghitung berapa kali berturut-turut tidak meningkat (tipe data: integer)
pertemuan = 0            # Menghitung jumlah pertemuan (tipe data: integer)

# Perulangan utama - program berjalan sampai kondisi berhenti terpenuhi
while True:
    pertemuan += 1  # Operator increment
    
    # Input nilai kuis dari user
    try:
        nilai_kuis = int(input(f"Input nilai kuis : "))  # Tipe data: integer
    except ValueError:
        print("Input harus berupa angka!")
        pertemuan -= 1
        continue
    
    # Pengkondisian untuk mengecek apakah ini pertemuan pertama
    if nilai_sebelumnya is not None:
        # Pengkondisian: Cek apakah nilai meningkat
        if nilai_kuis > nilai_sebelumnya:  # Operator perbandingan
            # Nilai meningkat
            total_peningkatan += nilai_kuis  # Operator assignment dan penambahan
            counter_tidak_meningkat = 0  # Reset counter
        else:
            # Nilai tidak meningkat
            counter_tidak_meningkat += 1  # Operator increment
        
        # Pengkondisian: Cek apakah sudah 3 kali berturut-turut tidak meningkat
        if counter_tidak_meningkat >= 3:  # Operator perbandingan
            break  # Keluar dari perulangan
    
    # Update nilai sebelumnya untuk pertemuan berikutnya
    nilai_sebelumnya = nilai_kuis

# Output hasil analisis
print(f"\nTotal nilai yang meningkat: {total_peningkatan}")

# Pengkondisian untuk menentukan kategori peningkatan
if total_peningkatan < 5:  # Operator perbandingan
    kategori = "Kurang"
elif total_peningkatan >= 5 and total_peningkatan <= 10:  # Operator logika AND
    kategori = "Cukup"
else:  # total_peningkatan > 10
    kategori = "Baik"

print(f"Kategori : {kategori}")

print("\n=== Program Selesai ===")