import menu_utama

if __name__ == "__main__":
    try:
        menu_utama.jalankan_aplikasi()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
