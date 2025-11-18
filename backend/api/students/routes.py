from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from api.db import get_session
from api.students.schemas import StudentCreate, StudentUpdate, StudentRead
from api.students.service import StudentService

router = APIRouter(prefix="/students", tags=["students"])


@router.post("/", response_model=StudentRead)
async def create_student(
    student_data: StudentCreate, session: AsyncSession = Depends(get_session)
):
    service = StudentService(session)
    return await service.create_student(student_data)


@router.get("/{student_id}", response_model=StudentRead)
async def get_student(student_id: int, session: AsyncSession = Depends(get_session)):
    service = StudentService(session)
    return await service.get_student(student_id)


@router.get("/", response_model=List[StudentRead])
async def get_students(
    offset: int = Query(0, ge=0),
    limit: int = Query(None, ge=1, le=100),
    session: AsyncSession = Depends(get_session),
):
    service = StudentService(session)
    return await service.get_students(offset=offset, limit=limit)


@router.put("/{student_id}", response_model=StudentRead)
async def update_student(
    student_id: int,
    student_data: StudentUpdate,
    session: AsyncSession = Depends(get_session),
):
    service = StudentService(session)
    return await service.update_student(student_id, student_data)


@router.delete("/{student_id}")
async def delete_student(student_id: int, session: AsyncSession = Depends(get_session)):
    service = StudentService(session)
    await service.delete_student(student_id)
    return {"message": "Student deleted successfully"}
