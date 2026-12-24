from schemas.users import UserCreate, UserResponse
from models.users import User
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from core.security import hash_password


def create_user_service(db: Session, user: UserCreate) -> UserResponse:
    db_user = User(
        username = user.username,
        email = user.email,
        phone = user.phone,
        created_at = datetime.now(timezone.utc),
        password_hash = hash_password(user.password)  # Assuming you have a function to hash the password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return UserResponse(
        id = db_user.id,
        username = db_user.username,
        email = db_user.email,
        phone = db_user.phone,
        created_at = db_user.created_at
    )



def get_user_service(db: Session) -> User:
    query = db.query(User)

    return query.all()