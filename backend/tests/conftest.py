import os
import sys

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import app.database as database
from app.database import init_db
from app.main import app


@pytest.fixture
def isolated_db(tmp_path):
    """Redirects DB_PATH to a fresh temp file for each test."""
    database.DB_PATH = str(tmp_path / "test_todos.db")
    init_db()
    yield
    database.DB_PATH = "todos.db"  # restore default after test


@pytest.fixture
def client(isolated_db):
    """TestClient wired to an isolated database."""
    with TestClient(app) as c:
        yield c
