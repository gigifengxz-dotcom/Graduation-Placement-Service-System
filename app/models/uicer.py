from sqlalchemy import Column, String, Integer, Float,orm
from app.models.base import Base


class UICer(Base):
    name = Column(String(50), nullable=False)
    email = Column(String(24), unique=True, nullable=True)
    _password = Column('password', String(100))

    id = Column(Integer, primary_key=True, autoincrement=True)
    accountNo = Column(String(50), nullable=False)
    GPA = Column(Float,nullable=True)

    def __init__(self, name, accountNo, email, password, GPA):
        self.name = name
        self.email = email
        self._password = password
        self.accountNo = accountNo
        self.GPA = GPA

    def jsonstr(self):

        jsondata = {
            'name':self.name,
            'accountNo': self.accountNo,
            'email': self.email,
            'GPA': self.GPA

        }

        return jsondata
