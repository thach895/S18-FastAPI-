from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import (
    StudentCreate,
    StudentResponse,
    WorkshopCreate,
    WorkshopResponse,
    RegistrationCreate,
    RegistrationResponse,
    StudentWorkshopsResponse,
    WorkshopStudentsResponse
)
from services import (
    create_student,
    get_students,
    create_workshop,
    get_workshops,
    get_workshop,
    create_registration,
    get_student_workshops,
    get_workshop_students,
    cancel_registration
)

router = APIRouter()


# ==========================
# Student APIs
# ==========================

@router.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return create_student(student, db)


@router.get(
    "/students",
    response_model=list[StudentResponse]
)
def get_all_students(
    db: Session = Depends(get_db)
):
    return get_students(db)


# ==========================
# Workshop APIs
# ==========================

@router.post(
    "/workshops",
    response_model=WorkshopResponse,
    status_code=status.HTTP_201_CREATED
)
def add_workshop(
    workshop: WorkshopCreate,
    db: Session = Depends(get_db)
):
    return create_workshop(workshop, db)


@router.get(
    "/workshops",
    response_model=list[WorkshopResponse]
)
def get_all_workshops(
    db: Session = Depends(get_db)
):
    return get_workshops(db)


@router.get(
    "/workshops/{id}",
    response_model=WorkshopResponse
)
def get_workshop_detail(
    id: int,
    db: Session = Depends(get_db)
):
    return get_workshop(id, db)


# ==========================
# Registration APIs
# ==========================

@router.post(
    "/registrations",
    response_model=RegistrationResponse,
    status_code=status.HTTP_201_CREATED
)
def register_workshop(
    registration: RegistrationCreate,
    db: Session = Depends(get_db)
):
    return create_registration(
        registration.student_id,
        registration.workshop_id,
        db
    )


@router.get(
    "/students/{id}/workshops",
    response_model=StudentWorkshopsResponse
)
def get_student_registered_workshops(
    id: int,
    db: Session = Depends(get_db)
):
    return get_student_workshops(id, db)


@router.get(
    "/workshops/{id}/students",
    response_model=WorkshopStudentsResponse
)
def get_registered_students(
    id: int,
    db: Session = Depends(get_db)
):
    return get_workshop_students(id, db)


@router.delete("/registrations/{id}")
def delete_registration(
    id: int,
    db: Session = Depends(get_db)
):
    return cancel_registration(id, db)