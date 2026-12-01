from features.penjumlahan import penjumlahan
from features.pengurangan import pengurangan
from features.operasi_lain import perkalian, pembagian


def main():
    print("==============================")
    print("       KALKULATOR PYTHON")
    print("==============================")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Keluar")
    print("==============================")

    pilihan = input("Pilih operasi (1-5): ")

    if pilihan == "5":
        print("Terima kasih telah menggunakan kalkulator!")
        return

    if pilihan not in ["1", "2", "3", "4"]:
        print("Pilihan tidak valid!")
        return

    try:
        angka1 = float(input("Masukkan angka pertama: "))
        angka2 = float(input("Masukkan angka kedua: "))

        if pilihan == "1":
            hasil = penjumlahan(angka1, angka2)

        elif pilihan == "2":
            hasil = pengurangan(angka1, angka2)

        elif pilihan == "3":
            hasil = perkalian(angka1, angka2)

        elif pilihan == "4":
            hasil = pembagian(angka1, angka2)

        print("==============================")
        print("Hasil:", hasil)
        print("==============================")

    except ValueError:
        print("Input harus berupa angka!")


if __name__ == "__main__":
    main()
