from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:1234@localhost:5432/bookstore"

engine = create_engine(SQLALCHEMY_DATABASE_URL);

sessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = sessionLocal()

    try:
        yield db
    finally:
        db.close()


def create_db():
    Base.metadata.create_all(bind=engine)
