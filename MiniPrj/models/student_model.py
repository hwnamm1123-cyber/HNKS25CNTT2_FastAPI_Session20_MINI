from database import Base
from sqlalchemy import Integer, String, ForeignKey, Enum
from sqlalchemy.orm import relationship, Mapped, mapped_column
import enum

class StudentGender(str, enum.Enum):
    male = "male"
    female = "female"
    unknown = "unknown"

class StudentModel(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(Integer,  primary_key=True)
    student_code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(155), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    gender: Mapped[str] = mapped_column(Enum(StudentGender), default=StudentGender.unknown)
    class_id: Mapped[int] = mapped_column(Integer, ForeignKey("classrooms.id"), nullable=False)
    
    classroom = relationship("ClassroomModel", back_populates="students")
    

    