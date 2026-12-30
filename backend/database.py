from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# TODO: move credentials to .env file
DATABASE_URL = (
    "postgresql+psycopg://velvet-worm-user:3.141592@localhost:5432/velvetworm_db"
)


class Base(DeclarativeBase):
    pass


engine = create_engine(DATABASE_URL)

# Setting autocommit and autoflush to False for learning
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Provide a database session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
