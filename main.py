from fastapi import FastAPI, Depends, HTTPException
import services, model, schemas
from db import get_db, engine
from sqlalchemy.orm import Session


app = FastAPI()

@app.get("/books", response_model=list[schemas.Book])
def get_books(db: Session = Depends(get_db)):
    return services.get_books(db)

@app.post("/create", response_model=schemas.Book)
def create_new_book(book: schemas.BookBase, db: Session = Depends(get_db)):
    return services.create_book(db, book)

@app.get("/book/{id}", response_model=schemas.Book)
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    book = services.get_book_by_id(db, id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book