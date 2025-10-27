from flask import Blueprint
from src.apps.backend.modules.comment.comment_routes import comment_bp


def register_blueprints(app):
    # ✅ Register comment blueprint
    app.register_blueprint(comment_bp)
