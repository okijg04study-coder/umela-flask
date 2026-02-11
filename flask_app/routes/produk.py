from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_app.extensions import db
from flask_app.models.produk import Produk
from werkzeug.utils import secure_filename
import os
from flask_app.decorators import admin_required
from flask_app.models.kategori import Kategori

produk_bp = Blueprint("produk", __name__, url_prefix="/produk")


# ===============================
# LIST PRODUK
# ===============================
@produk_bp.route("/")
def list_produk():

    kategori_id = request.args.get("kategori_id", type=int)
    keyword = request.args.get("q")

    daftar_kategori = Kategori.query.all()

    query = Produk.query

    # filter kategori
    if kategori_id:
        query = query.filter(Produk.kategori_id == kategori_id)

    # fitur pencarian (nama produk)
    if keyword:
        query = query.filter(
            Produk.nama.ilike(f"%{keyword}%")
        )

    daftar_produk = query.all()

    return render_template(
        "produk/list.html",
        daftar_produk=daftar_produk,
        daftar_kategori=daftar_kategori,
        kategori_aktif=kategori_id,
        keyword=keyword
    )

# ===============================
# TAMBAH PRODUK
# ===============================
@produk_bp.route("/tambah", methods=["GET", "POST"])
@admin_required
def tambah_produk():

    daftar_kategori = Kategori.query.all()

    if request.method == "POST":
        nama = request.form["nama"]
        harga = request.form["harga"]
        deskripsi = request.form["deskripsi"]
        stok = request.form["stok"]
        kategori_id = int(request.form["kategori_id"])

        foto = request.files["foto"]
        nama_file = None

        if foto and foto.filename != "":
            nama_file = secure_filename(foto.filename)
            foto.save(
                os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    nama_file
                )
            )

        produk = Produk(
            nama=nama,
            harga=harga,
            deskripsi=deskripsi,
            stok=stok,
            kategori_id=kategori_id,
            foto=nama_file
        )

        db.session.add(produk)
        db.session.commit()

        flash("Produk berhasil ditambahkan")
        return redirect(url_for("produk.list_produk"))

    return render_template(
        "produk/tambah.html",
        daftar_kategori=daftar_kategori
    )

# ===============================
# EDIT PRODUK
# ===============================
@produk_bp.route("/edit/<int:produk_id>", methods=["GET", "POST"])
@admin_required
def edit_produk(produk_id):
    
    daftar_kategori = Kategori.query.all()

    produk = Produk.query.get_or_404(produk_id)

    if request.method == "POST":
        produk.nama = request.form["nama"]
        produk.harga = request.form["harga"]
        produk.deskripsi = request.form["deskripsi"]
        produk.kategori_id = int(request.form["kategori_id"])
        produk.stok = request.form["stok"]

        foto = request.files["foto"]

        if foto and foto.filename != "":
            nama_file = secure_filename(foto.filename)
            foto.save(
                os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    nama_file
                )
            )
            produk.foto = nama_file

        db.session.commit()

        flash("Produk berhasil diperbarui")
        return redirect(url_for("produk.list_produk"))

    return render_template(
    "produk/edit.html",
    produk=produk,
    daftar_kategori=daftar_kategori
)


# ===============================
# DETAIL PRODUK
# ===============================
@produk_bp.route("/<int:produk_id>")
def detail_produk(produk_id):
    produk = Produk.query.get_or_404(produk_id)
    return render_template("produk/detail.html", produk=produk)


# ===============================
# HAPUS PRODUK
# ===============================
@produk_bp.route("/hapus/<int:produk_id>", methods=["POST"])
@admin_required
def hapus_produk(produk_id):

    produk = Produk.query.get_or_404(produk_id)

    # hapus file foto jika ada
    if produk.foto:
        path_foto = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            produk.foto
        )
        if os.path.exists(path_foto):
            os.remove(path_foto)

    db.session.delete(produk)
    db.session.commit()

    flash("Produk berhasil dihapus")

    return redirect(url_for("produk.list_produk"))
