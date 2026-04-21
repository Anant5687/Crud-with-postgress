from pydantic import BaseModel

class BookBase(BaseModel):
    title: str
    description: str
    author: str
    year: int


class UpdateBook(BookBase):
    pass


class Book(BookBase):
    id: int

    class Config:
        from_attributes = True