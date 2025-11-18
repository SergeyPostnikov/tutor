from api.base_repository import BaseRepository
from api.students.models import Student


class StudentRepository(BaseRepository[Student]):
    model = Student

    async def create_student(self, full_name: str):
        return await self.create(full_name=full_name)
