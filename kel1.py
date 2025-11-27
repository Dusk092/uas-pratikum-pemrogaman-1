print("\n === Sistem Peminjaman Buku Perpustakaan ===")
print("==============================================")
print("1. Tambah Peminjaman")
print("2. Tampilkan Daftar Peminjaman")
print("3. Hapus Data Peminjaman")
print("4. Keluar")

#data pada awalnya banyak tidak terdefinisi
pilihan = input("Pilih menu (1-4): ")
if pilihan == "1": #bermasalah
    def tambah_peminjaman(nama, buku):
        nama = input("masukkan nama peminjam: ")
        buku = input("masukkan nama buku: ")
    print("Data peminjaman ditambahkan untuk:", nama)

elif pilihan == "2":
    daftar_peminjaman = []
    def tampilkan_peminjaman():
        print("daftar peminjaman :")
        print(f"{i}. {data['nama']} - {data['buku']}")
        for i, data in enumerate(daftar_peminjaman, start=1):
            tampilkan_peminjaman()

elif pilihan == "3":
    def hapus_peminjaman(nama):
        daftar_peminjaman.remove(data)
        if not daftar_peminjaman:
            print("data tidak ditemukan")
            hapus_peminjaman(nama)

elif pilihan == "4":
    print("program telah selesai, minimal kodenya banyak korup lah asu")

