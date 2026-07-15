from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Student, Course, Enrollment


# ==========================
# Đăng ký khóa học
# ==========================
def create_enrollment(student_id: int, course_id: int, db: Session):
    # Kiểm tra sinh viên
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    # Kiểm tra khóa học
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    # Sinh viên phải ACTIVE
    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student is inactive"
        )

    # Khóa học phải OPEN
    if course.status != "OPEN":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is closed"
        )

    # Kiểm tra đăng ký trùng
    existed = db.query(Enrollment).filter(
        Enrollment.student_id == student_id,
        Enrollment.course_id == course_id
    ).first()

    if existed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student already enrolled in this course"
        )

    # Kiểm tra số lượng sinh viên
    current_students = db.query(Enrollment).filter(
        Enrollment.course_id == course_id
    ).count()

    if current_students >= course.max_students:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is full"
        )

    # Tạo Enrollment
    enrollment = Enrollment(
        student_id=student_id,
        course_id=course_id,
        enrolled_at=datetime.now()
    )

    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    return enrollment


# ==========================
# Lấy danh sách khóa học của sinh viên
# ==========================
def get_student_courses(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    courses = []

    for enrollment in student.enrollments:
        courses.append({
            "id": enrollment.course.id,
            "name": enrollment.course.name
        })

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses
    }