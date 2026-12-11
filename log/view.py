# ============ VIEW ============
import utils
from log import core

def tampilkan_log_terakhir(jumlah=5):
    data = core.get_semua()
    print("\nAKTIVITAS TERAKHIR")
    utils.garis(50, "-")
    if not data:
        print("(belum ada aktivitas)")
        return
    for entri in reversed(data[-jumlah:]):
        print(f"{entri['waktu']} | {entri['pengguna']:<8} | {entri['aksi']:<8} | {entri['detail']}")
