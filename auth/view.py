import utils
from auth import core

MAKS_PERCOBAAN = 3

def halaman_login():
    utils.tampilkan_judul("LOGIN PWMS")
    for percobaan in range(1, MAKS_PERCOBAAN + 1):
        username = input("Username: ").strip()
        password = input("Password: ")
        pengguna = core.login(username, password)
        if pengguna is not None:
            utils.tampilkan_pesan(f"Selamat datang, {pengguna['username']} ({pengguna['role']}).", "sukses")
            return pengguna
        utils.tampilkan_pesan(f"Username/password salah ({percobaan}/{MAKS_PERCOBAAN}).", "error")
    return None

def tampilkan_daftar_pengguna():
    print(f"{'Username':<15} Role")
    utils.garis(30, "-")
    for p in core.get_semua():
        print(f"{p['username']:<15} {p['role']}")

def fitur_kelola_pengguna(pengguna_aktif):
    oleh = pengguna_aktif["username"]
    while True:
        utils.tampilkan_judul("KELOLA PENGGUNA")
        print("1. Lihat pengguna")
        print("2. Tambah pengguna")
        print("3. Hapus pengguna")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tampilkan_daftar_pengguna()
        elif pilih == "2":
            username = utils.validasi_tidak_kosong(input("Username baru: "))
            password = input("Password (min. 6 karakter): ")
            for i, r in enumerate(core.ROLE, 1):
                print(f"  {i}. {r}")
            nomor = utils.validasi_bulat(input("Pilih role: "))
            if username is None or nomor is None or nomor > len(core.ROLE):
                utils.tampilkan_pesan("Isian tidak valid.", "error")
                continue
            try:
                core.tambah_pengguna(username, password, core.ROLE[nomor - 1], oleh)
                utils.tampilkan_pesan("Pengguna berhasil ditambahkan.", "sukses")
            except utils.KESALAHAN_DATA as e:
                utils.tampilkan_pesan(str(e), "error")
        elif pilih == "3":
            tampilkan_daftar_pengguna()
            try:
                core.hapus_pengguna(input("Username yang dihapus: ").strip(), oleh)
                utils.tampilkan_pesan("Pengguna berhasil dihapus.", "sukses")
            except utils.KESALAHAN_DATA as e:
                utils.tampilkan_pesan(str(e), "error")
        elif pilih == "0":
            break
        else:
            utils.tampilkan_pesan("Pilihan tidak valid.", "error")
