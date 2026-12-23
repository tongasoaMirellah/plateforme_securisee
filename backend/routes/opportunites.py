from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
from db.db import get_db
from models.opportunite import Opportunite
from schemas.crm_schemas import OpportuniteCreate, OpportuniteUpdate, OpportuniteResponse

router = APIRouter(prefix="/opportunites", tags=["Opportunités"])

@router.post("/", response_model=OpportuniteResponse, status_code=201)
def creer_opportunite(data: OpportuniteCreate, db: Session = Depends(get_db)):
    opp = Opportunite(**data.model_dump())
    db.add(opp)
    db.commit()
    db.refresh(opp)
    return opp

@router.get("/", response_model=List[OpportuniteResponse])
def lister_opportunites(etape: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Opportunite)
    if etape:
        query = query.filter(Opportunite.etape == etape)
    return query.all()

@router.patch("/{opp_id}", response_model=OpportuniteResponse)
def modifier_opportunite(opp_id: int, data: OpportuniteUpdate, db: Session = Depends(get_db)):
    opp = db.query(Opportunite).filter(Opportunite.id == opp_id).first()
    if not opp:
        raise HTTPException(status_code=404, detail="Opportunité introuvable")
    
    mises_a_jour = data.model_dump(exclude_unset=True)
    for cle, valeur in mises_a_jour.items():
        setattr(opp, cle, valeur)
        
    if mises_a_jour.get("etape") == "gagne":
        opp.probabilite = 100
    elif mises_a_jour.get("etape") == "perdu":
        opp.probabilite = 0

    db.commit()
    db.refresh(opp)
    return opp

@router.get("/statistiques/pipeline")
def statistiques_pipeline(db: Session = Depends(get_db)):
    resultats = (
        db.query(
            Opportunite.etape,
            func.count(Opportunite.id).label("nombre"),
            func.sum(Opportunite.montant).label("total"),
        )
        .group_by(Opportunite.etape)
        .all()
    )
    return [{"etape": r.etape, "nombre": r.nombre, "total": float(r.total or 0)} for r in resultats]
