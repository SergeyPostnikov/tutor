"""DTO service"""

from api.base_service import BaseService
from sqlalchemy.ext.asyncio import AsyncSession
from api.students.repository import StudentRepository
from api.students.schemas import StudentCreate, StudentUpdate, StudentRead


class StudentService(BaseService):
    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.repo = StudentRepository(session)

    async def create_student(self, student_data: StudentCreate) -> StudentRead:
        student = await self.repo.create(full_name=student_data.full_name)
        await self.session.commit()
        return StudentRead.model_validate(student)

    async def get_student(self, student_id: int) -> StudentRead:
        student = await self.repo.get(student_id)
        return StudentRead.model_validate(student)

    async def get_students(
        self, offset: int = 0, limit: int | None = None
    ) -> list[StudentRead]:
        students = await self.repo.get_list(offset=offset, limit=limit)
        return [StudentRead.model_validate(student) for student in students]

    async def update_student(
        self, student_id: int, student_data: StudentUpdate
    ) -> StudentRead:
        update_data = student_data.model_dump(exclude_unset=True)
        if not update_data:
            raise ValueError("No fields to update")
        student = await self.repo.update(student_id, update_data)
        await self.session.commit()
        return StudentRead.model_validate(student)

    async def delete_student(self, student_id: int) -> None:
        await self.repo.delete(student_id)
        await self.session.commit()
