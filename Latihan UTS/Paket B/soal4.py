# ...existing code...
def main():
    print("--- Rekapitulasi Pendapatan Harian ---")
    # input jumlah produk (validasi > 0)
    while True:
        try:
            jumlah = int(input("Masukkan jumlah produk: "))
            if jumlah > 0:
                break
            else:
                print("Masukkan angka lebih dari 0.")
        except ValueError:
            print("Masukkan angka bulat yang valid.")

    total_pendapatan = 0
    produk_tertinggi = ""
    penjualan_tertinggi = -1

    for i in range(1, jumlah + 1):
        print(f"\n-- Produk ke-{i} --")
        nama = input("Nama: ").strip()
        while True:
            try:
                penjualan = int(input("Total Penjualan: "))
                if penjualan >= 0:
                    break
                else:
                    print("Nilai penjualan tidak boleh negatif.")
            except ValueError:
                print("Masukkan angka bulat yang valid untuk penjualan.")

        total_pendapatan += penjualan
        if penjualan > penjualan_tertinggi:
            penjualan_tertinggi = penjualan
            produk_tertinggi = nama

    rata_rata = total_pendapatan / jumlah

    print("\n--- Laporan Pendapatan Harian ---")
    print(f"Total Pendapatan Seluruh Produk: Rp {total_pendapatan}")
    print(f"Rata-rata Pendapatan: Rp {rata_rata:.2f}")
    print(f"Produk dengan Penjualan Tertinggi: {produk_tertinggi}")


if __name__ == "__main__":
    main()
# ...existing code...