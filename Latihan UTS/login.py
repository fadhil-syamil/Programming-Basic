def login_system():
    # Data login yang benar
    correct_username = "SMAPastiPintar"
    correct_password = "!ndonesiaMaju2045"
    
    # Inisialisasi counter percobaan login
    attempts = 3
    
    print("Selamat datang di Aplikasi Pasti Pintar!")
    print("Silakan Login!")
    
    while attempts > 0:
        # Input username dan password
        username = input("Masukkan Username: ")
        password = input("Masukkan Password: ")
        
        # Validasi login
        if username == correct_username and password == correct_password:
            print("\nLogin berhasil! Selamat datang di Aplikasi Pasti Pintar!")
            return True
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Login Salah! Kesempatan tersisa {attempts} kali lagi.\n")
            else:
                print("Akses ditolak. Anda telah gagal login 3 kali. Silakan hubungi admin IT untuk mereset password.")
    
    return False

if __name__ == "__main__":
    if login_system():
        # Import dan jalankan menu hanya jika login berhasil
        try:
            from menu import show_main_menu
            show_main_menu()
        except ImportError:
            print("Error: File menu.py tidak ditemukan!")