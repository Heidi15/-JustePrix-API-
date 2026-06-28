# tests/test_auth.py
def test_register(client):
    resp = client.post("/auth/register", json={
        "username": "alice",
        "email": "alice@test.com",
        "password": "secret123",
    })
    assert resp.status_code == 201
    assert resp.json()["total_points"] == 0
    assert resp.json()["rounds_won"] == 0


def test_register_duplicate_username(client):
    data = {"username": "alice", "email": "a@test.com", "password": "secret"}
    client.post("/auth/register", json=data)
    resp = client.post("/auth/register", json={**data, "email": "b@test.com"})
    assert resp.status_code == 400


def test_login_ok(client):
    client.post("/auth/register", json={
        "username": "alice", "email": "a@test.com", "password": "secret123"
    })
    resp = client.post("/auth/login", data={
        "username": "alice", "password": "secret123"
    })
    assert resp.status_code == 200
    assert "access_token" in resp.json()
