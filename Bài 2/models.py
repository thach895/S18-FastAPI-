from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


# ==========================
# Student
# ==========================
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_code = Column(String(20), unique=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    status = Column(String(20), nullable=False, default="ACTIVE")

    # 1 Student -> N Registrations
    registrations = relationship(
        "Registration",
        back_populates="student",
        cascade="all, delete-orphan"
    )


# ==========================
# Workshop
# ==========================
class Workshop(Base):
    __tablename__ = "workshops"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    description = Column(String(500))
    maximum_participants = Column(Integer, nullable=False)
    status = Column(String(20), nullable=False, default="OPEN")
    start_time = Column(DateTime, nullable=False)

    # 1 Workshop -> N Registrations
    registrations = relationship(
        "Registration",
        back_populates="workshop",
        cascade="all, delete-orphan"
    )


# ==========================
# Registration
# ==========================
class Registration(Base):
    __tablename__ = "registrations"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    workshop_id = Column(
        Integer,
        ForeignKey("workshops.id"),
        nullable=False
    )

    registered_at = Column(DateTime, nullable=False)

    status = Column(
        String(20),
        nullable=False,
        default="REGISTERED"
    )

    # N -> 1 Student
    student = relationship(
        "Student",
        back_populates="registrations"
    )

    # N -> 1 Workshop
    workshop = relationship(
        "Workshop",
        back_populates="registrations"
    )