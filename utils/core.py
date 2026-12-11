import json
import os
from datetime import date, datetime

FOLDER_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


class DataTidakDitemukan(Exception):
    """Dilempar ketika data yang dicari (paket, rak, pengguna) tidak ada."""


KESALAHAN_DATA = (ValueError, DataTidakDitemukan, OSError)

def validasi_tidak_kosong(teks):
    teks = teks.strip()
    return teks if teks != "" else None

def validasi_angka(teks, minimum=0):
    try:
        angka = float(teks)
    except ValueError:
        return None
    return angka if angka > minimum else None

def validasi_bulat(teks, minimum=1):
    try:
        angka = int(teks)
    except ValueError:
        return None
    return angka if angka >= minimum else None

def validasi_tanggal(teks):
    try:
        return str(date.fromisoformat(teks.strip()))
    except ValueError:
        return None

def hari_ini():
    return str(date.today())

def waktu_sekarang():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _path(nama):
    return os.path.join(FOLDER_DATA, f"{nama}.json")

def _amankan(nama):
    try:
        os.replace(_path(nama), _path(nama) + ".bak")
    except OSError:
        pass

def periksa_file(nama):
    try:
        with open(_path(nama), "r", encoding="utf-8") as f:
            json.load(f)
        return "ok"
    except FileNotFoundError:
        return "hilang"
    except json.JSONDecodeError:
        _amankan(nama)
        return "rusak"

def baca_json(nama, default):
    try:
        with open(_path(nama), "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        simpan_json(nama, default)
        return default
    except json.JSONDecodeError:
        _amankan(nama)
        simpan_json(nama, default)
        return default

def simpan_json(nama, data):
    try:
        os.makedirs(FOLDER_DATA, exist_ok=True)
        with open(_path(nama), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError as e:
        raise OSError("Data gagal disimpan ke file.") from e
