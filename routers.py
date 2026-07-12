from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import (
    StudentCreate,
    StudentUpdate,
    StudentResponse
)
from services import (
    get_all_students,
    get_student_by_id,
    create_student,
    update_student,
    delete_student
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get(
    "",
    response_model=list[StudentResponse]
)
def get_students(db: Session = Depends(get_db)):
    return get_all_students(db)


@router.get(
    "/{student_id}",
    response_model=StudentResponse
)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_by_id(student_id, db)


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_student(
    data: StudentCreate,
    db: Session = Depends(get_db)
):
    return create_student(data, db)


@router.put(
    "/{student_id}",
    response_model=StudentResponse
)
def edit_student(
    student_id: int,
    data: StudentUpdate,
    db: Session = Depends(get_db)
):
    return update_student(student_id, data, db)


@router.delete(
    "/{student_id}",
    status_code=status.HTTP_200_OK
)
def remove_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return delete_student(student_id, db)