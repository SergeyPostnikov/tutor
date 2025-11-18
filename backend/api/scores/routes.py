from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from api.db import get_session
from api.scores.service import ScoreService
from api.scores.schemas import ScoreCreate, ScoreRead, SubjectRead, ScoreUpdate

router = APIRouter(prefix="scores", tags=["scores"])


@router.get("/subjects", response_model=list[SubjectRead])
async def get_subjects(db: AsyncSession = Depends(get_session)):
    service = ScoreService(db)
    subjects = await service.get_subjects()
    return [SubjectRead.model_validate(subject) for subject in subjects]


@router.get("/", response_model=dict)
async def get_scores(user_id: int | None = None, db: AsyncSession = Depends(get_session)):
    service = ScoreService(db)
    return await service.get_scores(user_id)


@router.post("/", response_model=ScoreRead)
async def create_or_update_score(
    student_id: int,
    score_data: ScoreCreate,
    db: AsyncSession = Depends(get_session)
):
    service = ScoreService(db)
    score = await service.create_or_update_score(student_id, score_data.subject_id, score_data.value)
    return ScoreRead.model_validate(score)


@router.put("/{score_id}", response_model=ScoreRead)
async def update_score(
    score_id: int,
    score_data: ScoreUpdate,
    db: AsyncSession = Depends(get_session)
):
    # Implementation needed
    raise HTTPException(status_code=501, detail="Not implemented yet")