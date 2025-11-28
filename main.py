from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

# Sample database
books_db = [
    {"id": 1, "title": "Python Programming", "author": "Eric Matthes"},
    {"id": 2, "title": "FastAPI", "author": "Sebastiaan den Veen"}
]

class Book(BaseModel):
    id: int
    title: str
    author: str


# GET endpoint
@app.get(
    "/books/",
    summary="Get a list of books",
    response_model=List[Book],
    tags=["Books"]
)
async def get_books(
    limit: int = Query(10, ge=1, description="Max number of results"),
    offset: int = Query(0, ge=0, description="Starting index")
):
    if offset >= len(books_db):
        raise HTTPException(status_code=404, detail="No books found")

    books = [Book(**b) for b in books_db[offset:]]
    return books[:limit]
    
# HEALTH endpoint corretto
@app.get(
    "/health/",
    summary="API health status",
    tags=["Health"]
)
async def get_health():
    return {"status": "API running"}
    

# POST endpoint
@app.post(
    "/books/",
    summary="Add a new book",
    status_code=201,
    responses={201: {"description": "Book created successfully"}},
    tags=["Books"]
)
async def create_book(book_data: Book):

    # Ensure unique ID or auto-generate
    new_id = max(b["id"] for b in books_db) + 1
    books_db.append({"id": new_id, **book_data.dict(exclude={"id"})})

    return {
        "message": f"Book '{book_data.title}' by {book_data.author} added to database",
        "id": new_id
    }

