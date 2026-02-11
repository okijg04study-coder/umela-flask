from flask_app.extensions import db
from datetime import datetime
    
class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    total = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    items = db.relationship(
        "OrderItem",
        backref="order",
        lazy=True
    )

class OrderItem(db.Model):
    __tablename__ = "order_items"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("orders.id"))
    produk_id = db.Column(db.Integer, db.ForeignKey("produk.id"))

    nama_produk = db.Column(db.String(150))
    harga = db.Column(db.Integer)
    qty = db.Column(db.Integer)
    foto = db.Column(db.String(200))