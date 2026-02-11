-- sqlite3

CREATE TABLE produk (
    id TEXT PRIMARY KEY,
    nama TEXT,
    deskripsi TEXT,
    harga INTEGER,
    kode_barang TEXT
);


-- Buat tabel item keranjang baru
CREATE TABLE keranjang_item (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keranjang_id INTEGER,
    produk_id TEXT,
    jumlah INTEGER DEFAULT 1,
    FOREIGN KEY (keranjang_id) REFERENCES keranjang2(id),
    FOREIGN KEY (produk_id) REFERENCES produk(id)
);

