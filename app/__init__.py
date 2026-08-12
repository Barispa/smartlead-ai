from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from .database import init_db
from .routes import pages_bp, api_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(app)

    with app.app_context():
        init_db(app)

    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp)

    @app.route("/health")
    def health():
        return jsonify({
            "basari": True,
            "durum": "calisiyor"
        }), 200

    return app