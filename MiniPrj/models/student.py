import string
from sqlalchemy.orm import relationship
from sqlalchemy import Column, ForeignKey, Integer, String

from base import Base

class student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    student_code = Column(String(50), nullable=False, unique=True)
    full_name = Column(string(100), nullable=False)
    email = Column(string(50), nullable=False, unique=True)
    age = Column(Integer, nullable=False)
    gemder = Column(String(10), nullable=False)

    class_id = Column(Integer, ForeignKey("classrooms.id"))
    class_romm = relationship("Classroom", back_populates="students")