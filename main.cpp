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

    int total_harga = harga_barang * jumlah_barang;

    cout << "Total: " << total_harga;

    return 0;
}