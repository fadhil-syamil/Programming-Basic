'''
1. sistem login, user diminta input username & password dan dikasih 3 kali kesempatan gagal.
kalau gagal nyentuh 3 programnya berhenti, kalau berhasil kasih output selamat...
kalau gagal kasih output sisa kesempatan ..x

contoh:

masukkan username: ukur
masukkan password: 123

password salah

masukkan username: ukur
masukkan password: 1234

password salah

masukkan username: ukur
masukkan password: 12

password salah silahkan coba lagi nanti

kasus yang bener:

masukkan username: ukur
masukkan password: 12345

Selamat dating di toko kami ukur!


2. user diminta buat masukkin pendapatan tiap hari ganjil & genap.
selama pendapatan yang dimasukkin itu >= 0 sistem bakal terus minta user buat masukkin pendapatan.
kalau bilangan yang dimasukkin itu dibawah negatif maka sistem bakal berhenti minta dan nampilin output berapa total pendapatan di hari ganjil
dan berapa total penghasilan di hari genap. contoh di terminal:

pendapatan hari ganjil: 10
pendapatan hari genap: 1
pendapatan hari ganjil: 12
pendapatan hari genap: 9
pendapatan hari ganjil: -1

total pendapatan hari ganjil: 22
total pendapatan hari genap: 10

3. user diminta buat input peningkatan pendapatan setiap harinya.
selama peningkatan pendapatan itu lebih besar dari hari sebelumnya sistem akan meminta user untuk menginput lagi,
tapi jika peningkatan pendapatan itu lebih kecil dari hari sebelumnya (penurunan)
dan selama 3 hari berturut turut penurunannya maka sistem akan berhenti meminta pengguna untuk menginput
dan menampilkan total peningkatan pendapatan (di hari yang mengalami peningkatan saja) dan menamppilkan kategori total peningkatannya

80 < baik
80  > & < 30 cukup
30 > kurang

contoh di terminal:
masukkan peningkatan pendapatan di hari ini: 1
masukkan peningkatan pendapatan di hari ini: 2
masukkan peningkatan pendapatan di hari ini: 3
masukkan peningkatan pendapatan di hari ini: 3
masukkan peningkatan pendapatan di hari ini: 2
masukkan peningkatan pendapatan di hari ini: 1

total peningkatan pendapatan: 5
kategori: kurang

contoh logika
masukkan peningkatan pendapatan di hari ini: 1 mengalami peningkatan: -
masukkan peningkatan pendapatan di hari ini: 2 mengalami peningkatan: Ya
masukkan peningkatan pendapatan di hari ini: 3 mengalami peningkatan: Ya
masukkan peningkatan pendapatan di hari ini: 3 mengalami peningkatan: tidak
masukkan peningkatan pendapatan di hari ini: 2 mengalami peningkatan: tidak
masukkan peningkatan pendapatan di hari ini: 1 mengalami peningkatan: tidak
'''