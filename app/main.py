from typing import List

from fastapi import FastAPI, Depends, HTTPException
from scalar_fastapi import get_scalar_api_reference
from sqlmodel import select, Session

from typing import Sequence

from app.database import BookModel, get_db_session
from app.settings import settings
from app.schema import BookRead, BookCreate

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    docs_url=settings.DOC_URL,
    redoc_url=settings.REDOC_URL,
)


@app.get("/books", response_model=List[BookRead])
def get_books(db: Session = Depends(get_db_session)):
    books_models = db.exec(select(BookModel)).all()
    books: List[BookRead] = [BookRead(id=book.id, name=book.name, description= book.description, is_active= book.is_active) for book in books_models]
    return books


@app.post("/books", response_model=BookRead)
def create_book(book: BookCreate, db: Session = Depends(get_db_session)):
    book_model: BookModel = BookModel(name=book.name, description=book.description, is_active=book.is_active
    )
    db.add(book_model)
    db.commit()
    db.refresh(book_model)
    return BookRead(id=book_model.id, name=book_model.name, description=book_model.description, is_active=book_model.is_active)


@app.get("/books/{book_id}", response_model=BookRead)
def get_book(book_id: int, db: Session = Depends(get_db_session)):
    book_model = db.get(BookModel, book_id)
    if not book_model:
        raise HTTPException(status_code=404, detail="Book not found")
    return BookRead(
        id=book_model.id,
        name=book_model.name,
        description=book_model.description,
        is_active=book_model.is_active
    )


@app.put("/books/{book_id}", response_model=BookRead)
def update_book(book_id: int, book: BookCreate, db: Session = Depends(get_db_session)):
    book_model = db.get(BookModel, book_id)
    if not book_model:
        raise HTTPException(status_code=404, detail="Book not found")

    book_model_data = book.model_dump(exclude_unset=True)
    for key, value in book_model_data.items():
        setattr(book_model, key, value)

    db.add(book_model)
    db.commit()
    db.refresh(book_model)
    return BookRead(
        id=book_model.id,
        name=book_model.name,
        description=book_model.description,
        is_active=book_model.is_active
    )


@app.delete("/books/{book_id}", response_model=BookRead)
def delete_book(book_id: int, db: Session = Depends(get_db_session)):
    book_model = db.get(BookModel, book_id)
    if not book_model:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book_model)
    db.commit()
    return BookRead(
        id=book_model.id,
        name=book_model.name,
        description=book_model.description,
        is_active=book_model.is_active
    )


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    if app.openapi_url is None:
        raise ValueError("OpenAPI URL is not set.")

    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title or "FastAPI Application",
    )


