from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class ClassroomBase(BaseModel):
    class_code: str = Field(...,min_length=5)
    class_name: str = Field(...,min_length=1)
    max_students: int = Field(..., gt=0)
    status: Literal["ACTIVE", "INACTIVE"] = Field(default="ACTIVE")
    
class ClassroomOutput(BaseModel):
    id: int 
    class_code: str 
    class_name: str
    max_students: int 
    status: Literal["ACTIVE", "INACTIVE"]
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True
    )