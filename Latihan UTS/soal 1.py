# Sistem Login dengan 3 Kesempatan

# Data user (dalam praktik nyata, gunakan database dan hash password)
USERNAME_BENAR = "admin"
PASSWORD_BENAR = "12345"

# Jumlah maksimal kesempatan
MAX_KESEMPATAN = 3
kesempatan_tersisa = MAX_KESEMPATAN

print("=" * 40)
print("SISTEM LOGIN")
print("=" * 40)

# Loop untuk 3 kali kesempatan
while kesempatan_tersisa > 0:
    print(f"\nKesempatan tersisa: {kesempatan_tersisa}")
    
    # Input username dan password
    username = input("Username: ")
    password = input("Password: ")
    
    # Cek kecocokan username dan password
    if username == USERNAME_BENAR and password == PASSWORD_BENAR:
        print("\n" + "=" * 40)
        print("SELAMAT! Login berhasil!")
        print(f"Selamat datang, {username}!")
        print("=" * 40)
        break
    else:
        kesempatan_tersisa -= 1
        
        if kesempatan_tersisa > 0:
            print(f"\n❌ Login gagal! Username atau password salah.")
            print(f"Sisa kesempatan: {kesempatan_tersisa}x")
        else:
            print("\n" + "=" * 40)
            print("❌ LOGIN GAGAL!")
            print("Anda telah gagal login 3 kali.")
            print("Program dihentikan untuk keamanan.")
            print("=" * 40)