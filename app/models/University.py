from sqlalchemy import Column, String, Integer, Float,orm
from app.models.base import Base


class University(Base):
    Name = Column(String(50), nullable=False)
    ProgramList = Column(String(50), nullable = False)

    def __init__(self, Name, ProgramList):
        self.Name = Name
        self.ProgramList = ProgramList
