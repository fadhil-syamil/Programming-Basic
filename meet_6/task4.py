'''
Nama : Muhammad Fadhil As-Syamil
NIM : 2502551
Kelas : RPL 1 A
'''
#studi kasus 2
model = {
    "gender": "",
    "age": "",
    "height": "",
    "iq": "",
}

model_input = {
    "gender": input("Masukan gender model (pria/wanita): ").lower(),
    "age": int(input("Masukan usia model: ")),
    "height": int(input("Masukan tinggi model (cm): ")),
    "iq": int(input("Masukan iq model: ")),
}

if (
    model_input["gender"] == "pria"
    and 18 <= model_input["age"] <= 25
    and model_input["height"] == 175
    and 130 <= model_input["iq"] <= 150
):
    print("Model pria ini bisa cat walk")
elif (
    model_input["gender"] == "wanita"
    and 18 <= model_input["age"] <= 25
    and model_input["height"] == 170
    and 130 <= model_input["iq"] <= 150
):
    print("Model wanita ini bisa cat walk")
else:
    print("Model ini tidak bisa cat walk")  
