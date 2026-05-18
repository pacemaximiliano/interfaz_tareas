"""
One test per endpoint + error-path coverage.
All tests receive a `client` fixture backed by an isolated SQLite database.
"""


def test_get_all_todos(client):
    """GET /api/todos returns an empty list when no todos exist."""
    response = client.get("/api/todos")
    assert response.status_code == 200
    assert response.json() == []


def test_get_all_todos_filter_by_status(client):
    """GET /api/todos?status=pending only returns pending tasks."""
    client.post("/api/todos", json={"title": "Pending task", "description": "Desc"})
    done = client.post("/api/todos", json={"title": "Done task", "description": "Desc"}).json()
    client.patch(f"/api/todos/{done['id']}", json={"status": "done"})

    response = client.get("/api/todos?status=pending")
    assert response.status_code == 200
    todos = response.json()
    assert len(todos) == 1
    assert all(t["status"] == "pending" for t in todos)


def test_get_todo_by_id(client):
    """GET /api/todos/{id} returns the exact todo."""
    created = client.post("/api/todos", json={"title": "My Task", "description": "Details"}).json()

    response = client.get(f"/api/todos/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "My Task"


def test_get_todo_by_id_not_found(client):
    """GET /api/todos/{id} returns 404 for a non-existent id."""
    response = client.get("/api/todos/9999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_create_todo(client):
    """POST /api/todos creates a todo and returns it with status=pending."""
    payload = {"title": "New Task", "description": "Task description"}
    response = client.post("/api/todos", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "New Task"
    assert data["description"] == "Task description"
    assert data["status"] == "pending"
    assert "id" in data
    assert "created_at" in data


def test_create_todo_missing_required_field(client):
    """POST /api/todos returns 422 when a required field is missing."""
    response = client.post("/api/todos", json={"title": "Only title"})
    assert response.status_code == 422


def test_create_todo_blank_field(client):
    """POST /api/todos returns 422 when a field is blank/whitespace."""
    response = client.post("/api/todos", json={"title": "  ", "description": "Desc"})
    assert response.status_code == 422


def test_update_todo(client):
    """PATCH /api/todos/{id} updates any combination of fields."""
    created = client.post("/api/todos", json={"title": "Old title", "description": "Old desc"}).json()

    response = client.patch(
        f"/api/todos/{created['id']}",
        json={"title": "New title", "status": "done"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New title"
    assert data["status"] == "done"
    assert data["description"] == "Old desc"  # unchanged field preserved


def test_update_todo_not_found(client):
    """PATCH /api/todos/{id} returns 404 for a non-existent id."""
    response = client.patch("/api/todos/9999", json={"title": "X"})
    assert response.status_code == 404


def test_delete_todo(client):
    """DELETE /api/todos/{id} removes the todo; subsequent GET returns 404."""
    created = client.post("/api/todos", json={"title": "To Delete", "description": "Desc"}).json()

    response = client.delete(f"/api/todos/{created['id']}")
    assert response.status_code == 204

    assert client.get(f"/api/todos/{created['id']}").status_code == 404


def test_delete_todo_not_found(client):
    """DELETE /api/todos/{id} returns 404 for a non-existent id."""
    response = client.delete("/api/todos/9999")
    assert response.status_code == 404
