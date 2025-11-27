def tampilkan_peminjaman():                                           # 1
    print("\n=== Sistem Peminjaman Buku Perpustakaan ===")            # 11
    if not daftar_peminjaman:                                         # 8
        print("Tidak ada data peminjaman.")                           # 14
    print("Daftar Peminjaman:")                                       # 22
    for i, data in enumerate(daftar_peminjaman, start=1):            # 16
        print(f"{i}. {data['nama']} - {data['buku']}")                # 25

def tambah_peminjaman(nama, buku):                                   # 20
    daftar_peminjaman.append({"nama": nama, "buku": buku})            # 19
    print("Data peminjaman ditambahkan untuk:", nama)                 # 12

def hapus_peminjaman(nama):                                          # 4
    if not daftar_peminjaman:                                         # 27
        print("Data tidak ditemukan.")                               # 28
    else:                                                            # 40
        for data in daftar_peminjaman:                               # 16 (looping reused here)
            if data["nama"].lower() == nama.lower():                 # 34
                print("Pinjaman oleh", nama, "telah dihapus.")       # 10
                print("Buku telah dikembalikan oleh:", nama)          # 35
                daftar_peminjaman.remove(data)                       # 36
                break                                                # 37
            else:                                                    # 38
                continue                                             # 39

daftar_peminjaman = []                                              # 6

while True:                                                        # 24
    print("===============================")                       # 2
    print("1. Tambah Peminjaman")                                 # 3
    print("2. Tampilkan Daftar Peminjaman")                      # 4
    print("3. Hapus Data Peminjaman")                            # 5    
    print("4. Keluar")                                           # 17
    pilihan = input("Pilih menu (1-4): ")                       # 15

    if pilihan == "1":                                         # 29 (but stand for menu option)
        nama = input("Masukkan nama peminjam: ")               # 9
        buku = input("Masukkan judul buku: ")                   # 23
        tambah_peminjaman(nama, buku)                           # 8   
    elif pilihan == "2":                                       # 32
        tampilkan_peminjaman()                                # 41
    elif pilihan == "3":                                      # 5
        nama = input("Masukkan nama peminjam yang ingin dihapus: ")  # (missing line in original but logically grouped)
        hapus_peminjaman(nama)                               # 31
    elif pilihan == "4":                                    # 7
        print("Program selesai. Terima kasih telah menggunakan sistem.")  # 7
        break                                             # 37 (same break reused)
    else:                                                # 33
        print("Pilihan tidak valid, coba lagi.")         # 33
