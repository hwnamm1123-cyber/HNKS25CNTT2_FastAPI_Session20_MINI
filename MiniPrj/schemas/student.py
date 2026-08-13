from typing import Literal

from pydantic import BaseModel, EmailStr, Field

class StudentCreate(BaseModel):
    student_code: str = Field( ... , min_Length=3, max_Length=20)
    full_name: str = Field( ... , min_Length=2, max_Length=100)
    email: Emailstr
    gender: Literal["male", "female", "other"]
    class_id: int = Field( ... , ge=1)

class StudentReponse(BaseModel):