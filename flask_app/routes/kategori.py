from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_app.extensions import db
from flask_app.models.kategori import Kategori
from flask_app.decorators import admin_required

kategori_bp = Blueprint("kategori", __name__, url_prefix="/kategori")


# =====================
# LIST + TAMBAH KATEGORI
# =====================
@kategori_bp.route("/", methods=["GET", "POST"])
@admin_required
def list_kategori():

    if request.method == "POST":
        nama = request.form["nama"]

        if not nama:
            flash("Nama kategori wajib diisi")
            return redirect(url_for("kategori.list_kategori"))

        cek = Kategori.query.filter_by(nama=nama).first()
        if cek:
            flash("Kategori sudah ada")
            return redirect(url_for("kategori.list_kategori"))

        k = Kategori(nama=nama)
        db.session.add(k)
        db.session.commit()

        flash("Kategori berhasil ditambahkan")
        return redirect(url_for("kategori.list_kategori"))

    daftar_kategori = Kategori.query.all()
    return render_template(
        "kategori/list.html",
        daftar_kategori=daftar_kategori
    )


# =====================
# HAPUS KATEGORI
# =====================
@kategori_bp.route("/hapus/<int:id>", methods=["POST"])
@admin_required
def hapus_kategori(id):


    k = Kategori.query.get_or_404(id)

    db.session.delete(k)
    db.session.commit()

    flash("Kategori berhasil dihapus")
    return redirect(url_for("kategori.list_kategori"))
