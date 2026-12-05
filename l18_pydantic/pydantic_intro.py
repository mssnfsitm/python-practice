from dataclasses import dataclass
from pydantic import BaseModel, Field, ValidationError


@dataclass
class LaptopDC:
    brand: str
    price: float


laptop = LaptopDC(brand="Dell", price="bardzo drogo")
print(laptop)
print(laptop.price * 2)


class Laptop(BaseModel):
    brand: str = Field(min_length=2, max_length=30)
    price: float = Field(gt=0)
    ram_gb: int = Field(ge=4, le=128)
    condition: str = "good"
    weight_kg: float | None = None


good = Laptop(brand="Dell", price=3500, ram_gb=16)

print(good)

try:
    bad = Laptop(brand="D", price="bardzo drogo", ram_gb=2)
    print(bad)
except ValidationError as error:
    print("Invalid laptop:", error)

print("Program works further")

data = {"brand": "Lenovo", "price": "4200", "ram_gb": 32}

laptop = Laptop.model_validate(data)
print(laptop)
print(type(laptop.price))

back = laptop.model_dump()
print(back)
print(type(back))