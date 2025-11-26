class InventorySystem:
    def __init__(self):
        self.inventory = []
    
    # ==================== SOAL NOMOR 1 ====================
    # Fitur untuk menginputkan barang ke gudang
    # Input: Kode Barang, Nama Barang, Stok Barang
    # Jumlah barang yang diinputkan dinamis sesuai kebutuhan
    # ======================================================
    def input_barang(self):
        """Input barang ke gudang"""
        print("\n" + "="*50)
        try:
            jumlah_jenis = int(input("Masukkan jumlah jenis barang: "))
            
            for i in range(jumlah_jenis):
                print(f"\nData barang ke-{i+1}")
                nama = input("Nama barang\t: ")
                kode = input("Kode barang\t: ")
                stok = int(input("Jumlah stok\t: "))
                
                self.inventory.append({
                    'kode': kode,
                    'nama': nama,
                    'stok': stok
                })
            
            print(f"\nBerhasil menambahkan {jumlah_jenis} jenis barang ke inventory!")
        except ValueError:
            print("Error: Input harus berupa angka yang valid!")
    
    # ==================== SOAL NOMOR 2 ====================
    # Fitur untuk menampilkan daftar barang yang ada di gudang
    # Apabila barang belum ada yang diinput, sistem akan 
    # memberikan notifikasi 'tidak ada barang'
    # ======================================================
    def tampilkan_daftar_barang(self):
        """Menampilkan daftar barang di gudang"""
        print("\n" + "="*50)
        print("=== DAFTAR BARANG DI GUDANG ===")
        
        if not self.inventory:
            print("Belum ada data barang.")
        else:
            for idx, item in enumerate(self.inventory):
                print(f"[{idx}] Kode: {item['kode']}, Nama: {item['nama']}, Stok: {item['stok']}")
    
    # ==================== SOAL NOMOR 3 ====================
    # Manajer gudang terkadang ingin mengetahui barang dan jumlah stoknya
    # Untuk memudahkan manajer, sistem dapat mengurutkan barang
    # dari jumlah stok paling sedikit ke stok terbanyak
    # ======================================================
    def urutkan_barang(self):
        """Mengurutkan barang dari stok paling sedikit ke terbanyak"""
        print("\n" + "="*50)
        if not self.inventory:
            print("Belum ada data barang untuk diurutkan.")
            return
        
        # Mengurutkan berdasarkan stok (ascending)
        sorted_inventory = sorted(self.inventory, key=lambda x: x['stok'])
        
        print("=== DAFTAR BARANG DI GUDANG YANG TELAH TERURUT ===")
        for idx, item in enumerate(sorted_inventory):
            print(f"[{idx}] Kode: {item['kode']}, Nama: {item['nama']}, Stok: {item['stok']}")
    
    # ==================== SOAL NOMOR 4 ====================
    # Selain itu, baik petugas gudang juga perlu dapat mencari 
    # barang yang ada di dalam gudang dengan pencarian 
    # berdasarkan nama barang
    # ======================================================
    def cari_barang(self):
        """Mencari barang berdasarkan nama"""
        print("\n" + "="*50)
        nama_cari = input("Input nama barang: ")
        
        # Mencari barang dengan nama yang sesuai (case-insensitive)
        found = False
        for item in self.inventory:
            if item['nama'].lower() == nama_cari.lower():
                print(f"Barang ditemukan: Kode {item['kode']}, Nama {item['nama']}, Stok {item['stok']}")
                found = True
                break
        
        if not found:
            print("Maaf, barang tidak ada pada inventory kami")
    
    # ==================== SOAL NOMOR 5 ====================
    # Manajer perlu memantau barang yang stoknya mulai menipis 
    # atau sudah kritis. Sehingga laporan dibuat untuk menampilkan 
    # barang dengan stok tertentu sesuai inputan dari User
    # ======================================================
    def laporan_stok_kritis(self):
        """Menampilkan laporan barang dengan stok kritis"""
        print("\n" + "="*50)
        try:
            batas_minimum = int(input("Masukkan batas minimum stok: "))
            
            print(f"\n=== LAPORAN BARANG KRITIS (stok < {batas_minimum}) ===")
            
            barang_kritis = [item for item in self.inventory if item['stok'] < batas_minimum]
            
            if not barang_kritis:
                print(f"Tidak ada barang dengan stok di bawah batas minimum.")
                print(f"Jumlah barang kritis: 0")
            else:
                for item in barang_kritis:
                    print(f"Kode: {item['kode']}, Nama: {item['nama']}, Stok: {item['stok']}")
                print(f"Jumlah barang kritis: {len(barang_kritis)}")
        except ValueError:
            print("Error: Batas minimum harus berupa angka!")


def main():
    system = InventorySystem()
    
    while True:
        print("\n" + "="*50)
        print("SISTEM INVENTORI GUDANG PT ElCit")
        print("="*50)
        print("1. Input Barang ke Gudang")
        print("2. Tampilkan Daftar Barang")
        print("3. Urutkan Barang Berdasarkan Stok (Terkecil ke Terbesar)")
        print("4. Cari Barang Berdasarkan Nama")
        print("5. Laporan Barang Stok Kritis")
        print("6. Keluar")
        print("="*50)
        
        try:
            pilihan = input("Pilih menu (1-6): ")
            
            if pilihan == '1':
                system.input_barang()
            elif pilihan == '2':
                system.tampilkan_daftar_barang()
            elif pilihan == '3':
                system.urutkan_barang()
            elif pilihan == '4':
                system.cari_barang()
            elif pilihan == '5':
                system.laporan_stok_kritis()
            elif pilihan == '6':
                print("\nTerima kasih telah menggunakan Sistem Inventori Gudang!")
                break
            else:
                print("\nPilihan tidak valid! Silakan pilih menu 1-6.")
        except KeyboardInterrupt:
            print("\n\nProgram dihentikan oleh user.")
            break
        except Exception as e:
            print(f"\nTerjadi error: {e}")


if __name__ == "__main__":
    main()