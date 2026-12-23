from core.database import Base
from sqlalchemy import Column, Integer, String, DateTime, Enum
from enum import Enum  as PyEnum



class CourseCategory(PyEnum):
    DEVELOPMENT = "Development"
    DESIGN = "Design"
    MARKETING = "Marketing"
    ANALYTICS = "Analytics"
    SUPPORT = "Support"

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

    id = Column(Integer, primary_key= True, nullable= False)
    name = Column(String, unique= True, nullable= False)
    category= Column(Enum(CourseCategory), nullable=False)
    duration = Column(Integer, nullable=False)