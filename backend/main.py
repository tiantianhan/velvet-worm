from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import SessionLocal

print("Running main.py...")

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello from Velvet Worm Python backend!"}


# Allow requests from the React development server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Provide a database session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT id, content, created_at FROM notes ORDER BY id"))

    return [
        {"id": row.id, "content": row.content, "created_at": row.created_at.isoformat()}
        for row in result
    ]


@app.post("/notes")
def add_note(db: Session = Depends(get_db)):
    result = db.execute(
        text(
            "INSERT INTO notes (content) VALUES (:content) RETURNING id, content, created_at"
        ),
        {"content": "A velvet worm has many legs."},
    )

    row = result.fetchone()
    db.commit()

    return {
        "id": row.id,
        "content": row.content,
        "created_at": row.created_at.isoformat(),
    }
