# ...existing code...
def data_penjualan_harian():
    genap = 0
    ganjil = 0
    while True:
        x = int(input("Input penjualan : "))
        if x < 0:
            break
        if x > 0:  # Only count positive sales
            if x % 2 == 0:
                genap += x
            else:
                ganjil += x
    print()
    print("Total penjualan pada tanggal genap : {}".format(genap))
    print("Total penjualan pada tanggal ganjil : {}".format(ganjil))
    print()

# Call the function to execute it
data_penjualan_harian()  # ...existing code...