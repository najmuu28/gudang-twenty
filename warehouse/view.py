import utils
import package
import rak
from warehouse import core

def fitur_tambah_paket(pengguna):
    utils.tampilkan_judul("TAMBAH PAKET")
    daftar_paket = core.get_semua()

    id_paket = utils.validasi_tidak_kosong(input("ID Paket: "))
    if id_paket is None:
        utils.tampilkan_pesan("ID paket tidak boleh kosong.", "error")
        return
    if core.id_sudah_ada(daftar_paket, id_paket):
        utils.tampilkan_pesan("ID paket sudah digunakan.", "error")
        return

    nama_pengirim = utils.validasi_tidak_kosong(input("Nama Pengirim: "))
    nama_penerima = utils.validasi_tidak_kosong(input("Nama Penerima: "))
    alamat_tujuan = utils.validasi_tidak_kosong(input("Alamat Tujuan: "))
    if None in (nama_pengirim, nama_penerima, alamat_tujuan):
        utils.tampilkan_pesan("Semua isian teks wajib diisi.", "error")
        return

    berat = utils.validasi_angka(input("Berat Paket (kg): "))
    if berat is None:
        utils.tampilkan_pesan("Berat harus berupa angka lebih dari 0.", "error")
        return

    teks_tanggal = input(f"Tanggal Masuk YYYY-MM-DD [kosong = {utils.hari_ini()}]: ").strip()
    tanggal = utils.hari_ini() if teks_tanggal == "" else utils.validasi_tanggal(teks_tanggal)
    if tanggal is None:
        utils.tampilkan_pesan("Format tanggal harus YYYY-MM-DD.", "error")
        return

    paket = package.buat_paket(id_paket, nama_pengirim, nama_penerima, alamat_tujuan,
                               berat, tanggal, pengguna["username"])
    try:
        core.tambah_paket(paket, pengguna["username"])
        utils.tampilkan_pesan("Paket berhasil dicatat.", "sukses")
    except utils.KESALAHAN_DATA as e:
        utils.tampilkan_pesan(str(e), "error")

def fitur_lihat_paket():
    utils.tampilkan_judul("LIHAT PAKET")
    print("1. Semua paket (urut ID)")
    print("2. Filter berdasarkan status")
    print("3. Urutkan berdasarkan berat")
    print("4. Urutkan berdasarkan tanggal masuk")
    pilih = input("Pilih: ").strip()
    daftar_paket = core.get_semua()

    if pilih == "1":
        package.tampilkan_tabel_paket(core.urutkan(daftar_paket, "id"))
    elif pilih == "2":
        for i, s in enumerate(package.DAFTAR_STATUS, 1):
            print(f"  {i}. {s}")
        nomor = utils.validasi_bulat(input("Pilih status: "))
        if nomor is None or nomor > len(package.DAFTAR_STATUS):
            utils.tampilkan_pesan("Pilihan status tidak valid.", "error")
            return
        package.tampilkan_tabel_paket(core.filter_status(daftar_paket, package.DAFTAR_STATUS[nomor - 1]))
    elif pilih == "3":
        package.tampilkan_tabel_paket(core.urutkan(daftar_paket, "berat"))
    elif pilih == "4":
        package.tampilkan_tabel_paket(core.urutkan(daftar_paket, "tanggal"))
    else:
        utils.tampilkan_pesan("Pilihan tidak valid.", "error")

def fitur_cari_paket():
    utils.tampilkan_judul("CARI PAKET")
    print("1. Berdasarkan ID paket")
    print("2. Berdasarkan nama penerima")
    pilih = input("Pilih: ").strip()
    daftar_paket = core.get_semua()

    if pilih == "1":
        paket = core.cari_paket(daftar_paket, input("Masukkan ID Paket: ").strip())
        if paket is None:
            utils.tampilkan_pesan("Paket tidak ditemukan.", "error")
        else:
            package.tampilkan_detail_paket(paket)
    elif pilih == "2":
        hasil = core.cari_by_penerima(daftar_paket, input("Nama penerima: ").strip())
        package.tampilkan_tabel_paket(hasil)
    else:
        utils.tampilkan_pesan("Pilihan tidak valid.", "error")

def fitur_update_status(pengguna):
    utils.tampilkan_judul("UPDATE STATUS PAKET")
    id_paket = input("ID Paket: ").strip()
    paket = core.cari_paket(core.get_semua(), id_paket)
    if paket is None:
        utils.tampilkan_pesan("Paket tidak ditemukan.", "error")
        return

    pilihan_status = package.status_berikutnya(paket["status"])
    if len(pilihan_status) == 0:
        utils.tampilkan_pesan(f"Status '{paket['status']}' sudah final, tidak dapat diubah.", "info")
        return

    print(f"Status saat ini: {paket['status']}")
    for i, s in enumerate(pilihan_status, 1):
        print(f"  {i}. {s}")
    nomor = utils.validasi_bulat(input("Pilih status baru: "))
    if nomor is None or nomor > len(pilihan_status):
        utils.tampilkan_pesan("Pilihan status tidak valid.", "error")
        return
    status_baru = pilihan_status[nomor - 1]

    kode_rak = None
    if status_baru == "Disimpan":
        rak.tampilkan_rak()
        kode_rak = input("Kode rak tujuan: ").strip()

    try:
        core.update_status(paket["id_paket"], status_baru, pengguna["username"], kode_rak)
        utils.tampilkan_pesan(f"Status paket diubah menjadi '{status_baru}'.", "sukses")
    except utils.KESALAHAN_DATA as e:
        utils.tampilkan_pesan(str(e), "error")

def fitur_paket_keluar(pengguna):
    utils.tampilkan_judul("PROSES PAKET KELUAR")
    id_paket = input("ID Paket: ").strip()
    try:
        core.proses_paket_keluar(id_paket, pengguna["username"])
        utils.tampilkan_pesan("Paket berhasil diproses keluar (Dalam Pengiriman).", "sukses")
    except utils.KESALAHAN_DATA as e:
        utils.tampilkan_pesan(str(e), "error")

def fitur_hapus_paket(pengguna):
    utils.tampilkan_judul("HAPUS PAKET")
    id_paket = input("ID Paket: ").strip()
    if input(f"Yakin hapus paket '{id_paket}'? (y/n): ").strip().lower() != "y":
        utils.tampilkan_pesan("Penghapusan dibatalkan.", "info")
        return
    try:
        core.hapus_paket(id_paket, pengguna["username"])
        utils.tampilkan_pesan("Paket berhasil dihapus.", "sukses")
    except utils.KESALAHAN_DATA as e:
        utils.tampilkan_pesan(str(e), "error")
