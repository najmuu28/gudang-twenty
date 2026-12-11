import utils
import package
import rak
import log

STATUS_LEPAS_RAK = ("Dalam Pengiriman", "Selesai")

def get_semua():
    return utils.baca_json("paket", [])

def _simpan(daftar_paket):
    utils.simpan_json("paket", daftar_paket)

def cari_paket(daftar_paket, id_paket):
    for paket in daftar_paket:
        if paket["id_paket"].lower() == id_paket.lower():
            return paket
    return None

def cari_by_penerima(daftar_paket, kata_kunci):
    return [p for p in daftar_paket if kata_kunci.lower() in p["nama_penerima"].lower()]

def id_sudah_ada(daftar_paket, id_paket):
    kumpulan_id = {p["id_paket"].lower() for p in daftar_paket}      # set
    return id_paket.lower() in kumpulan_id

def filter_status(daftar_paket, status):
    return [p for p in daftar_paket if p["status"] == status]

def urutkan(daftar_paket, kunci):
    """kunci: 'id' / 'berat' / 'tanggal'."""
    fungsi_kunci = {
        "id": lambda p: p["id_paket"].lower(),
        "berat": lambda p: p["berat"],
        "tanggal": lambda p: p["tanggal_masuk"],
    }
    return sorted(daftar_paket, key=fungsi_kunci[kunci])

def _ambil(daftar_paket, id_paket):
    paket = cari_paket(daftar_paket, id_paket)
    if paket is None:
        raise utils.DataTidakDitemukan("Paket tidak ditemukan.")
    return paket

def _lepas_dari_rak(paket):
    if paket["rak"]:
        rak.keluarkan(paket["id_paket"])
        paket["rak"] = None

def tambah_paket(paket, oleh):
    daftar_paket = get_semua()
    if id_sudah_ada(daftar_paket, paket["id_paket"]):
        raise ValueError("ID paket sudah digunakan.")
    daftar_paket.append(paket)
    _simpan(daftar_paket)
    log.catat(oleh, "TAMBAH", f"Paket {paket['id_paket']} masuk gudang")

def update_status(id_paket, status_baru, oleh, kode_rak=None):
    daftar_paket = get_semua()
    paket = _ambil(daftar_paket, id_paket)

    if not package.boleh_ubah_status(paket["status"], status_baru):
        raise ValueError(f"Status '{paket['status']}' tidak dapat langsung diubah ke '{status_baru}'.")

    if status_baru == "Disimpan":
        if not kode_rak:
            raise ValueError("Paket yang disimpan harus ditempatkan di rak.")
        paket["rak"] = rak.tempatkan(kode_rak, paket["id_paket"])
    elif status_baru in STATUS_LEPAS_RAK:
        _lepas_dari_rak(paket)

    paket["status"] = status_baru
    package.tambah_riwayat(paket, status_baru, oleh)
    _simpan(daftar_paket)
    log.catat(oleh, "STATUS", f"{paket['id_paket']} -> {status_baru}")

def proses_paket_keluar(id_paket, oleh):
    daftar_paket = get_semua()
    paket = _ambil(daftar_paket, id_paket)

    if paket["status"] == "Selesai":
        raise ValueError("Paket sudah selesai diproses.")
    if paket["status"] not in ("Diterima", "Disimpan"):
        raise ValueError(f"Status paket '{paket['status']}', belum dapat diproses keluar.")

    _lepas_dari_rak(paket)
    paket["status"] = "Dalam Pengiriman"
    package.tambah_riwayat(paket, "Dalam Pengiriman", oleh)
    _simpan(daftar_paket)
    log.catat(oleh, "KELUAR", f"{paket['id_paket']} diproses keluar")

def hapus_paket(id_paket, oleh):
    daftar_paket = get_semua()
    paket = _ambil(daftar_paket, id_paket)
    _lepas_dari_rak(paket)
    daftar_paket.remove(paket)
    _simpan(daftar_paket)
    log.catat(oleh, "HAPUS", f"Paket {paket['id_paket']} dihapus")
