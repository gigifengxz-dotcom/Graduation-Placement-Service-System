from sqlalchemy import Column, String, Integer, Float,orm
from app.models.base import Base
from app.models.uicer import UICer


class Alumni(UICer):
    status = Column(String(50), nullable=False)
    anonymousName = Column(String(24), unique=True, nullable=True)

    def __init__(self, status, anonymousName):
        self.status = status
        self.anonymousName = anonymousName

