"""
SIPLAB - Sistem Inventaris Perangkat Laboratorium
Aplikasi konsol Python 3 tanpa library tambahan.

Peta 7 materi:
Pekan 9  : perulangan dan menu                 -> main(), menu_stok()
Pekan 10 : tipe data, casting, bitwise         -> input_angka(), ubah_status()
Pekan 11 : variabel dinamis dan debugging      -> menu_debug(), catat()
Pekan 12 : list, string, dan I/O               -> db, tampilkan_data()
Pekan 13 : Linear Search dan Sorting           -> cari_data(), bubble_sort(), selection_sort()
Pekan 14 : fungsi, parameter, return           -> tambah_data(), hitung_nilai_buku()
Pekan 15 : rekursi dan array 2D                -> susut_rekursif(), menu_stok()
"""

TAHUN = 2026
RATE_SUSUT = 0.20

LAB = ["Jaringan", "Multimedia", "Pemrograman"]
KATEGORI = ["PC", "Monitor", "Router", "Proyektor"]

# Bit status: AKTIF=1, DIPINJAM=2, RUSAK=4, SERVIS=8
AKTIF, DIPINJAM, RUSAK, SERVIS = 1, 2, 4, 8
DEBUG = False


def catat(pesan):
    """Pesan hanya ditampilkan saat mode debug aktif."""
    if DEBUG:
        print("[DEBUG]", pesan)


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            nilai = int(input(pesan))
            if minimum <= nilai <= maksimum:
                return nilai
            print(f"Masukkan angka {minimum}-{maksimum}.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")


def format_rupiah(nilai):
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")


def buat_database():
    # List berisi dictionary: setiap perangkat disimpan sebagai satu data.
    return [
        {"kode": "PC-001", "nama": "PC Laboratorium", "kategori": 0,
         "lab": 2, "harga": 8500000, "tahun": 2022, "jumlah": 20,
         "status": AKTIF},
        {"kode": "MON-001", "nama": "Monitor LG", "kategori": 1,
         "lab": 2, "harga": 1750000, "tahun": 2023, "jumlah": 15,
         "status": AKTIF},
        {"kode": "RTR-001", "nama": "Router Mikrotik", "kategori": 2,
         "lab": 0, "harga": 3250000, "tahun": 2024, "jumlah": 4,
         "status": AKTIF | DIPINJAM},
        {"kode": "PRJ-001", "nama": "Proyektor Epson", "kategori": 3,
         "lab": 1, "harga": 5990000, "tahun": 2021, "jumlah": 2,
         "status": AKTIF | RUSAK | SERVIS},
    ]


def tampilkan_data(db):
    print("\nDAFTAR INVENTARIS")
    print("-" * 94)
    print(f"{'Kode':<9} {'Nama':<22} {'Kategori':<12} {'Lab':<14} "
          f"{'Harga':>14} {'Tahun':>6} {'Stok':>5} {'Status':>8}")
    print("-" * 94)
    for d in db:
        status = "Aktif" if d["status"] & AKTIF else "Nonaktif"
        if d["status"] & RUSAK:
            status = "Rusak"
        elif d["status"] & DIPINJAM:
            status = "Dipinjam"
        print(f"{d['kode']:<9} {d['nama']:<22} "
              f"{KATEGORI[d['kategori']]:<12} {LAB[d['lab']]:<14} "
              f"{format_rupiah(d['harga']):>14} {d['tahun']:>6} "
              f"{d['jumlah']:>5} {status:>8}")
    print("-" * 94)


def tambah_data(db):
    print("\nTAMBAH PERANGKAT")
    nama = input("Nama perangkat: ").strip()
    if len(nama) < 3:
        print("Nama minimal 3 karakter.")
        return

    for i, nama_lab in enumerate(KATEGORI, start=1):
        print(f"{i}. {nama_lab}")
    kategori = input_angka("Pilih kategori: ", 1, len(KATEGORI)) - 1

    for i, nama_lab in enumerate(LAB, start=1):
        print(f"{i}. {nama_lab}")
    lab = input_angka("Pilih lab: ", 1, len(LAB)) - 1

    harga = input_angka("Harga per unit (rupiah): ", 1, 2_147_483_647)
    tahun = input_angka("Tahun pembelian (2000-2026): ", 2000, TAHUN)
    jumlah = input_angka("Jumlah unit (1-255): ", 1, 255)

    kode_awal = ["PC", "MON", "RTR", "PRJ"][kategori]
    nomor = sum(1 for d in db if d["kategori"] == kategori) + 1
    kode = f"{kode_awal}-{nomor:03d}"

    data_baru = {"kode": kode, "nama": nama, "kategori": kategori,
                 "lab": lab, "harga": harga, "tahun": tahun,
                 "jumlah": jumlah, "status": AKTIF}
    db.append(data_baru)
    catat(f"Data {kode} ditambahkan.")
    print(f"Data berhasil ditambahkan dengan kode {kode}.")


def cari_data(db):
    kata = input("Masukkan nama/kode yang dicari: ").strip().lower()
    hasil = []
    perbandingan = 0
    # Linear Search: periksa data satu per satu.
    for d in db:
        perbandingan += 1
        if kata in d["nama"].lower() or kata == d["kode"].lower():
            hasil.append(d)

    if hasil:
        print(f"Ditemukan {len(hasil)} data ({perbandingan} perbandingan):")
        tampilkan_data(hasil)
    else:
        print(f"Data tidak ditemukan ({perbandingan} perbandingan).")


def bubble_sort(db):
    # Bubble Sort berdasarkan harga, dari termurah.
    data = db.copy()
    for i in range(len(data) - 1):
        tukar = False
        for j in range(len(data) - 1 - i):
            if data[j]["harga"] > data[j + 1]["harga"]:
                data[j], data[j + 1] = data[j + 1], data[j]
                tukar = True
        if not tukar:
            break
    return data


def selection_sort(db):
    # Selection Sort berdasarkan nama, urutan A-Z.
    data = db.copy()
    for i in range(len(data) - 1):
        terkecil = i
        for j in range(i + 1, len(data)):
            if data[j]["nama"].lower() < data[terkecil]["nama"].lower():
                terkecil = j
        data[i], data[terkecil] = data[terkecil], data[i]
    return data


def ubah_status(db):
    kode = input("Kode perangkat: ").strip().upper()
    for d in db:
        if d["kode"] == kode:
            print("1. Tandai dipinjam")
            print("2. Tandai dikembalikan")
            print("3. Tandai rusak")
            pilih = input_angka("Pilih: ", 1, 3)
            status_lama = d["status"]

            if pilih == 1:
                if status_lama & AKTIF and not status_lama & (RUSAK | SERVIS | DIPINJAM):
                    d["status"] |= DIPINJAM
                else:
                    print("Perangkat tidak memenuhi syarat untuk dipinjam.")
            elif pilih == 2:
                d["status"] &= ~DIPINJAM
            else:
                d["status"] = (d["status"] | RUSAK | SERVIS) & ~DIPINJAM

            catat(f"Status {kode}: {status_lama} -> {d['status']}")
            print("Status berhasil diperbarui.")
            return
    print("Kode tidak ditemukan.")


def susut_rekursif(harga, umur):
    """Menghitung nilai buku; umur 0 merupakan base case."""
    if umur <= 0:
        return harga
    return susut_rekursif(harga, umur - 1) * (1 - RATE_SUSUT)


def hitung_nilai_buku(d):
    umur = TAHUN - d["tahun"]
    return susut_rekursif(d["harga"], umur) * d["jumlah"]


def menu_nilai_buku(db):
    total = 0
    print("\nNILAI BUKU PERANGKAT")
    for d in db:
        nilai = hitung_nilai_buku(d)
        total += nilai
        print(f"{d['kode']:<9} {d['nama']:<22} "
              f"{format_rupiah(nilai)}")
    print("-" * 45)
    print("Total nilai buku:", format_rupiah(total))


def menu_stok(db):
    # Matriks 2D: baris = lab, kolom = kategori.
    stok = [[0 for _ in KATEGORI] for _ in LAB]
    for d in db:
        stok[d["lab"]][d["kategori"]] += d["jumlah"]

    print("\nSTOK PER LAB")
    print(f"{'Lab':<16}" + "".join(f"{k:>13}" for k in KATEGORI))
    for i in range(len(LAB)):
        print(f"{LAB[i]:<16}" +
              "".join(f"{jumlah:>13}" for jumlah in stok[i]))


def menu_debug():
    global DEBUG
    DEBUG = not DEBUG
    print("Mode debug:", "AKTIF" if DEBUG else "NONAKTIF")
    # Contoh variabel dinamis: tipe x berubah saat program berjalan.
    x = 10
    print("x =", x, "| tipe:", type(x).__name__)
    x = "SIPLAB"
    print("x =", x, "| tipe:", type(x).__name__)


def main():
    db = buat_database()
    while True:
        print("\n===== SIPLAB - INVENTARIS LABORATORIUM =====")
        print("1. Tampilkan inventaris")
        print("2. Tambah perangkat")
        print("3. Cari perangkat (Linear Search)")
        print("4. Urutkan harga (Bubble Sort)")
        print("5. Urutkan nama (Selection Sort)")
        print("6. Ubah status perangkat (Bitwise)")
        print("7. Nilai buku (Rekursi)")
        print("8. Stok per lab (Matriks 2D)")
        print("9. Debug dan variabel dinamis")
        print("0. Keluar")

        pilih = input_angka("Pilih menu [0-9]: ", 0, 9)
        if pilih == 0:
            print("Terima kasih telah menggunakan SIPLAB.")
            break
        elif pilih == 1:
            tampilkan_data(db)
        elif pilih == 2:
            tambah_data(db)
        elif pilih == 3:
            cari_data(db)
        elif pilih == 4:
            tampilkan_data(bubble_sort(db))
        elif pilih == 5:
            tampilkan_data(selection_sort(db))
        elif pilih == 6:
            ubah_status(db)
        elif pilih == 7:
            menu_nilai_buku(db)
        elif pilih == 8:
            menu_stok(db)
        elif pilih == 9:
            menu_debug()
        input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
