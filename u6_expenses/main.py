import os
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class ExpenseIn(BaseModel):
    name: str = Field(min_length=1)
    amount: float = Field(gt=0)


def check_api_key(x_api_key: Annotated[str | None, Header()] = None):
    expected_key = os.getenv("API_KEY")
    if not expected_key or x_api_key != expected_key:
        raise HTTPException(status_code=401, detail="Invalid API key")


router = APIRouter(prefix="/v1", dependencies=[Depends(check_api_key)])


@router.post("/expenses/summary")
def expenses_summary(
    expenses: Annotated[list[ExpenseIn], Field(min_length=1, max_length=100)],
    min_amount: float = 0,
):
    total = 0
    count = 0
    for expense in expenses:
        if expense.amount >= min_amount:
            total += expense.amount
            count += 1

    return {"total": total, "count": count}


app.include_router(router)
