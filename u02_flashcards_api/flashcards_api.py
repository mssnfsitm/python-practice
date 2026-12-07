from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class Card(BaseModel):
    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)


cards = [
    Card(question="Co znaczy 201?", answer="Created"),
    Card(question="Co znaczy 404?", answer="Not found")
]


@app.get("/cards")
def get_cards():
    return cards


@app.get("/cards/{card_id}")
def get_one_card(card_id: int):
    if card_id >= len(cards):
        raise HTTPException(status_code=404, detail="Card not found")
    return {"id": card_id, "name": cards[card_id]}


@app.post("/cards", status_code=201)
def add_card(card: Card):
    cards.append(card)
    return card

