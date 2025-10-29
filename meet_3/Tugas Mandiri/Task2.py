'''
name: Muhammad Fadhil As-Syamil
NIM: 2502551
Class: 1A - Rekayasa Perangkat Lunak
'''

value_mahasiswa = [88, 75, 63, 97, 82, 74, 91, 80, 81, 63]
print("Nilai maksimum adalah:", max(value_mahasiswa))
print("Nilai minimum adalah:", min(value_mahasiswa))
print("Nilai rata-rata adalah:", round(sum(value_mahasiswa) / len(value_mahasiswa)))
print("Nilai terbesar kedua adalah:", sorted(value_mahasiswa)[-2])
second_largest = sorted(set(value_mahasiswa))[-2]
