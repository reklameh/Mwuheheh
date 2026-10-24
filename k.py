print("=== Kasir sederhana ===")

barang = input("Nama barang?: ")
harga = int(input("Harga barang: "))
jumlah= int(input("Jumlah barang: "))

subtotal = harga * jumlah

#diskon otomatis
if subtotal >= 10000:
    diskon = 12 / 100
elif subtotal >= 5000:
    diskon = 6 / 100
else:
    diskon = 0 

uang_bayar= int(input("Uang bayar: "))

potongan = subtotal * diskon
total_bayar = subtotal - uang_bayar



print(total_bayar)

