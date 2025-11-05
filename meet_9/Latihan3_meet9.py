# Muhammad Fadhil As-Syamil
# 2502551
# 1A - Rekayasa Perangkat Lunak

print("=" * 50)
print("KALKULATOR SELISIH WAKTU")
print("=" * 50)

def validasi_waktu(jam, menit, detik):
    """Validasi input waktu"""
    if jam < 0 or jam > 23:
        return False, "Jam harus antara 0-23"
    if menit < 0 or menit > 59:
        return False, "Menit harus antara 0-59"
    if detik < 0 or detik > 59:
        return False, "Detik harus antara 0-59"
    return True, ""


def input_waktu(label):
    """Input waktu dengan validasi"""
    while True:
        try:
            print(f"\n{label}:")
            jam = int(input("  Jam (0-23)  : "))
            menit = int(input("  Menit (0-59): "))
            detik = int(input("  Detik (0-59): "))
            
            valid, pesan = validasi_waktu(jam, menit, detik)
            if not valid:
                print(f"❌ Error: {pesan}")
                continue
            
            total_detik = (jam * 3600) + (menit * 60) + detik
            return total_detik, jam, menit, detik
        except ValueError:
            print("❌ Error: Masukkan angka yang valid!")


def konversi_ke_waktu(total_detik):
    """Konversi total detik ke format jam:menit:detik"""
    jam = total_detik // 3600
    sisa = total_detik % 3600
    menit = sisa // 60
    detik = sisa % 60
    return jam, menit, detik


def hitung_selisih(waktu_mulai, waktu_selesai):
    """Hitung selisih waktu (mendukung lintas hari)"""
    selisih = waktu_selesai - waktu_mulai
    
    if selisih < 0:
        selisih += 24 * 3600
    
    jam, menit, detik = konversi_ke_waktu(selisih)
    return jam, menit, detik, selisih


def format_waktu(jam, menit, detik):
    """Format waktu ke string HH:MM:SS"""
    return f"{jam:02d}:{menit:02d}:{detik:02d}"


def tampilkan_hasil(data_mulai, data_selesai, hasil):
    """Tampilkan hasil perhitungan dengan format rapi"""
    print("\n" + "=" * 50)
    print("HASIL PERHITUNGAN")
    print("=" * 50)
    
    jam_m, menit_m, detik_m = data_mulai[1:]
    jam_s, menit_s, detik_s = data_selesai[1:]
    jam_h, menit_h, detik_h, total_detik = hasil
    
    print(f"\n⏰ Waktu Mulai   : {format_waktu(jam_m, menit_m, detik_m)}")
    print(f"⏰ Waktu Selesai : {format_waktu(jam_s, menit_s, detik_s)}")
    print(f"\n⏱️  Selisih Waktu : {format_waktu(jam_h, menit_h, detik_h)}")
    print(f"   ({jam_h} jam, {menit_h} menit, {detik_h} detik)")
    print(f"\n📊 Total Durasi  : {total_detik} detik")
    print(f"   atau {total_detik / 60:.2f} menit")
    print(f"   atau {total_detik / 3600:.2f} jam")
    print("=" * 50)


def main():
    """Fungsi utama program"""
    waktu_mulai = input_waktu("📥 INPUT WAKTU MULAI")
    waktu_selesai = input_waktu("📥 INPUT WAKTU SELESAI")
    
    hasil = hitung_selisih(waktu_mulai[0], waktu_selesai[0])
    tampilkan_hasil(waktu_mulai, waktu_selesai, hasil)
    
    # Tanya apakah ingin menghitung lagi
    print("\n" + "=" * 50)
    ulang = input("Hitung lagi? (y/n): ").lower()
    if ulang == 'y':
        print("\n")
        main()
    else:
        print("\n✅ Terima kasih telah menggunakan program ini!")
        print("=" * 50)


# Jalankan program
if __name__ == "__main__":
    main()