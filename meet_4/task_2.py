'''
Nama : Muhammad Fadhil As-Syamil
NIM  : 2502551
Kelas: 1A
'''
#Task 2
students = {
    "Alice": "Computer Science",
    "Bob": "Mathematics",
    "Charlie": "Physics",
    "David": "Computer Science",
    "Eva": "Mathematics"
}

# membuat dictionary baru untuk menghitung jumlah siswa per jurusan
prodi_count = {}

for jurusan in students.values():
    jurusan_lower = jurusan.lower()
    if jurusan_lower in prodi_count:
        prodi_count[jurusan_lower] += 1
    else:
        prodi_count[jurusan_lower] = 1

for prodi, jumlah in prodi_count.items():
    print(f"prodi {prodi} sebanyak {jumlah}")

