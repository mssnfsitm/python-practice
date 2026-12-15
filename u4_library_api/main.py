from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse


BOOKS = {
    1: {"title": "Dune", "borrowed": False},
    2: {"title": "1984", "borrowed": True},
}


class BookError(ValueError):
    """Raised when book data is invalid."""


app = FastAPI()


@app.exception_handler(BookError)
async def handle_book_error(request: Request, exc: BookError):
    return JSONResponse(
        status_code=400,
        content={"error": "book_error", "detail": str(exc)},
    )


@app.get("/books/{book_id}")
def check_book(book_id: int):
    if book_id not in BOOKS:
        raise HTTPException(status_code=404, detail="Book not found")
    return BOOKS[book_id]


@app.post("/books/{book_id}/borrow")
def borrow_book(book_id: int):
    if book_id not in BOOKS:
        raise HTTPException(status_code=404, detail="Book not found")
    elif BOOKS[book_id]["borrowed"]:
        raise BookError("Book is already borrowed")
    else:
        BOOKS[book_id]["borrowed"] = True
        return BOOKS[book_id]
