from pydantic import BaseModel, ConfigDict


class StudentBase(BaseModel):
    full_name: str
    model_config = ConfigDict(extra="forbid")


class StudentCreate(StudentBase):
    pass


class StudentRead(StudentBase):
    id: int


class StudentUpdate(BaseModel):
    full_name: str | None = None
    model_config = ConfigDict(extra="forbid")
