import uuid
from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.models.offer import Offer

app = Flask(__name__)
Base = declarative_base()

class taughtOffer(Offer):
    __tablename__ = 'taughtOffer'

    university_name = Column(String(50), nullable = False)
    program_name = Column(String(50), nullable=False)

    def __init__(self, date, photocopy, gpa, offer_type, university_name, program_name):
        super(taughtOffer, self).__init__(date, photocopy, gpa, offer_type)
        self.university_name = university_name
        self.program_name = program_name
