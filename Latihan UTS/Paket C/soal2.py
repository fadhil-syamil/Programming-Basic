# Program Pembagian Kelompok Berdasarkan NIS
# Menggunakan: input, output, tipe data, operator, pengkondisian, perulangan

print("=== Program Pembagian Kelompok ===\n")

# Input NIS dari user
nis = input("Input 3 digit NIM terakhir : ")  # Tipe data: string

# Validasi input NIS
# Pengkondisian untuk memastikan input adalah 3 digit angka
if len(nis) != 3 or not nis.isdigit():  # Operator logika OR dan NOT
    print("Input harus 3 digit angka!")
else:
    # Konversi string ke integer untuk pemrosesan
    nis_int = int(nis)  # Tipe data: integer
    
    # Mengecek apakah NIS ganjil atau genap
    # Operator modulo (%) untuk mengecek ganjil/genap
    if nis_int % 2 == 0:  # Operator perbandingan dan modulo
        jenis_nis = "Genap"  # Tipe data: string
    else:
        jenis_nis = "Ganjil"
    
    # Variabel untuk menyimpan kelompok
    kelompok = ""  # Tipe data: string
    
    # Pengkondisian bertingkat untuk menentukan kelompok berdasarkan rentang NIS
    if nis_int >= 1 and nis_int <= 50:  # Operator logika AND dan perbandingan
        # Rentang 001 - 050
        if jenis_nis == "Ganjil":  # Operator perbandingan string
            kelompok = "K1"
        else:
            kelompok = "K2"
    
    elif nis_int >= 51 and nis_int <= 100:  # Operator logika AND
        # Rentang 051 - 100
        if jenis_nis == "Ganjil":
            kelompok = "K3"
        else:
            kelompok = "K4"
    
    elif nis_int >= 101 and nis_int <= 150:  # Operator logika AND
        # Rentang 101 - 150
        if jenis_nis == "Ganjil":
            kelompok = "K5"
        else:
            kelompok = "K6"
    
    elif nis_int > 151:  # Operator perbandingan
        # Rentang > 151
        if jenis_nis == "Ganjil":
            kelompok = "K7"
        else:
            kelompok = "K8"
    
    else:
        # Jika NIS = 0 atau invalid
        print("NIS tidak valid!")
        kelompok = None
    
    # Output hasil pembagian kelompok
    if kelompok:  # Pengkondisian untuk memastikan kelompok sudah ditentukan
        print(f"Silakan masuk ke kelas {kelompok}")

print("\n=== Program Selesai ===")