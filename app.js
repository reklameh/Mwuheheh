alert ('Halo')

running = true

while (running) {
    alert("Selamat datang! Apakah anda ingin membeli barang?");
    opt = (prompt('(y/n)'));

    if (opt === 'y') {
        let namaBarang = prompt("Masukkan nama barang: ")         
        let hargaBarang = prompt("Masukkan harga barang: ") 
        let jumlahBarang = prompt("Masukkan jumlah barang: ")
        const subtotal = hargaBarang * jumlahBarang;     
        
        alert(`——————— SUBTOTAL ———————\n
              Nama produk: ${namaBarang}. \n
              Harga produk: Rp.${hargaBarang}\n
              Jumlah produk: ${jumlahBarang}\n
              Subtotal: Rp.${subtotal} `)

        // diskon
        let diskon;

        if (subtotal >= 50000) {
            diskon = 10/100
        } else {
            diskon = null;
        }

        let potongan = subtotal * diskon;
        const total = subtotal - potongan;

        alert(`——————— TOTAL ———————\n
              Potongan harga: ${potongan}\n
              Total: Rp.${total}`)

        opt2 = prompt("Apakah kamu ingin lanjut? (y/n)")

        if (opt2 === 'y') {
            alert("Oke.")
        } else if (opt2 === 'n') {
            alert('Yaudah, bye.');
            break;
        } else {
            alert("Baca instruksi ngen—")
        }
    } else if (opt === 'n') {
        alert("Yaudah, bye");
        break;
    } else {
        alert('Baca instruksi ngen—')
    }
    
    
}