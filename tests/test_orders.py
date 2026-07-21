"""End-to-end tests — also scaffolded in Stage 2 from the spec's status codes
and constraints. Each test asserts a behavior the Stage 1 contract promised.
"""
from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/v1/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_place_order_computes_notional_and_id():
    r = client.post(
        "/v1/orders",
        json={"symbol": "AAPL", "side": "buy", "quantity": 100, "price": 187.42},
    )
    assert r.status_code == 201
    body = r.json()
    assert body["notional"] == 18742.0          # 100 * 187.42
    assert body["status"] == "accepted"
    assert body["order_id"]                       # UUID assigned by server


def test_round_trip_get_order():
    placed = client.post(
        "/v1/orders",
        json={"symbol": "MSFT", "side": "sell", "quantity": 5, "price": 400},
    ).json()
    r = client.get(f"/v1/orders/{placed['order_id']}")
    assert r.status_code == 200
    assert r.json()["symbol"] == "MSFT"


def test_unknown_order_is_404():
    r = client.get(f"/v1/orders/{uuid4()}")
    assert r.status_code == 404


def test_validation_rejects_bad_input():
    # quantity must be > 0, side must be an enum member, symbol non-empty
    for bad in (
        {"symbol": "AAPL", "side": "buy", "quantity": 0, "price": 10},
        {"symbol": "AAPL", "side": "hold", "quantity": 1, "price": 10},
        {"symbol": "", "side": "buy", "quantity": 1, "price": 10},
        {"symbol": "AAPL", "side": "buy", "quantity": 1, "price": -5},
    ):
        r = client.post("/v1/orders", json=bad)
        assert r.status_code == 422, bad
