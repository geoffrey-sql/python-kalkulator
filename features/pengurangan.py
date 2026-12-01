
def kurang(a: float, b: float) -> float:
    """Mengembalikan hasil pengurangan a dikurangi b."""
    return a - b


def jalankan_pengurangan() -> None:
    """Menjalankan fitur pengurangan secara interaktif di terminal."""
    print("\n=== Fitur Pengurangan ===")
    try:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
        hasil = kurang(a, b)
        print(f"Hasil: {a} - {b} = {hasil}")
    except ValueError:
        print("Input tidak valid! Harap masukkan angka.")


if __name__ == "__main__":
    jalankan_pengurangan()
