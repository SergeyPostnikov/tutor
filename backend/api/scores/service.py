from sqlalchemy.ext.asyncio import AsyncSession

from api.base_service import BaseService
from api.scores.repository import SubjectRepository, ScoreRepository


class ScoreService(BaseService):

    def __init__(self, session: AsyncSession):
        super().__init__(session)
        self.subject_repo = SubjectRepository(session)
        self.score_repo = ScoreRepository(session)

    async def get_subjects(self):
        subjects = await self.subject_repo.get_list()
        return [subject.title for subject in subjects]

    async def get_scores(self, user_id: int | None):
        if user_id is None:
            return {}
        scores = await self.score_repo.list_by_student(user_id)
        return scores

    async def create_or_update_score(self, student_id: int, subject_id: int, value: int):
        existing_score = await self.score_repo.get_by_student_and_subject(student_id, subject_id)
        if existing_score:
            updated_score = await self.score_repo.update(existing_score, value)
            await self.session.commit()
            return updated_score
        else:
            new_score = await self.score_repo.create(student_id, subject_id, value)
            await self.session.commit()
            return new_score
