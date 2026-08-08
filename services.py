from models import Student
from schema import StudentCreate, StudentUpdate
from fastapi import HTTPException


def get_all_students(db):
    students = db.query(Student).all()

    return {
        "message": "Lấy danh sách sinh viên thành công",
        "data": students
    }


def get_student_detail(student_id: int, db):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    return {
        "message": "Lấy sinh viên thành công",
        "data": student
    }


def add_student(student: StudentCreate, db):
    new_student = Student(
        student_code=student.student_code,
        full_name=student.full_name,
        email=student.email,
        password=student.password,
        phone=student.phone,
        age=student.age,
        is_active=student.is_active
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Thêm sinh viên thành công!",
        "data": new_student
    }


def update_student(
    student_id: int,
    student: StudentUpdate,
    db
):
    student_db = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student_db is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    if student.student_code is not None:
        student_db.student_code = student.student_code

    if student.full_name is not None:
        student_db.full_name = student.full_name

    if student.email is not None:
        student_db.email = student.email

    if student.password is not None:
        student_db.password = student.password

    if student.phone is not None:
        student_db.phone = student.phone

    if student.age is not None:
        student_db.age = student.age

    if student.is_active is not None:
        student_db.is_active = student.is_active

    db.commit()
    db.refresh(student_db)

    return {
        "message": "Cập nhật sinh viên thành công",
        "data": student_db
    }


def delete_student(student_id: int, db):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Xoá sinh viên thành công",
        "data": student
    }