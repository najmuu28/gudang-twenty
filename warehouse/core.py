import utils

def tambah_paket(daftar_paket, paket):
    daftar_paket.append(paket)
    return utils.simpan_data(daftar_paket)

def cari_paket(daftar_paket, id_paket):
    for paket in daftar_paket:
        if paket["id_paket"].lower() == id_paket.lower():
            return paket
    return None

def update_status(daftar_paket, id_paket, status_baru):
    paket = cari_paket(daftar_paket, id_paket)
    if paket is None:
        return False
    paket["status"] = status_baru
    return utils.simpan_data(daftar_paket)

def proses_paket_keluar(daftar_paket, id_paket):
    paket = cari_paket(daftar_paket, id_paket)
    if paket is None:
        return False, "Paket tidak ditemukan."
    if paket["status"] == "Selesai":
        return False, "Paket sudah selesai diproses."
    if paket["status"] not in ("Diterima", "Disimpan"):
        return False, f"Status paket '{paket['status']}', belum dapat diproses keluar."
    paket["status"] = "Dalam Pengiriman"
    if not utils.simpan_data(daftar_paket):
        return False, "Data gagal disimpan ke file."
    return True, "Paket berhasil diproses keluar (Dalam Pengiriman)."

def hapus_paket(daftar_paket, id_paket):
    paket = cari_paket(daftar_paket, id_paket)
    if paket is None:
        return False
    daftar_paket.remove(paket)
    return utils.simpan_data(daftar_paket)

def id_sudah_ada(daftar_paket, id_paket):
    """Cek keunikan ID paket."""
    return cari_paket(daftar_paket, id_paket) is not None