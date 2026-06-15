import os
from flask import Flask
from .extension import db
from .model import Post  # noqa: F401 — ensures model is registered before create_all


def create_app():
    app = Flask(__name__, template_folder="public/view")

    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/testdb"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from .router import bp
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()

    return app
