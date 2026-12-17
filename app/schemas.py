
from pydantic import BaseModel, Field, EmailStr

class StudentCreate(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(gt=0, lt=100)


class StudentUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(gt=0, lt=100)
