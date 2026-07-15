from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Student, Workshop, Registration


# ==========================
# Student
# ==========================
def create_student(student_data, db: Session):
    # Kiểm tra mã sinh viên
    if db.query(Student).filter(Student.student_code == student_data.student_code).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student code already exists"
        )

    # Kiểm tra email
    if db.query(Student).filter(Student.email == student_data.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    student = Student(
        student_code=student_data.student_code,
        full_name=student_data.full_name,
        email=student_data.email,
        status=student_data.status
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def get_students(db: Session):
    return db.query(Student).all()


# ==========================
# Workshop
# ==========================
def create_workshop(workshop_data, db: Session):
    workshop = Workshop(
        title=workshop_data.title,
        description=workshop_data.description,
        maximum_participants=workshop_data.maximum_participants,
        status=workshop_data.status,
        start_time=workshop_data.start_time
    )

    db.add(workshop)
    db.commit()
    db.refresh(workshop)

    return workshop


def get_workshops(db: Session):
    return db.query(Workshop).all()


def get_workshop(workshop_id: int, db: Session):
    workshop = db.query(Workshop).filter(
        Workshop.id == workshop_id
    ).first()

    if not workshop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workshop not found"
        )

    return workshop


# ==========================
# Registration
# ==========================
def create_registration(student_id: int, workshop_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    workshop = db.query(Workshop).filter(
        Workshop.id == workshop_id
    ).first()

    if not workshop:
        raise HTTPException(
            status_code=404,
            detail="Workshop not found"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Student is inactive"
        )

    if workshop.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Workshop is closed"
        )

    existed = db.query(Registration).filter(
        Registration.student_id == student_id,
        Registration.workshop_id == workshop_id,
        Registration.status == "REGISTERED"
    ).first()

    if existed:
        raise HTTPException(
            status_code=400,
            detail="Student already registered"
        )

    total = db.query(Registration).filter(
        Registration.workshop_id == workshop_id,
        Registration.status == "REGISTERED"
    ).count()

    if total >= workshop.maximum_participants:
        raise HTTPException(
            status_code=400,
            detail="Workshop is full"
        )

    registration = Registration(
        student_id=student_id,
        workshop_id=workshop_id,
        registered_at=datetime.now(),
        status="REGISTERED"
    )

    db.add(registration)
    db.commit()
    db.refresh(registration)

    return registration


# ==========================
# Student -> Workshops
# ==========================
def get_student_workshops(student_id: int, db: Session):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    workshops = []

    for registration in student.registrations:
        if registration.status == "REGISTERED":
            workshops.append({
                "id": registration.workshop.id,
                "title": registration.workshop.title
            })

    return {
        "id": student.id,
        "full_name": student.full_name,
        "workshops": workshops
    }


# ==========================
# Workshop -> Students
# ==========================
def get_workshop_students(workshop_id: int, db: Session):
    workshop = db.query(Workshop).filter(
        Workshop.id == workshop_id
    ).first()

    if not workshop:
        raise HTTPException(
            status_code=404,
            detail="Workshop not found"
        )

    students = []

    for registration in workshop.registrations:
        if registration.status == "REGISTERED":
            students.append({
                "id": registration.student.id,
                "full_name": registration.student.full_name,
                "email": registration.student.email
            })

    return {
        "id": workshop.id,
        "title": workshop.title,
        "students": students
    }


# ==========================
# Hủy đăng ký
# ==========================
def cancel_registration(registration_id: int, db: Session):
    registration = db.query(Registration).filter(
        Registration.id == registration_id
    ).first()

    if not registration:
        raise HTTPException(
            status_code=404,
            detail="Registration not found"
        )

    registration.status = "CANCELLED"

    db.commit()
    db.refresh(registration)

    return {
        "message": "Registration cancelled successfully"
    }