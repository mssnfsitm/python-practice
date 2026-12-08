from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator


class Screen(BaseModel):
    size_inch: float = Field(gt=10, le=20)
    resolution: str

    @field_validator("resolution")
    @classmethod
    def check_resolutions(cls, value: str) -> str:
        if "x" not in value:
            raise ValueError("resolution must look like 1920x1080")
        return value


class Laptop(BaseModel):
    brand: str
    price: float = Field(gt=0)
    screen: Screen
    condition: Literal["new", "good", "worn"] = "good"

    @field_validator("brand")
    @classmethod
    def fix_brand(cls, value: str) -> str:
        value = value.strip().capitalize()
        return value


data = {
    "brand": "Dell",
    "price": 3500,
    "screen": {"size_inch": 15.6, "resolution": "1920x1080"},
}

laptop = Laptop.model_validate(data)
print(laptop.screen.size_inch)
print(type(laptop.screen))


bad_data = {
    "brand": "Asus",
    "price": 4000,
    "screen": {"size_inch": 25, "resolution": "2560x1440"},
}

try:
    Laptop.model_validate(bad_data)
except ValidationError as error:
    print(error)


class Cart(BaseModel):
    owner: str
    laptops: list[Laptop] = Field(min_length=1)


cart_data = {
    "owner": "Dawid",
    "laptops": [
        {"brand": "Dell", "price": 3500, "screen": {"size_inch": 15.6, "resolution": "1920x1080"}},
        {"brand": "HP", "price": -100, "screen": {"size_inch": 14, "resolution": "1920x1080"}},
    ],
}

try:
    Cart.model_validate(cart_data)
except ValidationError as error:
    print(error)


worn_data = {
    "brand": "Lenovo",
    "price": 2000,
    "screen": {"size_inch": 14, "resolution": "1920x1080"},
    "condition": "worn",
}
print(Laptop.model_validate(worn_data).condition)

broken_data = {
    "brand": "Acer",
    "price": 1500,
    "screen": {"size_inch": 15.6, "resolution": "1920x1080"},
    "condition": "broken",
}

try:
    Laptop.model_validate(broken_data)
except ValidationError as error:
    print(error)


brand_data = {
    "brand": " dELL ",
    "price": 1500,
    "screen": {"size_inch": 15.6, "resolution": "1920x1080"},
    "condition": "good",
}

print(Laptop.model_validate(brand_data).brand)


