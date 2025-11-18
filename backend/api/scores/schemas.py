from pydantic import BaseModel


class ScoreCreate(BaseModel):
    subject_id: int
    value: int


class ScoreRead(BaseModel):
    id: int
    student_id: int
    subject_id: int
    value: int


class SubjectRead(BaseModel):
    id: int
    title: str


class ScoreUpdate(BaseModel):
    value: int