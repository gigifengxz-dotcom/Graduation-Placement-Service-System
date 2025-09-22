import uuid
from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.models.base import Base

app = Flask(__name__)
Base = declarative_base()

class Offer(Base):
    __tablename__ = 'offer'

    offer_id = Column(String(50), primary_key=True, default=str(uuid.uuid4()))
    offer_date = Column(DATE, nullable=False)
    photocopy = Column(String(50), nullable=False)
    gpa = Column(Float, nullable=False)
    offer_type = Column(Float, nullable=False)

    def __init__(self, date, photocopy, gpa, offer_type):
        self.offer_id = offer_id
        self.date = date
        self.photocopy = photocopy
        self.gpa = gpa
        self.offer_type = offer_type

    def verifyOffer(self):
        return True

    def update(self, new_date, new_photocopy, offer_type):
        if new_date.year.isna() == True:
            return False
        if new_date.month.isna() == True and new_date.day.isna() == False:
            return False
        if offer_type.isna() == True:
            return False
        if offer_type <1 or offer_type >3:
            return False
        else:
            self.date = new_date
            self.photocopy = new_photocopy
            return True

    def updateGPA(self, new_gpa):
        if new_gpa < 0 or new_gpa > 4.0:
            return False
        else:
            self.gpa = new_gpa
            return True
