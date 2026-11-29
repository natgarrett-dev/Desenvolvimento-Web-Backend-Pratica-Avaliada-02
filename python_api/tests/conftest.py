"""Exercício 3 - Configuração dos testes: banco SQLite em memória + fixtures."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    # StaticPool mantém UMA conexão, essencial para SQLite em memória.
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def valid_product():
    return {"name": "Teclado Mecânico", "description": "Switch azul", "price": 299.9, "stock": 10}


@pytest.fixture()
def auth_headers(client):
    creds = {"username": "nathan", "password": "senha123"}
    client.post("/auth/register", json=creds)
    resp = client.post("/auth/login", data=creds)  # OAuth2 usa form-data
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


@pytest.fixture()
def created_product(client, auth_headers, valid_product):
    return client.post("/products", json=valid_product, headers=auth_headers).json()
