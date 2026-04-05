from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database import get_db
from app.models.student import Student
from app.models.user import User
from app.schemas.student import StudentCreate, StudentUpdate, StudentOut, StudentListResponse
from app.utils.security import get_current_user

router = APIRouter(prefix="/students", tags=["学生管理"])


@router.get("", response_model=StudentListResponse)
def list_students(
    page: int = Query(default=1, ge=1, description="页码"),
    page_size: int = Query(default=10, ge=1, le=100, description="每页条数"),
    name: Optional[str] = Query(default=None, description="姓名模糊搜索"),
    student_no: Optional[str] = Query(default=None, description="学号搜索"),
    class_name: Optional[str] = Query(default=None, description="班级筛选"),
    major: Optional[str] = Query(default=None, description="专业筛选"),
    grade: Optional[str] = Query(default=None, description="年级筛选"),
    status: Optional[str] = Query(default=None, description="状态筛选"),
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """获取学生列表（分页+筛选）"""
    query = db.query(Student)

    if name:
        query = query.filter(Student.name.like(f"%{name}%"))
    if student_no:
        query = query.filter(Student.student_no.like(f"%{student_no}%"))
    if class_name:
        query = query.filter(Student.class_name == class_name)
    if major:
        query = query.filter(Student.major == major)
    if grade:
        query = query.filter(Student.grade == grade)
    if status:
        query = query.filter(Student.status == status)

    total = query.count()
    items = (
        query.order_by(Student.id.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return StudentListResponse(
        total=total,
        page=page,
        page_size=page_size,
        items=[StudentOut.model_validate(s) for s in items],
    )


@router.post("", response_model=StudentOut, status_code=status.HTTP_201_CREATED)
def create_student(
    payload: StudentCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """创建学生"""
    existing = db.query(Student).filter(Student.student_no == payload.student_no).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"学号 {payload.student_no} 已存在",
        )

    student = Student(**payload.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return StudentOut.model_validate(student)


@router.get("/{student_id}", response_model=StudentOut)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """获取学生详情"""
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="学生不存在")
    return StudentOut.model_validate(student)


@router.put("/{student_id}", response_model=StudentOut)
def update_student(
    student_id: int,
    payload: StudentUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """更新学生信息（支持部分更新）"""
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="学生不存在")

    update_data = payload.model_dump(exclude_unset=True)

    # 检查学号唯一性
    if "student_no" in update_data and update_data["student_no"] != student.student_no:
        conflict = db.query(Student).filter(
            Student.student_no == update_data["student_no"]
        ).first()
        if conflict:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"学号 {update_data['student_no']} 已被其他学生使用",
            )

    for field, value in update_data.items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return StudentOut.model_validate(student)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """删除学生"""
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="学生不存在")
    db.delete(student)
    db.commit()
