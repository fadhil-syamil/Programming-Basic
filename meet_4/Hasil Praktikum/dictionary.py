kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

print(kucing)

print ("=======================")

kucing = {
    "nama": "Takuro",
    "umur": 2,
    "nama": "Kuro",
    "ras": "Persian",
    "Jantan": True,
    "lucu": True,
    "hobi": ["makan", "tidur"]
}

print(kucing)

print ("=======================")

kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

print(len(kucing))

buah = dict(nama = "Apel", warna = "Merah", manis = True)

print(buah)

print ("=======================")

kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

print(kucing["nama"])

kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

print(kucing.get("ras"))
print(kucing["hobi"][0])

print ("=======================")

#mengambil semua key
kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

print(kucing.keys())

#mengambil semua value
kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}
print(kucing.values())

print ("=======================")

kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",    
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

print(kucing) #print sebelum diubah

kucing["umur"] = 1.5 #ubah umur kucing

print(kucing) #print setelah diubah

kucing["lucu"] = True  #menambah key dan value baru

print(kucing) #print setelah ditambah

print ("=======================")


kucing = {
    "nama": "Kuro",
    "umur": 2,
    "ras": "Persia",    
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

kucing.update({"umur": 1.5}) #ubah umur kucing
print(kucing) #print setelah diubah

kucing.update({"warna": ["putih", "hitam"]})  #menambah key dan value baru
print(kucing) #print setelah ditambah

print ("=======================")
#mengubah item pada dictionary menjadi sebuah tuple dalam list
kucing = {
    "nama": "Kuro",
    "umur": 7,
    "ras": "Persia",    
    "Jantan": True,
    "hobi": ["makan", "tidur"]
}

x = kucing.items() #mengubah menjadi tuple dalam list
print(x) #print setelah diubah

if "nama" in kucing: #cek apakah ada key "nama" di dictionary kucing
    print("Ada key 'nama' pada dictionary kucing")

print ("=======================")
#menghapus item pada dictionary
kucing = {
    "nama": "Kuro",
    "umur": 2,
    "ras": "Persia",
    "jantan": True,
    "hobi": ["makan", "tidur"]
}

kucing.pop("jantan") #menghapus item dengan key "jantan"
print(kucing) #print setelah dihapus

print ("=======================")

