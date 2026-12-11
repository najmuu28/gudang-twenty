# ============ VIEW ============
import utils
from rak import core

def tampilkan_rak():
    data_rak = core.get_rak()
    print(f"{'Rak':<5} {'Terisi':<8} Isi")
    utils.garis(50, "-")
    for kode, info in data_rak.items():
        terisi = f"{len(info['isi'])}/{info['kapasitas']}"
        isi = ", ".join(info["isi"]) if info["isi"] else "-"
        print(f"{kode:<5} {terisi:<8} {isi}")

def fitur_lihat_rak():
    utils.tampilkan_judul("RAK GUDANG")
    tampilkan_rak()
