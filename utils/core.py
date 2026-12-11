import json
import os

PATH_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "data", "paket.json")

def validasi_tidak_kosong(teks, label="Input"):
    teks = teks.strip()
    if teks == "":
        return None
    return teks

def validasi_angka(teks, minimum=0):
    try:
        angka = float(teks)
    except ValueError:
        return None
    if angka <= minimum:
        return None
    return angka

def baca_data():
    try:
        with open(PATH_DATA, "r", encoding="utf-8") as f:
            return json.load(f), "ok"
    except FileNotFoundError:
        simpan_data([])
        return [], "baru"
    except json.JSONDecodeError:
        try:
            os.replace(PATH_DATA, PATH_DATA + ".bak")
        except OSError:
            pass
        return [], "rusak"

def simpan_data(daftar_paket):
    try:
        os.makedirs(os.path.dirname(PATH_DATA), exist_ok=True)
        with open(PATH_DATA, "w", encoding="utf-8") as f:
            json.dump(daftar_paket, f, indent=2, ensure_ascii=False)
        return True
    except OSError:
        return False