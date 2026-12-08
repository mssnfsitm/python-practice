from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


class OrderItem(BaseModel):
    brand: Literal["Dell", "HP", "Lenovo"]
    quantity: int = Field(ge=1)


class OrderIn(BaseModel):
    customer: str = Field(min_length=1)
    items: list[OrderItem] = Field(min_length=1)

    @field_validator("customer")
    @classmethod
    def fix_customer(cls, value: str) -> str:
        value = value.strip()
        return value


class OrderOut(BaseModel):
    customer: str
    total_items: int


@app.post("/orders", response_model=OrderOut, status_code=201)
def add_order(order: OrderIn):
    total = 0
    for item in order.items:
        total = total + item.quantity
    return {"customer": order.customer, "total_items": total}

