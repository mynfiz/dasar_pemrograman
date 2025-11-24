from datetime import datetime
print("<==================================>\nSELAMAT DATANG DI SEWA MOBIL ONLINE\n<==================================>\n")
mobil=["honda brio","honda civic", "toyota vios"]
print("=====> Masukan Data Diri Anda <=====\n")
namapelanggan=str(input("Masukan nama anda: "))
while True:
    nomortelepon=str(input("Masukan nomor telepon anda: "))
    if nomortelepon.isdigit():
        break
    else:
        print("!! PERINGATAN: Nomor telepon hanya boleh diisi dengan angka. Harap ulangi. !!")
alamatrumah=str(input("Masukan alamat rumah anda: "))
while True:
    alamatemail=input("Masukan alamat email anda: ")
    if "@" in alamatemail:
        break
    else:
        print("!! PERINGATAN: Format email tidak valid. Harap masukkan email yang mengandung karakter '@' !!")
while True:
    print("==>Daftar Mobil Yang Tersedia<==\n1. Honda Brio (320.000/Hari)\n2. Honda Civic (210.000/Hari)\n3. Toyota Vios (150.000/Hari)")
    pilihanmobil=(input("Silahkan pilih mobil [pilih nomor 1,2 atau 3]: "))
    if pilihanmobil in ["1","2","3"]:
        break
    else:
        print("==============================\nMohon maaf, pilihan mobil tidak valid. Silakan pilih 1, 2, atau 3.\n==============================")
while True:
    try:
        tanggal_mulai_str=input("\nMasukkan Tanggal Mulai Sewa (YYYY-MM-DD, cth: 2025-12-01): ")
        tanggal_selesai_str=input("Masukkan Tanggal selesai Sewa (YYYY-MM-DD, cth: 2025-12-03): ")
        tanggal_mulai=datetime.strptime(tanggal_mulai_str, '%Y-%m-%d').date()
        tanggal_selesai=datetime.strptime(tanggal_selesai_str, '%Y-%m-%d').date()
        if tanggal_selesai < tanggal_mulai:
            print("!! PERINGATAN: Tanggal selesai tidak boleh sebelum tanggal mulai. Harap ulangi. !!")
            continue
        if tanggal_mulai < datetime.now().date():
            print("!! PERINGATAN: Tanggal mulai sewa tidak boleh di masa lalu. Harap ulangi. !!")
            continue
        selisih_hari= (tanggal_selesai - tanggal_mulai).days
        lamasewa=selisih_hari+1
        print(f"\nLama sewa Anda terhitung selama: {lamasewa} hari.")
        break
    except ValueError:
        print("!! PERINGATAN: Format tanggal tidak benar. Harap gunakan format YYYY-MM-DD (contoh: 2025-11-25). !!")
if pilihanmobil == "1":
    harga =320000*lamasewa
    tipemobilpilihan=mobil[0]
elif pilihanmobil == "2":
    harga =210000*lamasewa
    tipemobilpilihan=mobil[1]
elif pilihanmobil == "3":
    harga =150000*lamasewa
    tipemobilpilihan=mobil[2]
harga_format="{:,.0f}".format(harga)
rupiah=harga_format.replace(",",".")
print("===> Detail Pesanan Anda <===")
print("Nama: ", namapelanggan)
print("Nomor Telepon: ", nomortelepon)
print("Alamat Rumah: ", alamatrumah)
print("Alamat Email: ", alamatemail)
print("Tipe Mobil: ", tipemobilpilihan)
print("Lama Sewa: ", lamasewa, "hari")
print("Total yang harus dibayarkan: Rp", rupiah)
print("===> Terimakasih Sudah Percaya Kami <===")