from pydantic import BaseModel, Field, EmailStr
class StudentCreate(BaseModel):
    name: str = Field(min_length =3,max_length = 50)
    age: int = Field(gt = 0, lt = 100)
    course: str
    email: EmailStr