"""Tests for granular AI Exception Handling (Phase 1 / Tiêu chí 3.3).

Verifies:
1. Provider timeout (httpx.TimeoutException / TimeoutError) -> HTTP 504 Gateway Timeout
2. Provider disconnected (ConnectionRefusedError / httpx.ConnectError) -> HTTP 502 Bad Gateway
3. Invalid AI Mode -> HTTP 400 Bad Request or 422 Unprocessable Entity
4. Unauthorized Mode for Role -> HTTP 403 Forbidden
"""

import asyncio
from typing import List
import httpx
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.auth import hash_password
from app.db import Base, get_db
from app.deps import current_user
from app.main import app, service as default_main_service
from app.models import User
from app.schemas import ChatMessage
from app.services.ai_service import AIProvider, AIService


class ConfigurableExceptionProvider(AIProvider):
    name = "configurable-mock-provider"
    model = "test-qwen2.5-mock"

    def __init__(self):
        self.raise_timeout = False
        self.raise_disconnect = False
        self.raise_generic = False

    async def chat(self, messages: List[ChatMessage]) -> str:
        if self.raise_timeout:
            raise httpx.ReadTimeout("Simulated Ollama read timeout (>30s)")
        if self.raise_disconnect:
            raise ConnectionRefusedError("Simulated Ollama port 11434 ECONNREFUSED")
        if self.raise_generic:
            raise RuntimeError("Unexpected internal error")
        return "Xin chào, tôi là trợ lý AI phòng thí nghiệm."

    async def embed(self, text: str, model: str | None = None) -> List[float]:
        return [0.1] * 768


@pytest.fixture
def test_env():
    # Setup isolated in-memory SQLite database
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()

    # Seed mock user
    user = User(
        username="student_test",
        email="student@test.local",
        full_name="Sinh Viên Thử Nghiệm",
        password_hash=hash_password("Password123!"),
        role="user",
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    mock_provider = ConfigurableExceptionProvider()
    orig_provider = default_main_service.provider
    default_main_service.provider = mock_provider

    def override_get_db():
        try:
            yield db
        finally:
            pass

    def override_current_user():
        return user

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[current_user] = override_current_user

    client = TestClient(app)

    yield {
        "client": client,
        "provider": mock_provider,
        "user": user,
        "db": db,
    }

    # Teardown
    app.dependency_overrides.clear()
    default_main_service.provider = orig_provider
    db.close()
    Base.metadata.drop_all(bind=engine)


def test_ai_timeout_returns_504(test_env):
    """Tiêu chí 3.3: Ollama timeout -> 504 Gateway Timeout."""
    test_env["provider"].raise_timeout = True
    client = test_env["client"]

    resp = client.post("/api/ai/chat", json={"message": "Kiểm tra timeout", "mode": "chat"})
    assert resp.status_code == 504
    data = resp.json()
    assert "timed out" in data["detail"].lower()


def test_ai_disconnect_returns_502(test_env):
    """Tiêu chí 3.3: Ollama sập / mất kết nối -> 502 Bad Gateway."""
    test_env["provider"].raise_disconnect = True
    client = test_env["client"]

    resp = client.post("/api/ai/chat", json={"message": "Kiểm tra ngắt kết nối", "mode": "chat"})
    assert resp.status_code == 502
    data = resp.json()
    assert "unavailable" in data["detail"].lower()


def test_ai_invalid_mode_rejected(test_env):
    """Tiêu chí 3.3: Mode không hợp lệ bị từ chối với 422 hoặc 400."""
    client = test_env["client"]

    resp = client.post("/api/ai/chat", json={"message": "Chào bạn", "mode": "invalid_super_mode"})
    assert resp.status_code in (400, 422)


def test_ai_role_forbidden_mode_returns_403(test_env):
    """Tiêu chí 2.2 & 3.3: User thường gọi mode quản lý (summary) -> 403 Forbidden."""
    client = test_env["client"]

    resp = client.post("/api/ai/chat", json={"message": "Tóm tắt quản lý", "mode": "summary"})
    assert resp.status_code == 403
    data = resp.json()
    assert "không được phép" in data["detail"].lower()
