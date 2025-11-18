from sqlmodel import Relationship
from typing import TYPE_CHECKING
from api.base_model import BaseModel

if TYPE_CHECKING:
    from api.scores.models import Score


class Student(BaseModel, table=True):
    full_name: str

    scores: list["Score"] = Relationship(back_populates="student")
