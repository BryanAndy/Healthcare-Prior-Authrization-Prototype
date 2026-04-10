from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from Backend.database import Base

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    dob = Column(DateTime)
    insurance_id = Column(String)

class Provider(Base):
    __tablename__ = "providers"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    specialty = Column(String)

class PriorAuthorizationRequest(Base):
    __tablename__ = "pa_requests"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, nullable=True)
    provider_id = Column(Integer, nullable=True)
    diagnosis_code = Column(String, nullable=False)
    procedure_code = Column(String, nullable=False)
    status = Column(String, nullable=False)
    ai_score = Column(Float, nullable=False)
    rule_reasons = Column(String, nullable=True)  # NEW COLUMN
    submitted_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)