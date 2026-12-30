from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.users import (
    CourseCreate,
    CourseResponse,
    CourseUpdate,
    MessageResponse,
    UserCreate,
    UserResponse,
    UserUpdate,
    UserLogin
)
from services.users import (
    create_course_service,
    create_user_service,
    delete_course_service,
    delete_user_service,
    get_course_by_id_service,
    get_courses_service,
    get_user_by_id_service,
    get_user_service,
    update_course_service,
    update_user_service,

    login_user_service
)
from schemas.token import Token

router = APIRouter()



@router.post("/login", response_model = Token)
def login_user(user_cred: UserLogin, db: Session = Depends(get_db)):
    return login_user_service(user_cred, db)


@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["Users"])
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user."""
    return create_user_service(db, user)


@router.get("/users", response_model=list[UserResponse], tags=["Users"])
def get_users(db: Session = Depends(get_db)):
    """Get all users."""
    return get_user_service(db)


@router.get("/users/{user_id}", response_model=UserResponse, tags=["Users"])
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get a user by ID."""
    return get_user_by_id_service(db, user_id)


@router.put("/users/{user_id}", response_model=UserResponse, tags=["Users"])
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    """Update a user by ID."""
    return update_user_service(db, user_id, user)


@router.delete("/users/{user_id}", response_model=MessageResponse, tags=["Users"])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Delete a user by ID."""
    return delete_user_service(db, user_id)


@router.post("/courses", response_model=CourseResponse, status_code=status.HTTP_201_CREATED, tags=["Courses"])
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    """Create a new course."""
    return create_course_service(db, course)


@router.get("/courses", response_model=list[CourseResponse], tags=["Courses"])
def get_courses(db: Session = Depends(get_db)):
    """Get all courses."""
    return get_courses_service(db)


@router.get("/courses/{course_id}", response_model=CourseResponse, tags=["Courses"])
def get_course(course_id: int, db: Session = Depends(get_db)):
    """Get a course by ID."""
    return get_course_by_id_service(db, course_id)


@router.put("/courses/{course_id}", response_model=CourseResponse, tags=["Courses"])
def update_course(course_id: int, course: CourseUpdate, db: Session = Depends(get_db)):
    """Update a course by ID."""
    return update_course_service(db, course_id, course)


@router.delete("/courses/{course_id}", response_model=MessageResponse, tags=["Courses"])
def delete_course(course_id: int, db: Session = Depends(get_db)):
    """Delete a course by ID."""
    return delete_course_service(db, course_id)
