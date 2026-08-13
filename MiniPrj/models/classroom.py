from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship

from base import Base
from math import integer

class classroom(Base):
    __tablename__ = "classroom"

    id = Column(integer, primary_key=True)
    class_code = Column(String(50), nullable=False, unique=True)
    class_name = Column(String(100), nullable=False)
    max_student = Column(Integer, nullable=False)
    status = Column(String(20), default="active")
    students = relationship("Student", back_populates="class_room")