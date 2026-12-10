from contextlib import asynccontextmanager
import json
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator


class Customer(BaseModel):
    name: str = Field(min_length=2)
    city: str = Field(min_length=1)

    @field_validator("name")
    @classmethod
    def fix_name(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 2:
            raise ValueError("Name is too short")
        return value


class Order(BaseModel):
    customer: Customer
    pizza: Literal["margherita", "pepperoni", "hawaiian"]
    quantity: int = Field(ge=1, le=10)


class OrderOut(BaseModel):
    total_pln: float


@asynccontextmanager
async def lifespan(app: FastAPI):
    with open("menu.json", encoding="utf-8") as file:
        app.state.menu = json.load(file)
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/order", response_model=OrderOut)
def create_order(order: Order):
    result = app.state.menu[order.pizza] * order.quantity
    return {"total_pln": result}