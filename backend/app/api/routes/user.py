from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.user import UserCreate, User

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", response_model=User)
async def register_user(user: UserCreate, db: Session = Depends(get_db)):
    # placeholder logic
    return User(id=1, username=user.username)
