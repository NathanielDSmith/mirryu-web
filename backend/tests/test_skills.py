def _auth_header(client):
    client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    res = client.post("/auth/login", json={"email": "test@example.com", "password": "secret123"})
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_skill(client):
    headers = _auth_header(client)
    response = client.post("/skills/", json={
        "name": "Python",
        "domain": "backend",
        "proficiency": 4,
        "last_used_date": "2026-06-01"
    }, headers=headers)
    assert response.status_code == 201
    assert response.json()["name"] == "Python"


def test_list_skills(client):
    headers = _auth_header(client)
    client.post("/skills/", json={"name": "Python", "domain": "backend", "proficiency": 4}, headers=headers)
    client.post("/skills/", json={"name": "React", "domain": "frontend", "proficiency": 3}, headers=headers)
    response = client.get("/skills/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_skill(client):
    headers = _auth_header(client)
    create = client.post("/skills/", json={"name": "Python", "domain": "backend", "proficiency": 3}, headers=headers)
    skill_id = create.json()["id"]
    response = client.put(f"/skills/{skill_id}", json={"name": "Python", "domain": "backend", "proficiency": 5}, headers=headers)
    assert response.status_code == 200
    assert response.json()["proficiency"] == 5


def test_delete_skill(client):
    headers = _auth_header(client)
    create = client.post("/skills/", json={"name": "Python", "domain": "backend", "proficiency": 3}, headers=headers)
    skill_id = create.json()["id"]
    client.delete(f"/skills/{skill_id}", headers=headers)
    response = client.get("/skills/", headers=headers)
    assert len(response.json()) == 0


def test_skills_require_auth(client):
    response = client.get("/skills/")
    assert response.status_code == 401
