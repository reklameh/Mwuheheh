#include <iostream>
using namespace std;

int main() {
    string nama_barang;
    int harga_barang;
    int jumlah_barang;

    cout << "Masukkan nama barang: ";
    cin >> nama_barang;

    cout << "Masukkan harga barang: ";
    cin >> harga_barang;

    cout << "Masukkan jumlah barang: ";
    cin >> jumlah_barang;

    int subtotal = harga_barang * jumlah_barang;

    cout << "Subtotal: " << subtotal << endl;
 
    double diskon;

    if (subtotal >= 50000) {
         diskon = 10.0/100;
    }
    else {
         diskon = 5.0/100;
    }

    double potongan = subtotal * diskon;
    double total = subtotal - potongan;

    cout << "Total harga: " << total;

    return 0;
}