def _auth_header(client):
    client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    res = client.post("/auth/login", json={"email": "test@example.com", "password": "secret123"})
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_cert(client):
    headers = _auth_header(client)
    response = client.post("/certifications/", json={
        "name": "AWS Cloud Practitioner",
        "issuer": "Amazon",
        "issued_date": "2025-01-01",
        "expiry_date": "2028-01-01"
    }, headers=headers)
    assert response.status_code == 201
    assert response.json()["name"] == "AWS Cloud Practitioner"


def test_list_certs(client):
    headers = _auth_header(client)
    client.post("/certifications/", json={"name": "AWS Cloud Practitioner", "issuer": "Amazon"}, headers=headers)
    response = client.get("/certifications/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_delete_cert(client):
    headers = _auth_header(client)
    create = client.post("/certifications/", json={"name": "AWS Cloud Practitioner", "issuer": "Amazon"}, headers=headers)
    cert_id = create.json()["id"]
    client.delete(f"/certifications/{cert_id}", headers=headers)
    response = client.get("/certifications/", headers=headers)
    assert len(response.json()) == 0


def test_certs_require_auth(client):
    response = client.get("/certifications/")
    assert response.status_code == 401
