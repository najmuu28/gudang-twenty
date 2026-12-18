import utils
import auth
import warehouse
import rak
import report

DAFTAR_MENU = (
    ("1", "Tambah Paket"),
    ("2", "Lihat Paket"),
    ("3", "Cari Paket"),
    ("4", "Update Status Paket"),
    ("5", "Proses Paket Keluar"),
    ("6", "Hapus Paket"),
    ("7", "Lihat Rak Gudang"),
    ("8", "Laporan Gudang"),
    ("9", "Kelola Pengguna"),
)

FILE_DATA = ("paket", "pengguna", "rak", "log_aktivitas")

def periksa_semua_file():
    for nama in FILE_DATA:
        utils.tampilkan_status_file(nama, utils.periksa_file(nama))

def tampilkan_menu(pengguna):
    utils.garis()
    print(" PACKAGE WAREHOUSE MANAGEMENT ".center(50, "="))
    print(f" Login: {pengguna['username']} ({pengguna['role']}) ".center(50))
    utils.garis()
    for nomor, nama in DAFTAR_MENU:
        if auth.punya_akses(pengguna["role"], nomor):
            print(f"{nomor}. {nama}")
    print("0. Keluar")
    utils.garis(50, "-")

def jalankan_menu(pilihan, pengguna):
    nomor_valid = {nomor for nomor, _ in DAFTAR_MENU}
    if pilihan == "0":
        print("Program selesai.")
    elif pilihan not in nomor_valid:
        utils.tampilkan_pesan("Pilihan menu tidak valid.", "error")
    elif not auth.punya_akses(pengguna["role"], pilihan):
        utils.tampilkan_pesan("Akses ditolak: menu ini khusus Admin.", "error")
    elif pilihan == "1":
        warehouse.fitur_tambah_paket(pengguna)
    elif pilihan == "2":
        warehouse.fitur_lihat_paket()
    elif pilihan == "3":
        warehouse.fitur_cari_paket()
    elif pilihan == "4":
        warehouse.fitur_update_status(pengguna)
    elif pilihan == "5":
        warehouse.fitur_paket_keluar(pengguna)
    elif pilihan == "6":
        warehouse.fitur_hapus_paket(pengguna)
    elif pilihan == "7":
        rak.fitur_lihat_rak()
    elif pilihan == "8":
        report.fitur_laporan()
    elif pilihan == "9":
        auth.fitur_kelola_pengguna(pengguna)

def jalankan_aplikasi():
    periksa_semua_file()
    pengguna = auth.halaman_login()
    if pengguna is None:
        utils.tampilkan_pesan("Login gagal 3 kali. Program ditutup.", "error")
        return

    while True:
        tampilkan_menu(pengguna)
        pilihan = input("Pilih menu: ").strip()
        jalankan_menu(pilihan, pengguna)
        if pilihan == "0":
            break
        input("\nTekan Enter untuk kembali ke menu...")
