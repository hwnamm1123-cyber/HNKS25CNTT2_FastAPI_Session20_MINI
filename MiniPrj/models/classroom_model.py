from database import Base
from sqlalchemy import Integer, String, Enum
from sqlalchemy.orm import relationship, Mapped, mapped_column
import enum


class ClassroomStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

class ClassroomModel(Base):
    __tablename__ = "classrooms"
    id: Mapped[int] = mapped_column(Integer,  primary_key=True)
    class_code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    class_name: Mapped[str] = mapped_column(String(255), nullable=False)
    max_students: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(Enum(ClassroomStatus), default=ClassroomStatus.ACTIVE)
    
    students = relationship("StudentModel", back_populates="classroom")