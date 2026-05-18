from typing import Optional

from app.database import get_connection


def get_all(status: Optional[str] = None) -> list[dict]:
    with get_connection() as conn:
        if status:
            rows = conn.execute(
                "SELECT * FROM todos WHERE status = ?", (status,)
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM todos").fetchall()
        return [dict(row) for row in rows]


def get_by_id(todo_id: int) -> Optional[dict]:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
        return dict(row) if row else None


def create(title: str, description: str) -> dict:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO todos (title, description) VALUES (?, ?)",
            (title, description),
        )
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
        return dict(row)


def update(todo_id: int, fields: dict) -> Optional[dict]:
    set_clauses = ", ".join(f"{k} = ?" for k in fields)
    values = list(fields.values()) + [todo_id]
    with get_connection() as conn:
        conn.execute(
            f"UPDATE todos SET {set_clauses}, updated_at = datetime('now') WHERE id = ?",
            values,
        )
        row = conn.execute(
            "SELECT * FROM todos WHERE id = ?", (todo_id,)
        ).fetchone()
        return dict(row) if row else None


def delete(todo_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
        return cursor.rowcount > 0
