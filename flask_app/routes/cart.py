from flask import Blueprint, session, redirect, url_for, flash, render_template
from flask_app.models.produk import Produk
from flask import render_template, request

cart_bp = Blueprint("cart", __name__, url_prefix="/cart")

@cart_bp.route("/")
def index():

    cart = session.get("cart", {})

    total = 0
    for item in cart.values():
        total += item["harga"] * item["qty"]

    return render_template(
        "cart/index.html",
        cart=cart,
        total=total
    )

@cart_bp.route("/remove/<produk_id>", methods=["POST"])
def remove_item(produk_id):

    cart = session.get("cart", {})

    if produk_id in cart:
        del cart[produk_id]
        session["cart"] = cart

    return redirect(url_for("cart.index"))

@cart_bp.route("/update/<produk_id>", methods=["POST"])
def update_qty(produk_id):

    qty = int(request.form.get("qty", 1))

    cart = session.get("cart", {})

    if produk_id in cart:

        if qty <= 0:
            del cart[produk_id]
        else:
            cart[produk_id]["qty"] = qty

        session["cart"] = cart

    return redirect(url_for("cart.index"))


@cart_bp.route("/add/<int:produk_id>", methods=["POST"])
def add_to_cart(produk_id):

    produk = Produk.query.get_or_404(produk_id)

    cart = session.get("cart", {})

    pid = str(produk_id)

    if pid in cart:
        cart[pid]["qty"] += 1
    else:
        cart[pid] = {
            "nama": produk.nama,
            "harga": produk.harga,
            "foto": produk.foto,
            "qty": 1
        }

    session["cart"] = cart

    flash("Produk ditambahkan ke keranjang")

    return redirect(url_for("produk.list_produk"))
