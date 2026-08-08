from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from services import (get_all_students, get_student_detail, delete_student, add_student, update_student)

from database import get_db
from schema import StudentCreate, StudentUpdate


# Tạo các API

router = APIRouter(
    prefix="/students",
    tags=["Student"]
)


# API lấy tất cả sinh viên

@router.get("")
def get_students(
    db: Session = Depends(get_db)
):
    return get_all_students(db)


# Lấy chi tiết sinh viên

@router.get("/{student_id}")
def get_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_detail(student_id, db)


# Xóa sinh viên

@router.delete("/{student_id}")
def delete_student_by_id(
    student_id: int,
    db: Session = Depends(get_db)
):
    return delete_student(student_id, db)


# Thêm sinh viên

@router.post("")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return add_student(student, db)


# Cập nhật sinh viên

@router.put("/{student_id}")
def update_student_by_id(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    return update_student(student_id, student, db)