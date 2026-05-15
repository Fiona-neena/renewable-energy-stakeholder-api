import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker

from backend.app.api.deps import get_db
from backend.app.db.base import Base
from backend.app.main import create_application


@pytest.fixture()
def client() -> TestClient:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    testing_session_local = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
    )
    Base.metadata.create_all(bind=engine)

    app = create_application(run_startup_db_init=False)

    def override_get_db():
        db = testing_session_local()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def auth_headers(client: TestClient) -> dict[str, str]:
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "admin@greenpulse.com",
            "full_name": "Grid Admin",
            "password": "StrongPass123!",
        },
    )
    assert register_response.status_code == 201

    token_response = client.post(
        "/api/v1/auth/token",
        data={"username": "admin@greenpulse.com", "password": "StrongPass123!"},
    )
    assert token_response.status_code == 200

    access_token = token_response.json()["access_token"]
    return {"Authorization": f"Bearer {access_token}"}
