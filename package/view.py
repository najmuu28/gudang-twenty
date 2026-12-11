# ============ VIEW ============
import utils

def tampilkan_detail_paket(paket):
    utils.garis(50, "-")
    print(f"ID Paket       : {paket['id_paket']}")
    print(f"Pengirim       : {paket['nama_pengirim']}")
    print(f"Penerima       : {paket['nama_penerima']}")
    print(f"Alamat Tujuan  : {paket['alamat_tujuan']}")
    print(f"Berat          : {paket['berat']} kg")
    print(f"Tanggal Masuk  : {paket['tanggal_masuk']}")
    print(f"Status         : {paket['status']}")
    print(f"Lokasi Rak     : {paket['rak'] or '-'}")
    print("Riwayat Status :")
    for r in paket["riwayat_status"]:
        print(f"  - {r['waktu']}  {r['status']:<17} oleh {r['oleh']}")
    utils.garis(50, "-")

def tampilkan_baris_paket(paket):
    """Satu baris ringkas untuk tabel daftar paket."""
    print(f"{paket['id_paket']:<10} {paket['nama_penerima']:<15} {paket['berat']:>6}  "
          f"{(paket['rak'] or '-'):<4} {paket['status']}")

def tampilkan_tabel_paket(daftar_paket):
    if len(daftar_paket) == 0:
        utils.tampilkan_pesan("Tidak ada data paket.", "info")
        return
    print(f"{'ID Paket':<10} {'Penerima':<15} {'Berat':>6}  {'Rak':<4} Status")
    utils.garis(55, "-")
    for paket in daftar_paket:
        tampilkan_baris_paket(paket)
    print(f"\nTotal: {len(daftar_paket)} paket")
