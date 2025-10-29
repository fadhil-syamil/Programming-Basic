# Program Rekapitulasi Ulangan Harian
# Menggunakan: input, output, tipe data, operator, pengkondisian, perulangan

print("--- Rekapitulasi Ulangan Harian ---")

# Input jumlah siswa
jumlah_siswa = int(input("Masukkan jumlah siswa: "))

# Inisialisasi variabel (tipe data: list untuk menyimpan data siswa)
daftar_nama = []  # List untuk menyimpan nama siswa (tipe data: list of string)
daftar_nilai = []  # List untuk menyimpan nilai siswa (tipe data: list of integer)

# Perulangan untuk input data setiap siswa
for i in range(jumlah_siswa):  # Perulangan sebanyak jumlah siswa
    print(f"\n-- Siswa ke-{i + 1} --")  # Operator aritmatika: i + 1
    
    # Input nama siswa
    nama = input("Nama: ")  # Tipe data: string
    daftar_nama.append(nama)  # Menambahkan nama ke list
    
    # Input nilai ulangan dengan validasi
    while True:  # Perulangan untuk validasi input
        try:
            nilai = int(input("Nilai Ulangan: "))  # Tipe data: integer
            
            # Pengkondisian untuk validasi rentang nilai
            if nilai < 0 or nilai > 100:  # Operator logika OR dan perbandingan
                print("Nilai harus antara 0-100!")
                continue
            else:
                daftar_nilai.append(nilai)  # Menambahkan nilai ke list
                break  # Keluar dari perulangan validasi
        except ValueError:
            print("Input harus berupa angka!")

# Menghitung total nilai seluruh siswa
total_nilai = 0  # Tipe data: integer
for nilai in daftar_nilai:  # Perulangan untuk menjumlahkan semua nilai
    total_nilai += nilai  # Operator assignment dan penambahan

# Menghitung rata-rata nilai
rata_rata = total_nilai / jumlah_siswa  # Operator pembagian, tipe data: float

# Mencari siswa dengan nilai tertinggi
nilai_tertinggi = daftar_nilai[0]  # Inisialisasi dengan nilai pertama
nama_tertinggi = daftar_nama[0]

for i in range(len(daftar_nilai)):  # Perulangan untuk mencari nilai maksimum
    # Pengkondisian untuk membandingkan nilai
    if daftar_nilai[i] > nilai_tertinggi:  # Operator perbandingan
        nilai_tertinggi = daftar_nilai[i]
        nama_tertinggi = daftar_nama[i]

# Output laporan ulangan harian
print("\n--- Laporan Ulangan Harian ---")
print(f"Total Nilai Seluruh Siswa: {total_nilai}")
print(f"Rata-rata Nilai: {rata_rata:.1f}")  # Format 1 desimal
print(f"Siswa dengan Nilai Tertinggi: {nama_tertinggi} (Nilai: {nilai_tertinggi})")

print("\n--- Program Selesai ---")