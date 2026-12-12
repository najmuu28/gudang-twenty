# ============ CORE ============
import package

def hitung_statistik(daftar_paket):
    per_status = {status: 0 for status in package.DAFTAR_STATUS}
    per_penerima = {}
    total_berat = 0.0

    for paket in daftar_paket:
        if paket["status"] in per_status:
            per_status[paket["status"]] += 1
        per_penerima.setdefault(paket["nama_penerima"], []).append(paket["id_paket"])
        total_berat += paket["berat"]

    return {
        "per_status": per_status,
        "per_penerima": per_penerima,
        "total": len(daftar_paket),
        "total_berat": round(total_berat, 2),
    }
