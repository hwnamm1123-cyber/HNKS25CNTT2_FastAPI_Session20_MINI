from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import Literal
from .classroom_schema import ClassroomOutput

class StudentBase(BaseModel):
    student_code: str = Field(...,min_length=3, max_length=20)
    full_name: str = Field(...,min_length=2, max_length=100)
    email: EmailStr = Field(..., min_length=1)
    age: int = Field(..., ge=18)
    gender: Literal["male", "female", "unknown"] = Field(default="unknown")
    class_id: int = Field(..., gt=0)
    
    
class StudentOutput(BaseModel):
    id: int 
    student_code: str 
    full_name: str
    email: str
    age: int 
    gender: Literal["male", "female", "unknown"]
    class_id: int
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True
    )
    
class StudentOutputForAdding(BaseModel):
    id: int 
    student_code: str 
    full_name: str
    email: str
    classroom: ClassroomOutput
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True
    )