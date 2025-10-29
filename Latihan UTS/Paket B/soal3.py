# ...existing code...
def main():
    transaksi_sebelumnya = None
    jumlah_hari_tidak_bertambah = 0
    total_transaksi_meningkat = 0

    while jumlah_hari_tidak_bertambah < 3:
        try:
            transaksi = int(input("Input jumlah transaksi : "))
        except ValueError:
            print("Masukkan angka bulat, coba lagi.")
            continue

        if transaksi_sebelumnya is None:
            # hari pertama tidak dapat dibandingkan, hanya set transaksi_sebelumnya
            transaksi_sebelumnya = transaksi
            continue

        if transaksi > transaksi_sebelumnya:
            total_transaksi_meningkat += transaksi
            jumlah_hari_tidak_bertambah = 0
        else:
            jumlah_hari_tidak_bertambah += 1

        transaksi_sebelumnya = transaksi

    print(f"\nTotal transaksi yang meningkat: {total_transaksi_meningkat}")

    if total_transaksi_meningkat < 30:
        kategori = "Kurang"
    elif total_transaksi_meningkat <= 80:
        kategori = "Cukup"
    else:
        kategori = "Baik"

    print(f"Kategori : {kategori}")


if __name__ == "__main__":
    main()
# ...existing code...