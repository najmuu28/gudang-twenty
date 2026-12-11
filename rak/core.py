# ============ CORE ============
import utils

# dict -> dict -> list : collection bersarang
DEFAULT_RAK = {
    "A1": {"kapasitas": 3, "isi": []},
    "A2": {"kapasitas": 3, "isi": []},
    "B1": {"kapasitas": 5, "isi": []},
}

def get_rak():
    return utils.baca_json("rak", DEFAULT_RAK)

def _simpan(data_rak):
    utils.simpan_json("rak", data_rak)

def sisa_kapasitas(info_rak):
    return info_rak["kapasitas"] - len(info_rak["isi"])

def tempatkan(kode_rak, id_paket):
    data_rak = get_rak()
    kode = kode_rak.strip().upper()
    if kode not in data_rak:
        raise utils.DataTidakDitemukan("Kode rak tidak ditemukan.")
    if sisa_kapasitas(data_rak[kode]) <= 0:
        raise ValueError(f"Rak {kode} sudah penuh.")
    data_rak[kode]["isi"].append(id_paket)
    _simpan(data_rak)
    return kode

def keluarkan(id_paket):
    data_rak = get_rak()
    for kode, info in data_rak.items():
        if id_paket in info["isi"]:
            info["isi"].remove(id_paket)
            _simpan(data_rak)
            return kode
    return None
