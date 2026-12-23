from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.db import get_db
from models.activite import Activite
from schemas.crm_schemas import ActiviteCreate, ActiviteResponse

router = APIRouter(prefix="/activites", tags=["Activités"])

@router.post("/", response_model=ActiviteResponse, status_code=201)
def creer_activite(data: ActiviteCreate, db: Session = Depends(get_db)):
    activite = Activite(**data.model_dump())
    db.add(activite)
    db.commit()
    db.refresh(activite)
    return activite

@router.get("/", response_model=List[ActiviteResponse])
def lister_activites(est_terminee: Optional[bool] = None, db: Session = Depends(get_db)):
    query = db.query(Activite)
    if est_terminee is not None:
        query = query.filter(Activite.est_terminee == est_terminee)
    return query.all()

@router.patch("/{activite_id}/terminer", response_model=ActiviteResponse)
def marquer_terminee(activite_id: int, db: Session = Depends(get_db)):
    activite = db.query(Activite).filter(Activite.id == activite_id).first()
    if not activite:
        raise HTTPException(status_code=404, detail="Activité introuvable")
    activite.est_terminee = True
    db.commit()
    db.refresh(activite)
    return activite
