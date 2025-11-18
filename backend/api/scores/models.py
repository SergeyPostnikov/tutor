from sqlmodel import Field, Relationship
from typing import TYPE_CHECKING
from api.base_model import BaseModel

if TYPE_CHECKING:
    from api.students.models import Student


class Subject(BaseModel, table=True):
    title: str

    scores: list["Score"] = Relationship(back_populates="subject")


class Score(BaseModel, table=True):
    student_id: int = Field(foreign_key="student.id")
    subject_id: int = Field(foreign_key="subject.id")
    value: int

    student: "Student" = Relationship(back_populates="scores")
    subject: "Subject" = Relationship(back_populates="scores")
