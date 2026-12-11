# ============ CORE ============
import utils

# Tuple: daftar status yang tetap
DAFTAR_STATUS = ("Diterima", "Disimpan", "Dalam Pengiriman", "Selesai")

# Dictionary berisi tuple: aturan perpindahan status yang diizinkan
ALUR_STATUS = {
    "Diterima": ("Disimpan", "Dalam Pengiriman"),
    "Disimpan": ("Dalam Pengiriman",),
    "Dalam Pengiriman": ("Selesai",),
    "Selesai": (),
}

def buat_paket(id_paket, nama_pengirim, nama_penerima, alamat_tujuan, berat, tanggal_masuk, oleh):
    """Membuat dictionary paket baru. 'riwayat_status' adalah list of dict (bersarang)."""
    return {
        "id_paket": id_paket,
        "nama_pengirim": nama_pengirim,
        "nama_penerima": nama_penerima,
        "alamat_tujuan": alamat_tujuan,
        "berat": berat,
        "tanggal_masuk": tanggal_masuk,
        "status": "Diterima",
        "rak": None,
        "riwayat_status": [
            {"status": "Diterima", "waktu": utils.waktu_sekarang(), "oleh": oleh}
        ],
    }

def status_berikutnya(status):
    return ALUR_STATUS.get(status, ())

def boleh_ubah_status(status_lama, status_baru):
    return status_baru in status_berikutnya(status_lama)

def tambah_riwayat(paket, status, oleh):
    paket["riwayat_status"].append(
        {"status": status, "waktu": utils.waktu_sekarang(), "oleh": oleh}
    )
