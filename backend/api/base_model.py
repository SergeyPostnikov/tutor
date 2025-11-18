from sqlmodel import SQLModel, Field
import datetime
from api.utils import now


class WithID(SQLModel):
    id: int | None = Field(default=None, primary_key=True)


class WithCreated(SQLModel):
    created_at: datetime.datetime = Field(default_factory=now, nullable=False)


class WithUpdated(SQLModel):
    updated_at: datetime.datetime = Field(
        default_factory=now, nullable=False, sa_column_kwargs={"onupdate": now}
    )


class BaseModel(WithID, WithCreated, WithUpdated):
    pass
