# tests/conftest.py
import pytest
from fastapi.testclient import TestClient

from app.presentation.main import app


@pytest.fixture()
def client() -> TestClient:
    """Cliente de pruebas del Refugio de Mascotas (sin levantar el servidor)."""
    return TestClient(app)
