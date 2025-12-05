from sqlalchemy.orm import Session
from App.DB import models
from App.schemas.pa import PARequestCreate

def get_all_pa_requests(db: Session):
    return db.query(models.PARequest).all()

def create_pa_request(db: Session, pa_data: PARequestCreate):
    new_pa = models.PARequest(**pa_data.dict())
    db.add(new_pa)
    db.commit()
    db.refresh(new_pa)
    return new_pa
