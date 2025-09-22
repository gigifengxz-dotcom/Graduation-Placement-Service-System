from sqlalchemy import Column, String, Integer, Float,orm
from app.models.base import Base


class Program(Base):
    Name = Column(String(50), nullable=False)
    university_name = Column(String(50), nullable = False)
    GPAlow = Column(Float,nullable=True)
    GPAupper = Column(Float,nullable=True)

    def __init__(self, Name, university_name, GPAlow, GPAupper):
        self.Name = Name
        self.university_name = university_name
        self.GPAlow = GPAlow
        self.GPAupper = GPAupper

    def update(self):
        return True
