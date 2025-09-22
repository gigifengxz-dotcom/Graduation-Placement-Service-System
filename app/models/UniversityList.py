from sqlalchemy import Column, String, Integer, Float,orm
from app.models.base import Base


class University(Base):
    List = Column(String(50), nullable=False)

    def __init__(self, List):
        self.List = List
