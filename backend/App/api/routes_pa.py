from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from App.DB.database import get_db
from App.DB import crud
from App.schemas.pa import PARequestCreate, PARequestRead
from typing import List

router = APIRouter()

@router.get("/", response_model=List[PARequestRead])
def get_pa_requests(db: Session = Depends(get_db)):
    return crud.get_all_pa_requests(db)

@router.post("/", response_model=PARequestRead)
def create_pa(pa_data: PARequestCreate, db: Session = Depends(get_db)):
    return crud.create_pa_request(db, pa_data)
