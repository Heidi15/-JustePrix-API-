# tests/test_round.py
from tests.conftest import register_and_login


def create_item(client, token, price=500.0):
    return client.post("/items/", json={
        "name": "Lave-vaisselle",
        "description": "12 couverts, A+++",
        "category": "Électroménager",
        "real_price": price,
    }, headers={"Authorization": f"Bearer {token}"}).json()


def test_full_game_flow(client):
    token1 = register_and_login(client, "alice")
    token2 = register_and_login(client, "bob")

    item = create_item(client, token1, price=500.0)

    # Créer une manche
    round_ = client.post("/rounds/", json={"item_id": item["id"]},
        headers={"Authorization": f"Bearer {token1}"}).json()
    assert round_["status"] == "waiting"

    # Rejoindre → démarre les enchères
    client.post(f"/rounds/{round_['id']}/join",
        headers={"Authorization": f"Bearer {token1}"})

    # Alice enchérit 480€ (sans dépasser)
    resp = client.post(f"/rounds/{round_['id']}/bid",
        json={"amount": 480.0},
        headers={"Authorization": f"Bearer {token1}"})
    assert resp.status_code == 200

    # Bob enchérit 520€ (dépasse)
    client.post(f"/rounds/{round_['id']}/bid",
        json={"amount": 520.0},
        headers={"Authorization": f"Bearer {token2}"})

    # Résolution
    result = client.post(f"/rounds/{round_['id']}/resolve",
        headers={"Authorization": f"Bearer {token1}"}).json()

    assert result["real_price"] == 500.0
    assert result["winner_username"] == "alice"  # 480 < 500, plus proche sans dépasser
    assert result["winning_bid"] == 480.0


def test_bid_twice_forbidden(client):
    token = register_and_login(client)
    item = create_item(client, token, price=100.0)
    round_ = client.post("/rounds/", json={"item_id": item["id"]},
        headers={"Authorization": f"Bearer {token}"}).json()
    client.post(f"/rounds/{round_['id']}/join",
        headers={"Authorization": f"Bearer {token}"})
    client.post(f"/rounds/{round_['id']}/bid",
        json={"amount": 90.0}, headers={"Authorization": f"Bearer {token}"})

    resp = client.post(f"/rounds/{round_['id']}/bid",
        json={"amount": 95.0}, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 400


def test_all_bids_exceed_price(client):
    """Si tout le monde dépasse → plus proche quand même gagne."""
    token1 = register_and_login(client, "alice")
    token2 = register_and_login(client, "bob")

    item = create_item(client, token1, price=100.0)
    round_ = client.post("/rounds/", json={"item_id": item["id"]},
        headers={"Authorization": f"Bearer {token1}"}).json()
    client.post(f"/rounds/{round_['id']}/join",
        headers={"Authorization": f"Bearer {token1}"})

    client.post(f"/rounds/{round_['id']}/bid",
        json={"amount": 110.0}, headers={"Authorization": f"Bearer {token1}"})
    client.post(f"/rounds/{round_['id']}/bid",
        json={"amount": 150.0}, headers={"Authorization": f"Bearer {token2}"})

    result = client.post(f"/rounds/{round_['id']}/resolve",
        headers={"Authorization": f"Bearer {token1}"}).json()

    # Alice (110) plus proche que Bob (150) du vrai prix (100)
    assert result["winner_username"] == "alice"


def test_leaderboard(client):
    token = register_and_login(client)
    resp = client.get("/leaderboard/")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
