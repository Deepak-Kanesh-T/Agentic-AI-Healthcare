from pydantic import BaseModel
from datetime import datetime

class PARequestBase(BaseModel):
    patient_name: str
    patient_id: str
    insurer_name: str
    procedure_name: str
    procedure_code: str
    status: str
    retry_count: int = 0

class PARequestCreate(PARequestBase):
    pass

class PARequestRead(PARequestBase):
    id: int
    submitted_date: datetime

    class Config:
        orm_mode = True
