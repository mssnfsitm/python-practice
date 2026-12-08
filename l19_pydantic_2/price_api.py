from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field, model_validator

app = FastAPI()


class LaptopIn(BaseModel):
    brand: str
    ram_gb: int = Field(ge=4, le=128)
    condition: Literal["new", "good", "worn"] = "good"


    model_config = {
        "json_schema_extra": {
            "examples": [
                {"brand": "Dell", "ram_gb": 16, "condition": "good"},
            ]
        }
    }


    @model_validator(mode="after")
    def check_new_has_enough_ram(self):
        if self.condition == "new" and self.ram_gb < 8:
            raise ValueError("new laptop must have at least 8 GB RAM")
        return self


class PriceOut(BaseModel):
    brand: str
    price_pln: float


@app.post("/price", response_model=PriceOut)
def estimate_price(laptop: LaptopIn):
    price = 1000 + laptop.ram_gb * 100
    return {"brand": laptop.brand, "price_pln": price, "secret": "internal note"}


