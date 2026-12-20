import os

from flask import Flask

from blueprints.analytics import analytics_bp
from blueprints.auth import auth_bp
from blueprints.catalog import catalog_bp
from blueprints.profile import profile_bp
from extensions import db, login_manager
from seed import seed_database


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "krym-gid-university-secret-key-2025"
    )
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///krym_gid.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(catalog_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(analytics_bp)

    with app.app_context():
        db.create_all()
        seed_database()

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(debug=True, use_reloader=False)