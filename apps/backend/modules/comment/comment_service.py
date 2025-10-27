from src.apps.backend.db import db
from src.apps.backend.modules.comment.comment_model import Comment
from datetime import datetime

def get_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).all()
    return [
        {
            "id": c.id,
            "task_id": c.task_id,
            "author": c.author,
            "content": c.content,
            "created_at": c.created_at,
            "updated_at": c.updated_at,
        }
        for c in comments
    ]

def add_comment(task_id, data):
    new_comment = Comment(
        task_id=task_id,
        author=data.get("author"),
        content=data.get("content"),
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.session.add(new_comment)
    db.session.commit()
    return {
        "id": new_comment.id,
        "task_id": new_comment.task_id,
        "author": new_comment.author,
        "content": new_comment.content,
        "created_at": new_comment.created_at,
        "updated_at": new_comment.updated_at,
    }

def update_comment(comment_id, data):
    comment = Comment.query.get(comment_id)
    if not comment:
        return {"error": "Comment not found"}
    comment.content = data.get("content", comment.content)
    comment.author = data.get("author", comment.author)
    comment.updated_at = datetime.utcnow()
    db.session.commit()
    return {
        "id": comment.id,
        "task_id": comment.task_id,
        "author": comment.author,
        "content": comment.content,
        "created_at": comment.created_at,
        "updated_at": comment.updated_at,
    }

def delete_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return {"error": "Comment not found"}
    db.session.delete(comment)
    db.session.commit()
    return {"message": f"Comment {comment_id} deleted successfully"}
