from api.base_repository import BaseRepository
from api.scores.models import Subject, Score


class SubjectRepository(BaseRepository[Subject]):
    model = Subject


class ScoreRepository(BaseRepository[Score]):
    model = Score

    async def get_by_student_and_subject(self, student_id: int, subject_id: int):
        """Получить балл конкретного ученика по предмету."""
        stmt = select(self.model).where(
            self.model.student_id == student_id,
            self.model.subject_id == subject_id
        )
        return await self.select_one_or_none(stmt)

    async def list_by_student(self, student_id: int):
        """Все баллы ученика: {subject → score}."""
        stmt = select(self.model).where(self.model.student_id == student_id).options(
            selectinload(self.model.subject)
        )
        result = await self.session.execute(stmt)
        scores = result.scalars().all()
        return {score.subject.title: score.value for score in scores}

    async def create(self, student_id: int, subject_id: int, value: int):
        """Создать запись балла (если предмет ещё не вводили)."""
        return await self.create(student_id=student_id, subject_id=subject_id, value=value)

    async def update(self, score_obj, value: int):
        """Обновить существующий балл."""
        score_obj.value = value
        await self.session.flush()
        return score_obj
