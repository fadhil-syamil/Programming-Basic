from menu import login_system

def pembagian_kelompok():
    print("\n" + "="*50)
    print("PEMBAGIAN KELOMPOK SISWA")
    print("="*50)
    
    while True:
        try:
            nis_3digit = int(input("Input 3 digit NIS terakhir : "))
            
            if nis_3digit < 1 or nis_3digit > 999:
                print("NIS harus antara 001 - 999")
                continue
                
            # Cek ganjil/genap
            if nis_3digit % 2 == 1:  # Ganjil
                if nis_3digit <= 50:
                    kelas = "K1"
                elif nis_3digit <= 100:
                    kelas = "K3"
                elif nis_3digit <= 150:
                    kelas = "K5"
                else:
                    kelas = "K7"
            else:  # Genap
                if nis_3digit <= 50:
                    kelas = "K2"
                elif nis_3digit <= 100:
                    kelas = "K4"
                elif nis_3digit <= 150:
                    kelas = "K6"
                else:
                    kelas = "K8"
            
            print(f"Silakan masuk ke kelas {kelas}")
            break
            
        except ValueError:
            print("Input harus berupa angka!")

def analisis_nilai():
    print("\n" + "="*50)
    print("ANALISIS PENINGKATAN NILAI SISWA")
    print("="*50)
    
    nilai_kuis = []
    total_meningkat = 0
    counter_tidak_naik = 0
    
    print("Masukkan nilai kuis (program berhenti otomatis setelah 3x tidak ada peningkatan):")
    
    i = 0
    while True:
        try:
            nilai = int(input("Input nilai kuis : "))
            nilai_kuis.append(nilai)
            
            # Cek peningkatan nilai (mulai dari input kedua)
            if i >= 1:
                if nilai > nilai_kuis[i-1]:
                    total_meningkat += nilai
                    counter_tidak_naik = 0
                    print("Meningkat")
                else:
                    counter_tidak_naik += 1
                    print("Tidak meningkat")
                    
                    # Berhenti jika 3x berturut-turut tidak ada peningkatan
                    if counter_tidak_naik >= 3:
                        print("Program dihentikan: 3x berturut-turut tidak ada peningkatan")
                        break
            else:
                print("Nilai pertama")
            
            i += 1
                
        except ValueError:
            print("Input harus berupa angka!")
            continue
    
    # Tentukan kategori
    if total_meningkat < 5:
        kategori = "Kurang"
    elif total_meningkat <= 10:
        kategori = "Cukup"
    else:
        kategori = "Baik"
    
    print(f"\nHasil Analisis:")
    print(f"Total nilai yang meningkat: {total_meningkat}")
    print(f"Kategori : {kategori}")

def show_main_menu():
    """Menu utama setelah login berhasil"""
    while True:
        print("\n" + "="*50)
        print("MENU UTAMA APLIKASI PASTI PINTAR")
        print("="*50)
        print("1. Pembagian Kelompok Siswa")
        print("2. Analisis Peningkatan Nilai Siswa")
        print("3. Keluar")
        print("="*50)
        
        pilihan = input("Pilih menu (1-3): ")
        
        if pilihan == "1":
            pembagian_kelompok()
        elif pilihan == "2":
            analisis_nilai()
        elif pilihan == "3":
            print("Terima kasih telah menggunakan Aplikasi Pasti Pintar!")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 1-3")

# Jika file ini di-run langsung, tetap minta login dulu
if __name__ == "__main__":
    if login_system():
        show_main_menu()