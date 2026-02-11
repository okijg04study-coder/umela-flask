from flask import Blueprint, session, redirect, url_for, flash, render_template, request, abort
from flask_app.extensions import db
from flask_app.models.order import Order, OrderItem
from flask_app.models.produk import Produk

order_bp = Blueprint("order", __name__, url_prefix="/order")


@order_bp.route("/checkout", methods=["POST"])
def checkout():

    cart = session.get("cart")

    if not cart:
        flash("Keranjang masih kosong")
        return redirect(url_for("cart.index"))

    # ambil produk yang dicentang
    selected_ids = request.form.getlist("produk_ids")

    if not selected_ids:
        flash("Pilih minimal satu produk")
        return redirect(url_for("cart.index"))

    user_id = session.get("user_id")

    order = Order(user_id=user_id, total=0)
    db.session.add(order)
    db.session.flush()

    total = 0

    for pid in selected_ids:

        item = cart.get(pid)

        if not item:
            continue

        subtotal = item["harga"] * item["qty"]
        total += subtotal

    order_item = OrderItem(
        order_id=order.id,
        produk_id=int(pid),
        nama_produk=item["nama"],
        harga=item["harga"],
        qty=item["qty"],
        foto=item.get("foto")
    )

    db.session.add(order_item)

        # 👉 hapus dari keranjang hanya yang dicheckout
    cart.pop(pid)

    order.total = total

    # simpan sisa keranjang
    if cart:
        session["cart"] = cart
    else:
        session.pop("cart", None)

    db.session.commit()

    flash("Pesanan berhasil dibuat")

    return redirect(url_for("order.detail", order_id=order.id))

    
@order_bp.route("/")
def index():

    user_id = session.get("user_id")

    if not user_id:
        abort(403)

    orders = Order.query.filter_by(user_id=user_id)\
        .order_by(Order.id.desc())\
        .all()

    return render_template(
        "order/index.html",
        orders=orders
    )
    
@order_bp.route("/<int:order_id>")
def detail(order_id):

    user_id = session.get("user_id")

    if not user_id:
        abort(403)

    order = Order.query.filter_by(
        id=order_id,
        user_id=user_id
    ).first_or_404()

    return render_template(
        "order/detail.html",
        order=order
    )

@order_bp.route("/buy-now/<int:produk_id>", methods=["POST"])
def buy_now(produk_id):

    user_id = session.get("user_id")

    if not user_id:
        flash("Silakan login terlebih dahulu")
        return redirect(url_for("auth.login"))

    produk = Produk.query.get_or_404(produk_id)

    order = Order(user_id=user_id, total=0)
    db.session.add(order)
    db.session.flush()

    qty = int(request.form.get("qty", 1))

    subtotal = produk.harga * qty

    item = OrderItem(
        order_id=order.id,
        produk_id=produk.id,
        nama_produk=produk.nama,
        harga=produk.harga,
        qty=qty
    )

    db.session.add(item)

    order.total = subtotal
    db.session.commit()

    flash("Pesanan berhasil dibuat")

    return redirect(url_for("order.detail", order_id=order.id))
