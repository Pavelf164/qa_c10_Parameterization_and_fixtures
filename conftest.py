# conftest.py
import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    """Базовая фикстура: поднимает приложение в памяти"""
    return TestClient(app)