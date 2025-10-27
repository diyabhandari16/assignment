from flask import Blueprint, jsonify, request
from src.apps.backend.modules.comment.comment_service import (
    get_comments,
    add_comment,
    update_comment,
    delete_comment,
)

comment_bp = Blueprint("comment_bp", __name__, url_prefix="/api")

@comment_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def fetch_comments(task_id):
    comments = get_comments(task_id)
    return jsonify(comments)

@comment_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def create_comment(task_id):
    data = request.get_json()
    return jsonify(add_comment(task_id, data))

@comment_bp.route("/comments/<int:comment_id>", methods=["PUT"])
def edit_comment(comment_id):
    data = request.get_json()
    return jsonify(update_comment(comment_id, data))

@comment_bp.route("/comments/<int:comment_id>", methods=["DELETE"])
def remove_comment(comment_id):
    return jsonify(delete_comment(comment_id))

