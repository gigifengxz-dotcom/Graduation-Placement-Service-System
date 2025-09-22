import uuid
from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.models.offer import Offer

app = Flask(__name__)
Base = declarative_base()

class companyOffer(Offer):

    title = Column(String(50), nullable=False)
    companyName = Column(String(50), nullable=False)

    def __init__(self, date, photocopy, gpa, offer_type, title, companyName):
        super(companyOffer, self).__init__(date, photocopy, gpa, offer_type)
        self.title = title
        self.companyName = companyName
