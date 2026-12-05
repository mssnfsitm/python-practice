from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

phones = []


class Phone(BaseModel):
    brand: str = Field(min_length=2, max_length=20)
    storage_gb: int = Field(ge=32, le=1024)
    price: float = Field(gt=0)
    is_new: bool = True


@app.post("/phones", status_code=201)
def add_phone(phone: Phone):
    phones.append(phone)
    return phone


@app.get("/phones")
def list_phones():
    return phones