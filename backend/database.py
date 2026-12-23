from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# TODO: move credentials to .env file
DATABASE_URL = (
    "postgresql+psycopg://velvet-worm-user:3.141592@localhost:5432/velvetworm_db"
)

engine = create_engine(DATABASE_URL)

# Setting autocommit and autoflush to False for learning
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
