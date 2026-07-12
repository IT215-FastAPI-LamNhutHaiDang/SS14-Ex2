from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Student
from schemas import StudentCreate, StudentUpdate


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student_by_id(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student


def create_student(data: StudentCreate, db: Session):
    existed_student = (
        db.query(Student)
        .filter(Student.email == data.email)
        .first()
    )

    if existed_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    student = Student(
        full_name=data.full_name,
        email=data.email,
        major=data.major,
        gpa=data.gpa
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def update_student(
    student_id: int,
    data: StudentUpdate,
    db: Session
):
    student = get_student_by_id(student_id, db)

    existed_student = (
        db.query(Student)
        .filter(
            Student.email == data.email,
            Student.id != student_id
        )
        .first()
    )

    if existed_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    student.full_name = data.full_name
    student.email = data.email
    student.major = data.major
    student.gpa = data.gpa

    db.commit()
    db.refresh(student)

    return student


def delete_student(student_id: int, db: Session):
    student = get_student_by_id(student_id, db)

    db.delete(student)
    db.commit()

    return {
        "message": "Delete successfully"
    }