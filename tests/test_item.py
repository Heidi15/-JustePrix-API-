# tests/test_item.py
from tests.conftest import register_and_login


def test_create_item(client):
    token = register_and_login(client)
    resp = client.post("/items/", json={
        "name": "iPhone 15",
        "description": "Smartphone Apple dernière génération",
        "category": "Électronique",
        "real_price": 1199.00,
    }, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 201
    assert resp.json()["real_price"] == 1199.0


def test_list_items_public(client):
    token = register_and_login(client)
    client.post("/items/", json={
        "name": "Machine à café",
        "description": "Expresso automatique",
        "category": "Électroménager",
        "real_price": 299.0,
    }, headers={"Authorization": f"Bearer {token}"})

    resp = client.get("/items/", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    # Le vrai prix ne doit PAS être dans la réponse publique
    assert "real_price" not in resp.json()[0]
