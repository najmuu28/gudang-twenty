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
