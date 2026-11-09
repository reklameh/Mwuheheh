
const namaBarang = prompt("Masukkan nama barang: ");
let hargaBarang = Number(prompt("Masukkan harga barang: "));
let jumlahBarang = Number(prompt("Masukkan jumlah barang: "));

let subtotal = hargaBarang * jumlahBarang;

alert(`===== Subtotal =====
Nama barang: ${namaBarang}
Harga: Rp.${hargaBarang}
Jumlah: ${jumlahBarang}
Subtotal: Rp.${subtotal}`);

// Diskon
let diskon;

if (subtotal >= 50000) {
    diskon = 10 / 100;
} else {
    diskon = 5 / 100;
}

let potongan = subtotal * diskon;
let total = subtotal - potongan;

// Pembayaran
let uangBayar = Number(prompt("Masukkan jumlah uang: "));
let kembalian = uangBayar - total;

alert(`===== Pembayaran =====
Total harga: Rp.${total}
Uang bayar: Rp.${uangBayar}
Diskon: ${diskon * 100}%
Potongan: Rp.${potongan}
Kembalian: Rp.${kembalian}`);
