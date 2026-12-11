import utils
import package

def tampilkan_semua_paket(daftar_paket):
    if len(daftar_paket) == 0:
        utils.tampilkan_pesan("Belum ada data paket.", "info")
        return
    print(f"{'ID Paket':<10} {'Penerima':<15} {'Berat':<6} {'Status'}")
    utils.garis(50, "-")
    for paket in daftar_paket:
        package.tampilkan_baris_paket(paket)
    print(f"\nTotal: {len(daftar_paket)} paket")