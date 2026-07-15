from pydantic import BaseModel, EmailStr
from datetime import datetime


# ==========================
# Student
# ==========================

class StudentCreate(BaseModel):
    student_code: str
    full_name: str
    email: EmailStr
    status: str = "ACTIVE"


class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: EmailStr
    status: str

    class Config:
        from_attributes = True


# ==========================
# Workshop
# ==========================

class WorkshopCreate(BaseModel):
    title: str
    description: str
    maximum_participants: int
    status: str = "OPEN"
    start_time: datetime


class WorkshopResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    maximum_participants: int
    status: str
    start_time: datetime

    class Config:
        from_attributes = True


# ==========================
# Registration
# ==========================

class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int


class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    status: str

    class Config:
        from_attributes = True


# ==========================
# Response lồng nhau
# ==========================

class WorkshopItem(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True


class StudentItem(BaseModel):
    id: int
    full_name: str
    email: EmailStr

    class Config:
        from_attributes = True


class StudentWorkshopsResponse(BaseModel):
    id: int
    full_name: str
    workshops: list[WorkshopItem]


class WorkshopStudentsResponse(BaseModel):
    id: int
    title: str
    students: list[StudentItem]