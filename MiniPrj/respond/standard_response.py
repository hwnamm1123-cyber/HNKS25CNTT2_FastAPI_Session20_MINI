from pydantic import BaseModel
from typing import TypeVar, Generic 

T = TypeVar("T")

class StandardResponse(BaseModel, Generic[T]):
    statusCode: int 
    message: str 
    data: T 
    error: str | list[dict[str, str]] | None 
    path : str