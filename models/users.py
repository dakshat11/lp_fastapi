from enum import Enum as PyEnum

from sqlalchemy import Column, DateTime, Enum as SAEnum, Integer, String

from core.database import Base


class CourseCategory(str, PyEnum):
    Development = "Development"
    Design = "Design"
    Marketing = "Marketing"
    Analytics = "Analytics"
    Support = "Support"


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, nullable=False)
    password_hash = Column(String, nullable=False)


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, nullable=False, index=True)
    name = Column(String, unique=True, nullable=False)
    category = Column(
        SAEnum(
            CourseCategory,
            name="coursecategory",
            values_callable=lambda enum_cls: [e.name.upper() for e in enum_cls],
        ),
        nullable=False,
    )
    duration = Column(Integer, nullable=False)
