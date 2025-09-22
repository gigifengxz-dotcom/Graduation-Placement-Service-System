from sqlalchemy import Column, String, Integer, Float,orm
from app.models.base import Base


class KnowledgePoint(Base):
    CourseNameList = Column(String(50), nullable=False)
    university_name = Column(String(50), nullable = False)
    program_name = Column(String(50), nullable=False)

    def __init__(self, CourseNameList, university_name, program_name):
        self.CourseNameList = CourseNameList
        self.university_name = university_name
        self.program_name = program_name

    def addNewcourse(self):
        return True
