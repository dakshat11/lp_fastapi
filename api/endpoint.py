from schemas.users import UserCreate, UserResponse
from services.users import create_user_service, get_user_service
from fastapi import APIRouter, Depends
from core.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db) ):

    """
    Create a new user.
    """
    return create_user_service(db, user)

@router.get("/users", response_model = list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return get_user_service(db)