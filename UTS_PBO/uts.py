class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
        self.nilai_tugas = 0
        self.nilai_uts = 0
        self.nilai_uas = 0
        self.nilai_akhir = 0.0
        self.status = "Tidak Lulus"

    def hitung_nilai_akhir(self):
        # Bobot nilai: Tugas 30%, UTS 35%, UAS 35%
        self.nilai_akhir = (self.nilai_tugas * 0.3) + (self.nilai_uts * 0.35) + (self.nilai_uas * 0.35)
        
        # Menentukan status kelulusan (KKM: 60)
        if self.nilai_akhir >= 60:
            self.status = "Lulus"
        else:
            self.status = "Tidak Lulus"


class SistemManajemenNilai:
    def __init__(self):
        self.daftar_mahasiswa = []

    def tambah_mahasiswa(self):
        print("\n--- Tambah Data Mahasiswa ---")
        nama = input("Masukkan Nama: ")
        nim = input("Masukkan NIM: ")
        
        # Validasi jika NIM sudah ada
        for mhs in self.daftar_mahasiswa:
            if mhs.nim == nim:
                print("❌ Gagal: Mahasiswa dengan NIM tersebut sudah terdaftar!")
                return

        mahasiswa_baru = Mahasiswa(nama, nim)
        
        try:
            mahasiswa_baru.nilai_tugas = float(input("Masukkan Nilai Tugas: "))
            mahasiswa_baru.nilai_uts = float(input("Masukkan Nilai UTS: "))
            mahasiswa_baru.nilai_uas = float(input("Masukkan Nilai UAS: "))
        except ValueError:
            print("❌ Input salah! Nilai harus berupa angka.")
            return

        mahasiswa_baru.hitung_nilai_akhir()
        self.daftar_mahasiswa.append(mahasiswa_baru)
        print(f"✅ Data mahasiswa {nama} berhasil ditambahkan!")

    def tampilkan_semua_mahasiswa(self):
        print("\n=================================== DAFTAR NILAI MAHASISWA ===================================")
        if not self.daftar_mahasiswa:
            print("TIDAK ADA DATA MAHASISWA.")
            print("==============================================================================================")
            return

        # Header Tabel
        print(f"{'NIM':<15} | {'Nama':<25} | {'Tugas':<7} | {'UTS':<7} | {'UAS':<7} | {'Nilai Akhir':<12} | {'Status':<10}")
        print("-" * 94)
        
        for mhs in self.daftar_mahasiswa:
            print(f"{mhs.nim:<15} | {mhs.nama:<25} | {mhs.nilai_tugas:<7.2f} | {mhs.nilai_uts:<7.2f} | {mhs.nilai_uas:<7.2f} | {mhs.nilai_akhir:<12.2f} | {mhs.status:<10}")
        print("==============================================================================================")


def main():
    sistem = SistemManajemenNilai()
    
    while True:
        print("\n>>> MENU UTAMA SISTEM MANAJEMEN NILAI <<<")
        print("1. Tambah Data Mahasiswa & Nilai")
        print("2. Tampilkan Semua Data Nilai")
        print("3. Keluar")
        
        pilihan = input("Pilih menu (1/2/3): ")
        
        if pilihan == '1':
            sistem.tambah_mahasiswa()
        elif pilihan == '2':
            sistem.tampilkan_semua_mahasiswa()
        elif pilihan == '3':
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("❌ Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()