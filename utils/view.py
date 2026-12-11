def garis(panjang=50, karakter="="):
    print(karakter * panjang)

def tampilkan_pesan(pesan, jenis="info"):
    simbol = {"info": "[i]", "sukses": "[OK]", "error": "[X]"}
    print(f"{simbol.get(jenis, '[i]')} {pesan}")

def tampilkan_judul(teks):
    garis()
    print(teks.center(50))
    garis()

def tampilkan_status_file(kondisi, jumlah):
    if kondisi == "ok":
        tampilkan_pesan(f"Data dimuat: {jumlah} paket.", "info")
    elif kondisi == "baru":
        tampilkan_pesan("File data belum ada, dibuat file baru.", "info")
    else:
        tampilkan_pesan("File data rusak! Disimpan sebagai paket.json.bak, mulai dari data kosong.", "error")