#Nama : Muhammad Fadhil As-Syamil
#NIM  : 2502551
#Kelas : 1A RPL

#Sistem login
#Sistem produktifitas karyawan
#Pencatatan Lembur
#Rekaptulasi ???

# Data user yang sudah terdaftar (username: password)
users = {
    "mahasiswa-1": "admin1",
    "mahasiswa-2": "admin2",
    "mahasiswa-3": "admin3"
}

print("========================================")
print("SISTEM LOGIN")
print("========================================")
print("Akun yang tersedia untuk testing:")
print("- Username: mahasiswa-1, Password: admin1")
print("- Username: mahasiswa-2, Password: admin2")
print("- Username: mahasiswa-3, Password: admin3")
print("========================================")

# Login dengan maksimal 3 kali percobaan
percobaan = 0
max_percobaan = 3

while percobaan < max_percobaan:
    print("\nPercobaan ke-", percobaan + 1)
    username = input("Username: ")
    password = input("Password: ")
    
    # Cek apakah username ada dan password benar
    if username in users and users[username] == password:
        print("\n========================================")
        print("LOGIN BERHASIL!")
        print("Selamat datang,", username)
        print("========================================")
        break
    else:
        percobaan = percobaan + 1
        sisa = max_percobaan - percobaan
        
        if sisa > 0:
            print("Username atau password salah!")
            print("Sisa percobaan:", sisa)
        else:
            print("\n========================================")
            print("LOGIN GAGAL 3 KALI!")
            print("Program dihentikan.")
            print("========================================")
