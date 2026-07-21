"""Investor Orders API — FastAPI implementation.

Stage 2 artifact: this is what an IDE-based AI assistant (Copilot / Cursor /
Claude in an IDE) scaffolds when you open the repo, drop in the Stage 1
`openapi.yaml`, and prompt: "implement this spec as a FastAPI app with an
in-memory store, matching every path, status code, and validation constraint."

The endpoints, status codes, and validation all trace back to the OpenAPI
contract from Stage 1 — that traceability is the whole point of the hand-off.
"""
from __future__ import annotations

from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException

from .models import Health, Order, OrderRequest

app = FastAPI(title="Investor Orders API", version="1.0.0")

# Simple in-memory store; a real deployment would swap this for a database.
_ORDERS: dict[UUID, Order] = {}


@app.get("/v1/health", response_model=Health)
def get_health() -> Health:
    return Health()


@app.post("/v1/orders", response_model=Order, status_code=201)
def place_order(req: OrderRequest) -> Order:
    order = Order(
        order_id=uuid4(),
        symbol=req.symbol,
        side=req.side,
        quantity=req.quantity,
        price=req.price,
        notional=round(req.quantity * req.price, 2),
        status="accepted",
    )
    _ORDERS[order.order_id] = order
    return order


@app.get("/v1/orders/{order_id}", response_model=Order)
def get_order(order_id: UUID) -> Order:
    order = _ORDERS.get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
