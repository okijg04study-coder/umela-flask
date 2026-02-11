from flask_app.extensions import db

class Produk(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100))
    harga = db.Column(db.Integer)
    deskripsi = db.Column(db.Text)
    stok = db.Column(db.Integer)
    foto = db.Column(db.String(200))

    kategori_id = db.Column(
        db.Integer,
        db.ForeignKey("kategori.id"),
        nullable=False
    )

    kategori_rel = db.relationship(
        "Kategori",
        back_populates="produk"
    )
