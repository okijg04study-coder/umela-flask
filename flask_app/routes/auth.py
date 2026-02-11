from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

from ..extensions import db
from ..models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()
        if user:
            flash("Username sudah digunakan")
            return redirect(url_for("auth.register"))

        new_user = User(
            username=username,
            password=generate_password_hash(password),
            role="admin" if username == "admin" else "user"
        )


        db.session.add(new_user)
        db.session.commit()

        flash("Registrasi berhasil, silakan login")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")

@auth_bp.route("/logout")
def logout():
        session.clear()
        return redirect(url_for("auth.login"))
    
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if not user or not check_password_hash(user.password, password):
            flash("Username atau password salah")
            return redirect(url_for("auth.login"))

        # ==========================
        # LOGIN BERHASIL
        # ==========================
        session["user_id"] = user.id
        session["username"] = user.username
        session["role"] = user.role

        flash("Login berhasil")
        return redirect(url_for("produk.list_produk"))

    return render_template("auth/login.html")

    
        