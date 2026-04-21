from model import BookArc
from sqlalchemy.orm import Session
from schemas import BookBase


def create_book(db: Session, data:BookBase):
    print(data.model_dump(), data)
    book_instance = BookArc(**data.model_dump())
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return book_instance

def get_books(db:Session):
   return db.query(BookArc).all()

def get_book_by_id(db: Session, id: int):
    return db.query(BookArc).filter(BookArc.id == id).first()
