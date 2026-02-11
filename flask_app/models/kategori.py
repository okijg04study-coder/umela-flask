from flask_app.extensions import db

class Kategori(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False, unique=True)

    produk = db.relationship(
        "Produk",
        back_populates="kategori_rel"
    )
