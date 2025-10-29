# ...existing code...
print("Silakan Login!")

USERNAME = "GembiraMart!"
PASSWORD = "happy100%"

attempts = 3
while attempts > 0:
    user = input("Masukkan Username: ").strip()
    pwd = input("Masukkan Password: ").strip()
    if user == USERNAME and pwd == PASSWORD:
        print("Login Berhasil! Selamat datang di sistem GembiraMart!")
        break
    attempts -= 1
    if attempts > 0:
        print(f"Login Salah! Kesempatan tersisa {attempts} kali lagi.")
    else:
        print("Akses ditolak. Anda telah gagal login 3 kali. Silakan hubungi admin finance untuk mereset password")
# ...existing code...
