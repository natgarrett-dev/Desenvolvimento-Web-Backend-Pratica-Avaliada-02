"""Exercício 3 - Testes de criação, validação, leitura e cenários positivo/negativo."""
import pytest


# ---------- POST /products ----------
def test_create_product_success(client, auth_headers, valid_product):
    resp = client.post("/products", json=valid_product, headers=auth_headers)
    assert resp.status_code == 201
    body = resp.json()
    assert body["id"] > 0
    assert body["name"] == valid_product["name"]
    assert body["price"] == valid_product["price"]


@pytest.mark.parametrize(
    "payload",
    [
        {"name": "", "price": 10},                 # nome vazio
        {"name": "X", "price": -5},                # preço negativo
        {"name": "X", "price": 0},                 # preço zero
        {"name": "X"},                             # preço ausente
        {"price": 10},                             # nome ausente
        {"name": "X", "price": 10, "stock": -1},   # estoque negativo
        {"name": "X", "price": "abc"},             # tipo errado
    ],
)
def test_create_product_invalid_data(client, auth_headers, payload):
    resp = client.post("/products", json=payload, headers=auth_headers)
    assert resp.status_code == 422


# ---------- GET /products/{id} ----------
def test_get_existing_product(client, created_product):
    resp = client.get(f"/products/{created_product['id']}")
    assert resp.status_code == 200
    assert resp.json() == created_product


def test_get_nonexistent_product(client):
    resp = client.get("/products/9999")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "Produto não encontrado"


def test_get_product_invalid_id_type(client):
    assert client.get("/products/abc").status_code == 422


# ---------- GET /products ----------
def test_list_products_empty(client):
    resp = client.get("/products")
    assert resp.status_code == 200
    assert resp.json() == []


def test_list_products_after_create(client, created_product):
    resp = client.get("/products")
    assert resp.status_code == 200
    assert len(resp.json()) == 1


# ---------- JWT / segurança (Exercício 4) ----------
def test_create_product_without_token_is_401(client, valid_product):
    assert client.post("/products", json=valid_product).status_code == 401


def test_create_product_with_invalid_token_is_401(client, valid_product):
    resp = client.post("/products", json=valid_product, headers={"Authorization": "Bearer lixo"})
    assert resp.status_code == 401


def test_login_wrong_password_is_401(client):
    client.post("/auth/register", json={"username": "ana", "password": "senha123"})
    resp = client.post("/auth/login", data={"username": "ana", "password": "errada"})
    assert resp.status_code == 401


def test_register_duplicate_user_is_409(client):
    creds = {"username": "ana", "password": "senha123"}
    assert client.post("/auth/register", json=creds).status_code == 201
    assert client.post("/auth/register", json=creds).status_code == 409


def test_password_is_hashed():
    from app.security import hash_password, verify_password
    hashed = hash_password("senha123")
    assert hashed != "senha123"
    assert verify_password("senha123", hashed)
    assert not verify_password("outra", hashed)


def test_expired_token_is_rejected(client, valid_product):
    from app.security import create_access_token
    client.post("/auth/register", json={"username": "ana", "password": "senha123"})
    expired = create_access_token("ana", expires_minutes=-1)
    resp = client.post("/products", json=valid_product, headers={"Authorization": f"Bearer {expired}"})
    assert resp.status_code == 401
