from sqlalchemy import Column, Integer, String, DateTime
from App.DB.database import Base
from datetime import datetime

class PARequest(Base):
    __tablename__ = "pa_requests"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String, nullable=False)
    patient_id = Column(String, nullable=False)
    insurer_name = Column(String, nullable=False)
    procedure_name = Column(String, nullable=False)
    procedure_code = Column(String, nullable=False)
    status = Column(String, nullable=False)
    retry_count = Column(Integer, default=0)
    submitted_date = Column(DateTime, default=datetime.utcnow)
