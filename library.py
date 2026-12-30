# Problem 6 — Mini-Exercise: Library API
# Run with: uvicorn library:app --reload

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class BookCreate(BaseModel):
    title: str
    author: str
    available: bool = True


books = [
    {"id": 1, "title": "Wings of Fire", "author": "A.P.J. Abdul Kalam", "available": True},
    {"id": 2, "title": "Godan", "author": "Munshi Premchand", "available": False},
    {"id": 3, "title": "Malgudi Days", "author": "R.K. Narayan", "available": True},
]


@app.get("/books")
def get_books(available: bool | None = None):
    if available is None:
        return books

    filtered = []
    for book in books:
        if book["available"] == available:
            filtered.append(book)
    return filtered


@app.get("/books/stats")
def get_book_stats():
    available_count = 0
    for book in books:
        if book["available"]:
            available_count = available_count + 1

    return {
        "total": len(books),
        "available": available_count,
    }


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.post("/books", status_code=201)
def create_book(new_book: BookCreate):
    for book in books:
        if book["title"].lower() == new_book.title.lower():
            raise HTTPException(status_code=400, detail="Duplicate book title")

    created = {
        "id": len(books) + 1,
        "title": new_book.title,
        "author": new_book.author,
        "available": new_book.available,
    }
    books.append(created)
    return created
