"""Pydantic models — scaffolded (Stage 2) directly from the OpenAPI schemas
produced by the chat AI in Stage 1. Field constraints mirror the spec:
symbol.minLength=1, side.enum, quantity/price exclusiveMinimum=0.
"""
from __future__ import annotations

from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


class Side(str, Enum):
    buy = "buy"
    sell = "sell"


class OrderRequest(BaseModel):
    symbol: str = Field(min_length=1, examples=["AAPL"])
    side: Side
    quantity: int = Field(gt=0, examples=[100])
    price: float = Field(gt=0, examples=[187.42])


class Order(BaseModel):
    order_id: UUID
    symbol: str
    side: Side
    quantity: int
    price: float
    notional: float
    status: str = "accepted"


class Health(BaseModel):
    status: str = "ok"
