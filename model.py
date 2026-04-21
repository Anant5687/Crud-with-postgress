from db import Base
from sqlalchemy import Column, Integer, String


class BookArc(Base):
    __tablename__ = "Books"

    id = Column(Integer, primary_key=True, index=True)
    title= Column(String)
    description= Column(String)
    author= Column(String)
    year= Column(Integer)