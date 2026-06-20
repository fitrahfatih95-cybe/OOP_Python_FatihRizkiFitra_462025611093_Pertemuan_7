# 1. Pembuatan Custom Exception Class
class SaldoMinimalError(Exception):
    "Exception yang dipicu jika penarikan melebihi batas saldo minimal yang diizinkan."
    def __init__(self, pesan="Penarikan gagal! Saldo Anda tidak mencukupi atau melewati batas minimal."):
        self.pesan = pesan
        super().__init__(self.pesan)


# 2. Pembuatan Class Utama (Sistem Transaksi Bank)
class RekeningBank:
    def __init__(self, pemilik, saldo_awal, saldo_minimal=50000):
        self.pemilik = pemilik
        self.saldo = saldo_awal
        self.saldo_minimal = saldo_minimal

    def tarik_tunai(self, jumlah):
        print(self.pemilik, f"mencoba menarik tunai sebesar: Rp{jumlah:,}")
        
        # Validasi logika bisnis
        if jumlah <= 0:
            raise ValueError("Jumlah penarikan harus lebih dari Rp0.")
            
        if self.saldo - jumlah < self.saldo_minimal:
            # Menggunakan kata kunci raise untuk memicu Custom Exception
            raise SaldoMinimalError(
                f"Transaksi Ditolak! Sisa saldo setelah penarikan harus minimal Rp{self.saldo_minimal:,}. "
                f"Saldo Anda saat ini: Rp{self.saldo:,}."
            )
        
        # Jika lolos validasi, kurangi saldo
        self.saldo -= jumlah
        print(f"Penarikan berhasil! Sisa saldo Anda sekarang: Rp{self.saldo:,}\n")


# 3. Implementasi Try-Except-Finally (Simulasi Program)
if __name__ == "__main__":
    print("=== SISTEM VALIDASI TRANSAKSI BANK ===\n")
    
    # Inisialisasi objek akun bank
    # Saldo awal Rp200.000, batas minimal Rp50.000
    akun_user = RekeningBank(pemilik="Fatih", saldo_awal=200000)

    # SIMULASI 1: Penarikan yang valid
    try:
        akun_user.tarik_tunai(100000)
    except (SaldoMinimalError, ValueError) as e:
        print(f"[ERROR] {e}")
    finally:
        print("-> [Sistem] Pemeriksaan transaksi 1 selesai.\n")

    # SIMULASI 2: Penarikan yang melanggar batas saldo minimal (Memicu Custom Exception)
    try:
        # Menarik 80.000 saat saldo tersisa 100.000 akan menyisakan 20.000 (di bawah batas 50.000)
        akun_user.tarik_tunai(80000)
    except SaldoMinimalError as e:
        print(f"[ERROR KUSTOM] {e}")
    except ValueError as e:
        print(f"[ERROR INPUT] {e}")
    finally:
        # Blok yang selalu dieksekusi apa pun yang terjadi
        print("-> [Sistem] Pemeriksaan transaksi 2 selesai.\n")
        
    print("=== PROGRAM SELESAI BERJALAN DENGAN AMAN ===")