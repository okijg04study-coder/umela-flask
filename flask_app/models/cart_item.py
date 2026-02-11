from flask_app.extensions import db


class CartItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    cart_id = db.Column(
        db.Integer,
        db.ForeignKey("cart.id"),
        nullable=False
    )

    produk_id = db.Column(
        db.Integer,
        db.ForeignKey("produk.id"),
        nullable=False
    )

    qty = db.Column(db.Integer, default=1)

    produk = db.relationship("Produk")
