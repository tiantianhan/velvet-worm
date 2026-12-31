from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from database import get_db
from sqlalchemy import text

router = APIRouter(prefix="/notes", tags=["Users"])


@router.get("")
def get_notes(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT id, content, created_at FROM notes ORDER BY id"))

    return [
        {"id": row.id, "content": row.content, "created_at": row.created_at.isoformat()}
        for row in result
    ]


@router.post("")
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
