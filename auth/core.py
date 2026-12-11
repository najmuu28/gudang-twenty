
import hashlib
import utils
import log

ROLE = ("Admin", "Petugas")                          

AKSES_MENU = {
    "Admin": {"1", "2", "3", "4", "5", "6", "7", "8", "9"},
    "Petugas": {"1", "2", "3", "4", "5", "7", "8"},
}

def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

DEFAULT_PENGGUNA = [
    {"username": "admin", "password": hash_password("admin123"), "role": "Admin"},
    {"username": "petugas1", "password": hash_password("petugas123"), "role": "Petugas"},
]

def get_semua():
    return utils.baca_json("pengguna", DEFAULT_PENGGUNA)

def login(username, password):
    for p in get_semua():
        if p["username"] == username and p["password"] == hash_password(password):
            log.catat(username, "LOGIN")
            return {"username": p["username"], "role": p["role"]}
    return None

def punya_akses(role, pilihan_menu):
    return pilihan_menu in AKSES_MENU.get(role, set())

def tambah_pengguna(username, password, role, oleh):
    daftar = get_semua()
    kumpulan_username = {p["username"].lower() for p in daftar}      # set
    if username.lower() in kumpulan_username:
        raise ValueError("Username sudah digunakan.")
    if " " in username:
        raise ValueError("Username tidak boleh mengandung spasi.")
    if len(password) < 6:
        raise ValueError("Password minimal 6 karakter.")
    if role not in ROLE:
        raise ValueError("Role tidak valid.")
    daftar.append({"username": username, "password": hash_password(password), "role": role})
    utils.simpan_json("pengguna", daftar)
    log.catat(oleh, "USER+", f"Pengguna {username} ({role}) ditambahkan")

def hapus_pengguna(username, oleh):
    daftar = get_semua()
    target = None
    for p in daftar:
        if p["username"].lower() == username.lower():
            target = p
    if target is None:
        raise utils.DataTidakDitemukan("Pengguna tidak ditemukan.")
    if target["username"] == oleh:
        raise ValueError("Tidak dapat menghapus akun yang sedang dipakai.")
    jumlah_admin = len([p for p in daftar if p["role"] == "Admin"])
    if target["role"] == "Admin" and jumlah_admin <= 1:
        raise ValueError("Admin terakhir tidak boleh dihapus.")
    daftar.remove(target)
    utils.simpan_json("pengguna", daftar)
    log.catat(oleh, "USER-", f"Pengguna {target['username']} dihapus")
