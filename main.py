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