import requests

BASE_URL = "http://localhost:8000/api/todos"
TIMEOUT = 5


def get_todos() -> list[dict]:
    r = requests.get(BASE_URL, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()


def create_todo(title: str, description: str) -> dict:
    r = requests.post(
        BASE_URL,
        json={"title": title, "description": description},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def complete_todo(todo_id: int) -> dict:
    r = requests.patch(
        f"{BASE_URL}/{todo_id}",
        json={"status": "done"},
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def delete_todo(todo_id: int) -> None:
    r = requests.delete(f"{BASE_URL}/{todo_id}", timeout=TIMEOUT)
    r.raise_for_status()
