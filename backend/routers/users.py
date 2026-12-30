from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models.user import User
from schemas.user import LoginRequest, LoginResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/login", response_model=LoginResponse)
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    stmt = select(User).where(User.username == credentials.username)

    user = db.execute(stmt).scalar_one_or_none()

    # TODO: Implement password hashing
    if user is None or user.password_hash != credentials.password:
        if user is not None:
            print(f"Debug: {user.password_hash}")
        return LoginResponse(success=False, message="Invalid username or password")

    return LoginResponse(success=True, user_id=user.id, message="Login successful")
