import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    testing_session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    Base.metadata.create_all(engine)

    def override_get_db():
        with testing_session() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine)
    engine.dispose()


def test_dashboard_renders(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Northstar" in response.text
    assert "Your catalogue starts here" in response.text


def test_create_and_list_users(client: TestClient) -> None:
    response = client.post(
        "/api/v1/users/",
        json={"name": "Ada", "email": "ada@example.com"},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Ada"
    assert client.get("/api/v1/users/").json()[0]["email"] == "ada@example.com"


def test_duplicate_user_email_returns_conflict(client: TestClient) -> None:
    payload = {"name": "Ada", "email": "ada@example.com"}
    assert client.post("/api/v1/users/", json=payload).status_code == 201

    response = client.post("/api/v1/users/", json=payload)

    assert response.status_code == 409


def test_create_product(client: TestClient) -> None:
    response = client.post(
        "/api/v1/products/",
        json={"name": "Headphones", "price": "49.99", "description": "Wireless"},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Headphones"
    assert response.json()["price"] == "49.99"
