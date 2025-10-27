from flask import Flask
from src.apps.backend.db import db
from src.apps.backend.bin.blueprints import register_blueprints
from flask_cors import CORS


def create_app():
    app = Flask(__name__)
    CORS(app)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    register_blueprints(app)
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
