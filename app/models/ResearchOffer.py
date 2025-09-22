import uuid
from flask import Flask, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.models.TaughtCourseOffer import taughtOffer

app = Flask(__name__)
Base = declarative_base()

class ResearchOffer(taughtOffer):
    __tablename__ = 'ResearchOffer'

    supervisor = Column(String(50), nullable=False)
    researchOfferName = Column(String(50), nullable=False)
    researchTopic = Column(String(50), nullable=False)
    noPapers = Column(Integer(36), nullable=False)
    noResearch = Column(Integer(36), nullable=False)

    def __init__(self, date, photocopy, gpa, offer_type, university_name, program_name, supervisor, researchOfferName, researchTopic, noPapers, noResearch):
        super(ResearchOffer, self).__init__(date, photocopy, gpa, offer_type, university_name, program_name)
        self.supervisor = supervisor
        self.researchOfferName = researchOfferName
        self.researchTopic = researchTopic
        self.noPapers = noPapers
        self.noResearch = noResearch
