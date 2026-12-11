def garis(panjang=50, karakter="="):
    print(karakter * panjang)

def tampilkan_pesan(pesan, jenis="info"):
    """jenis: info / sukses / error"""
    simbol = {"info": "[i]", "sukses": "[OK]", "error": "[X]"}
    print(f"{simbol.get(jenis, '[i]')} {pesan}")

def tampilkan_judul(teks):
    garis()
    print(teks.center(50))
    garis()

def tampilkan_status_file(nama, kondisi):
    """Menampilkan hasil pemeriksaan satu file JSON saat program dimulai."""
    if kondisi == "ok":
        tampilkan_pesan(f"{nama}.json : OK", "info")
    elif kondisi == "hilang":
        tampilkan_pesan(f"{nama}.json : belum ada, akan dibuat otomatis.", "info")
    else:
        tampilkan_pesan(f"{nama}.json : RUSAK! Disimpan sebagai .bak, dibuat ulang.", "error")
