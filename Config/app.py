import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)   # apenas a raiz

from flask import Flask
from config import Config
from swagger.extensions import db, swagger


def create_app():
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, "templates"),
        static_folder=os.path.join(BASE_DIR, "static"),
    )
    app.config.from_object(Config)

    db.init_app(app)
    swagger.init_app(app)

    @app.context_processor
    def inject_config():
        return {"Config": Config}

    from API.routes import main_bp, api_bp   # import tardio, depois do init_app
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)

    with app.app_context():
        db.create_all()

    return app