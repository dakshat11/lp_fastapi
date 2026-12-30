from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from core.security import hash_password, verify_password, create_access_token, create_refresh_token
from models.users import Course, User
from schemas.users import (
    CourseCreate,
    CourseResponse,
    CourseUpdate,
    MessageResponse,
    UserCreate,
    UserResponse,
    UserUpdate,
)


from schemas.token import Token

def create_user_service(db: Session, user: UserCreate) -> UserResponse:
    db_user = User(
        username=user.username,
        email=user.email,
        phone=user.phone,
        created_at=datetime.now(timezone.utc),
        password_hash=hash_password(user.password),
    )

    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this username, email, or phone already exists.",
        )

    return UserResponse.model_validate(db_user)


def get_user_service(db: Session) -> list[User]:
    return db.query(User).order_by(User.id).all()


def get_user_by_id_service(db: Session, user_id: int) -> User:
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found.",
        )
    return db_user


def update_user_service(db: Session, user_id: int, user_update: UserUpdate) -> UserResponse:
    db_user = get_user_by_id_service(db, user_id)

    update_data = user_update.model_dump(exclude_unset=True, exclude_none=True)
    if "password" in update_data:
        db_user.password_hash = hash_password(update_data.pop("password"))

    for field, value in update_data.items():
        setattr(db_user, field, value)

    try:
        db.commit()
        db.refresh(db_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this username, email, or phone already exists.",
        )

    return UserResponse.model_validate(db_user)


def delete_user_service(db: Session, user_id: int) -> MessageResponse:
    db_user = get_user_by_id_service(db, user_id)
    db.delete(db_user)
    db.commit()
    return MessageResponse(message=f"User with id {user_id} deleted successfully.")


def create_course_service(db: Session, course: CourseCreate) -> CourseResponse:
    db_course = Course(
        name=course.name,
        category=course.category,
        duration=course.duration,
    )

    try:
        db.add(db_course)
        db.commit()
        db.refresh(db_course)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A course with this name already exists.",
        )

    return CourseResponse.model_validate(db_course)


def get_courses_service(db: Session) -> list[Course]:
    return db.query(Course).order_by(Course.id).all()


def get_course_by_id_service(db: Session, course_id: int) -> Course:
    db_course = db.query(Course).filter(Course.id == course_id).first()
    if not db_course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with id {course_id} not found.",
        )
    return db_course


def update_course_service(
    db: Session, course_id: int, course_update: CourseUpdate
) -> CourseResponse:
    db_course = get_course_by_id_service(db, course_id)

    update_data = course_update.model_dump(exclude_unset=True, exclude_none=True)
    for field, value in update_data.items():
        setattr(db_course, field, value)

    try:
        db.commit()
        db.refresh(db_course)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A course with this name already exists.",
        )

    return CourseResponse.model_validate(db_course)


def delete_course_service(db: Session, course_id: int) -> MessageResponse:
    db_course = get_course_by_id_service(db, course_id)
    db.delete(db_course)
    db.commit()
    return MessageResponse(message=f"Course with id {course_id} deleted successfully.")



def login_user_service(db:Session, user_cred) -> Token:
    db_user = db.query(User).filter(User.email == user_cred.email)

    if not db_user or not verify_password(user_cred.password, db_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token_data = {
        'sub_id' : db_user.id
    }

    access_token= create_access_token(token_data)
    refresh_token= create_refresh_token(token_data)


    return Token(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer"
    )
