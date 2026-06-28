def test_register(client):
    response = client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    assert response.status_code == 201
    assert "access_token" in response.json()


def test_register_duplicate_email(client):
    payload = {"email": "test@example.com", "password": "secret123"}
    client.post("/auth/register", json=payload)
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 400


def test_login(client):
    client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    response = client.post("/auth/login", json={"email": "test@example.com", "password": "secret123"})
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client):
    client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    response = client.post("/auth/login", json={"email": "test@example.com", "password": "wrongpassword"})
    assert response.status_code == 401


def test_login_unknown_email(client):
    response = client.post("/auth/login", json={"email": "nobody@example.com", "password": "secret123"})
    assert response.status_code == 401
