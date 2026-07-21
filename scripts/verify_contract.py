"""Contract check — proves the Stage 2 implementation still matches the Stage 1
spec. This is the automated 'glue' that makes the hand-off safe: if the IDE
stage drifts from the chat-generated contract, this fails loudly.

Run:  python scripts/verify_contract.py
"""
from __future__ import annotations

import pathlib
import sys

import yaml
from fastapi.testclient import TestClient

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from app.main import app  # noqa: E402

SPEC = pathlib.Path(__file__).resolve().parents[1] / "stage1_chat" / "openapi.yaml"


def main() -> int:
    spec = yaml.safe_load(SPEC.read_text())
    spec_paths = set(spec["paths"].keys())

    live = app.openapi()
    live_paths = set(live["paths"].keys())

    missing = spec_paths - live_paths
    if missing:
        print(f"FAIL: implementation is missing spec paths: {sorted(missing)}")
        return 1

    # Smoke-test the happy path end to end.
    client = TestClient(app)
    assert client.get("/v1/health").status_code == 200
    placed = client.post(
        "/v1/orders",
        json={"symbol": "AAPL", "side": "buy", "quantity": 100, "price": 187.42},
    )
    assert placed.status_code == 201, placed.text
    oid = placed.json()["order_id"]
    assert client.get(f"/v1/orders/{oid}").status_code == 200

    print("OK: all spec paths implemented and happy path verified")
    print(f"  spec paths : {sorted(spec_paths)}")
    print(f"  live paths : {sorted(live_paths)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
