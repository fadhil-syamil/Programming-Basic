print("Silakan Login!")

USERNAME = "SMAPastiPintar"
PASSWORD = "!ndonesiaMaju2045"

attempts = 3
while attempts > 0:
    user = input("Masukkaan Username: ").strip()
    pwd = input("Masukkan Password: ").strip()
    if user == USERNAME and pwd == PASSWORD:
        print("Login Berhasil! Selamat datang di sistem SMA Pasti Pintar!")
        break
    attempts -= 1
    if attempts > 0 :
        print(f"Login Salah! Kesempatan terissa {attempts} kali lagi")
    else:
        print("Akses di tolak. Anda telah gagal login 3 kali. Silahkan hubungi admin IT untuk mereset password")
        