nilai = 80
if (nilai >= 75):
    print("Selamat Anda Lulus")
else:
    print("Ayo belajar lebih giat lagi")

# Output: Selamat Anda Lulus

print("==========================")

nilai = 80
absen = 70
if (nilai > 75 and absen > 80):
    print("Selamat Anda Lulus")
else:
    print("Ayo belajar lebih giat lagi")

print("==========================")
#Pernyataan Bersarang
a = 10

if (a> 0):
    print("Nilai a lebih besar dari 0")
    if (a > 5):
        print("Nilai a juga lebih besar dari 5")
    else:
        print("Nilai a lebih kecil dari 5")