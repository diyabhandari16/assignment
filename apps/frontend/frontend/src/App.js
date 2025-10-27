import React, { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [comments, setComments] = useState([]);
  const [newComment, setNewComment] = useState({ author: "", content: "" });
  const [editingComment, setEditingComment] = useState(null);

  const API_BASE = "http://127.0.0.1:5000/api";

  // Fetch all comments for task 1
  const fetchComments = async () => {
    try {
      const res = await axios.get(`${API_BASE}/tasks/1/comments`);
      setComments(res.data);
    } catch (err) {
      console.error("Error fetching comments:", err);
    }
  };

  // Create new comment
  const createComment = async () => {
    if (!newComment.author || !newComment.content) return alert("Fill all fields");
    try {
      await axios.post(`${API_BASE}/tasks/1/comments`, newComment);
      setNewComment({ author: "", content: "" });
      fetchComments();
    } catch (err) {
      console.error("Error adding comment:", err);
    }
  };

  // Update existing comment
  const updateComment = async (id) => {
    try {
      await axios.put(`${API_BASE}/comments/${id}`, editingComment);
      setEditingComment(null);
      fetchComments();
    } catch (err) {
      console.error("Error updating comment:", err);
    }
  };

  // Delete comment
  const deleteComment = async (id) => {
    if (!window.confirm("Are you sure?")) return;
    try {
      await axios.delete(`${API_BASE}/comments/${id}`);
      fetchComments();
    } catch (err) {
      console.error("Error deleting comment:", err);
    }
  };

  useEffect(() => {
    fetchComments();
  }, []);

  return (
    <div className="container">
      <h1>💬 Comment Manager</h1>

      {/* Add new comment */}
      <div className="add-comment">
        <input
          type="text"
          placeholder="Author"
          value={newComment.author}
          onChange={(e) => setNewComment({ ...newComment, author: e.target.value })}
        />
        <input
          type="text"
          placeholder="Write a comment..."
          value={newComment.content}
          onChange={(e) => setNewComment({ ...newComment, content: e.target.value })}
        />
        <button onClick={createComment}>Add</button>
      </div>

      <hr />

      {/* Comment list */}
      <ul>
        {comments.map((c) => (
          <li key={c.id} className="comment">
            {editingComment?.id === c.id ? (
              <div>
                <input
                  type="text"
                  value={editingComment.author}
                  onChange={(e) =>
                    setEditingComment({ ...editingComment, author: e.target.value })
                  }
                />
                <input
                  type="text"
                  value={editingComment.content}
                  onChange={(e) =>
                    setEditingComment({ ...editingComment, content: e.target.value })
                  }
                />
                <button onClick={() => updateComment(c.id)}>Save</button>
                <button onClick={() => setEditingComment(null)}>Cancel</button>
              </div>
            ) : (
              <div>
                <strong>{c.author}</strong>: {c.content}
                <div className="actions">
                  <button onClick={() => setEditingComment(c)}>Edit</button>
                  <button onClick={() => deleteComment(c.id)}>Delete</button>
                </div>
              </div>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
