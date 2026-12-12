# ============ VIEW ============
import utils
import warehouse
import log
from report import core

def fitur_laporan():
    statistik = core.hitung_statistik(warehouse.get_semua())
    utils.tampilkan_judul("LAPORAN GUDANG")
    print(f"{'Status':<20} {'Jumlah':>6}")
    utils.garis(30, "-")
    for status, jumlah in statistik["per_status"].items():
        print(f"{status:<20} {jumlah:>6}")
    utils.garis(30, "-")
    print(f"{'TOTAL PAKET':<20} {statistik['total']:>6}")
    print(f"{'TOTAL BERAT (kg)':<20} {statistik['total_berat']:>6}")

    print("\nPAKET PER PENERIMA")
    utils.garis(30, "-")
    if not statistik["per_penerima"]:
        print("(belum ada data)")
    for nama, daftar_id in statistik["per_penerima"].items():
        print(f"{nama:<15} {len(daftar_id)} paket ({', '.join(daftar_id)})")

    log.tampilkan_log_terakhir(5)
