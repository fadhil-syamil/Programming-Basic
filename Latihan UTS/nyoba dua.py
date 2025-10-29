# Sistem Produktivitas Karyawan Sederhana
# Untuk Mahasiswa Semester 1

def sistem_produktivitas_sederhana():
    daftar_karyawan = []
    
    while True:
        print("\n" + "="*40)
        print("   SISTEM PRODUKTIVITAS KARYAWAN")
        print("="*40)
        print("1. Tambah Karyawan")
        print("2. Input Produktivitas Harian")
        print("3. Lihat Laporan Produktivitas")
        print("4. Keluar")
        print("="*40)
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == '1':
            # Tambah karyawan baru
            print("\n--- Tambah Karyawan Baru ---")
            nama = input("Masukkan nama karyawan: ")
            daftar_karyawan.append({
                'nama': nama,
                'jam_kerja': 0,
                'tugas_selesai': 0
            })
            print(f"✅ Karyawan {nama} berhasil ditambahkan!")
            
        elif pilihan == '2':
            # Input data produktivitas
            if len(daftar_karyawan) == 0:
                print("❌ Belum ada karyawan! Silakan tambah karyawan dulu.")
                continue
                
            print("\n--- Input Data Produktivitas ---")
            print("Daftar Karyawan:")
            for i, karyawan in enumerate(daftar_karyawan, 1):
                print(f"{i}. {karyawan['nama']}")
            
            try:
                nomor = int(input("Pilih karyawan (masukkan nomor): ")) - 1
                
                if nomor < 0 or nomor >= len(daftar_karyawan):
                    print("❌ Nomor karyawan tidak valid!")
                    continue
                
                jam_kerja = float(input("Masukkan jam kerja hari ini: "))
                tugas_selesai = int(input("Masukkan jumlah tugas yang diselesaikan: "))
                
                # Update data karyawan
                daftar_karyawan[nomor]['jam_kerja'] += jam_kerja
                daftar_karyawan[nomor]['tugas_selesai'] += tugas_selesai
                
                # Hitung produktivitas hari ini
                if jam_kerja > 0:
                    produktivitas_hari_ini = tugas_selesai / jam_kerja
                    print(f"📊 Produktivitas hari ini: {produktivitas_hari_ini:.2f} tugas per jam")
                
                print("✅ Data berhasil disimpan!")
                
            except ValueError:
                print("❌ Error: Masukkan angka yang valid!")
            except Exception as e:
                print(f"❌ Terjadi error: {e}")
                
        elif pilihan == '3':
            # Tampilkan laporan
            print("\n" + "="*50)
            print("           LAPORAN PRODUKTIVITAS KARYAWAN")
            print("="*50)
            
            if len(daftar_karyawan) == 0:
                print("Belum ada data karyawan!")
                continue
            
            for karyawan in daftar_karyawan:
                total_jam = karyawan['jam_kerja']
                total_tugas = karyawan['tugas_selesai']
                
                if total_jam > 0:
                    produktivitas = total_tugas / total_jam
                else:
                    produktivitas = 0
                
                print(f"\nNama Karyawan: {karyawan['nama']}")
                print(f"Total Jam Kerja: {total_jam} jam")
                print(f"Total Tugas Selesai: {total_tugas} tugas")
                print(f"Rata-rata Produktivitas: {produktivitas:.2f} tugas/jam")
                print("-" * 30)
                
        elif pilihan == '4':
            # Keluar dari program
            print("\nTerima kasih telah menggunakan sistem produktivitas!")
            print("Sampai jumpa! 👋")
            break
            
        else:
            print("❌ Pilihan tidak valid! Silakan pilih 1-4.")

# Jalankan program
print("Selamat datang di Sistem Produktivitas Karyawan!")
sistem_produktivitas_sederhana()