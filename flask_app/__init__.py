from flask import Flask
from .extensions import db
import os

def create_app():
    import os
    app = Flask(__name__, instance_relative_config=True)
    app.config["UPLOAD_FOLDER"] = os.path.join(app.root_path, "static/uploads")
    app.config["SECRET_KEY"] = "dev-secret-key"

    # pastikan folder instance ada
    os.makedirs(app.instance_path, exist_ok=True)

    db_path = os.path.join(app.instance_path, "database.db")

    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from .routes.auth import auth_bp
    from .routes.produk import produk_bp
    from .routes.kategori import kategori_bp
    from .routes.cart import cart_bp
    from .routes.order import order_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(produk_bp)
    app.register_blueprint(kategori_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(order_bp)
    
    with app.app_context():
        db.create_all()

    return app
