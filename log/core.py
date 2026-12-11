# ============ CORE ============
import utils

def get_semua():
    return utils.baca_json("log_aktivitas", [])

def catat(pengguna, aksi, detail=""):
    data = get_semua()
    data.append({
        "waktu": utils.waktu_sekarang(),
        "pengguna": pengguna,
        "aksi": aksi,
        "detail": detail,
    })
    utils.simpan_json("log_aktivitas", data)
