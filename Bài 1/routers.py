from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import (
    EnrollmentCreate,
    EnrollmentResponse,
    StudentCoursesResponse
)
from services import (
    create_enrollment,
    get_student_courses
)

router = APIRouter()


# ==========================
# POST /enrollments
# ==========================
@router.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED
)
def enroll_student(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return create_enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id,
        db=db
    )


# ==========================
# GET /students/{student_id}/courses
# ==========================
@router.get(
    "/students/{student_id}/courses",
    response_model=StudentCoursesResponse
)
def get_courses(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_courses(
        student_id=student_id,
        db=db
    )