'''
name: Muhammad Fadhil As-Syamil
NIM: 2502551
Class: 1A - Rekayasa Perangkat Lunak
score Quizizz : 8360
'''

buah = ["apel", "jeruk", "ceri", "durian", "apel", "mangga"]
buah[2] = "cherry"
buah_baru = input("Berikan buah yang kamu mau: ")
urutan = int(input(f"Mau ditaruh di urutan ke berapa? (1 - {len(buah)+1}): "))
buah.insert(urutan - 1, buah_baru)

print("Hasil akhir:", buah)
# Output: Hasil akhir: ['apel', 'jeruk', 'cherry', 'buah_baru', 'durian', 'apel', 'mangga']
# Note: 'buah_baru' akan digantikan dengan nilai input aktual yang diberikan pengguna.