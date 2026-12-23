from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.db import get_db
from models.entreprise import Entreprise
from schemas.crm_schemas import EntrepriseCreate, EntrepriseUpdate, EntrepriseResponse

router = APIRouter(prefix="/entreprises", tags=["Entreprises"])

@router.post("/", response_model=EntrepriseResponse, status_code=201)
def creer_entreprise(data: EntrepriseCreate, db: Session = Depends(get_db)):
    entreprise = Entreprise(**data.model_dump())
    db.add(entreprise)
    db.commit()
    db.refresh(entreprise)
    return entreprise

@router.get("/", response_model=List[EntrepriseResponse])
def lister_entreprises(statut: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Entreprise)
    if statut:
        query = query.filter(Entreprise.statut == statut)
    return query.all()

@router.get("/{entreprise_id}", response_model=EntrepriseResponse)
def detail_entreprise(entreprise_id: int, db: Session = Depends(get_db)):
    entreprise = db.query(Entreprise).filter(Entreprise.id == entreprise_id).first()
    if not entreprise:
        raise HTTPException(status_code=404, detail="Entreprise introuvable")
    return entreprise

@router.patch("/{entreprise_id}", response_model=EntrepriseResponse)
def modifier_entreprise(entreprise_id: int, data: EntrepriseUpdate, db: Session = Depends(get_db)):
    entreprise = db.query(Entreprise).filter(Entreprise.id == entreprise_id).first()
    if not entreprise:
        raise HTTPException(status_code=404, detail="Entreprise introuvable")
    for cle, valeur in data.model_dump(exclude_unset=True).items():
        setattr(entreprise, cle, valeur)
    db.commit()
    db.refresh(entreprise)
    return entreprise

@router.delete("/{entreprise_id}", status_code=204)
def supprimer_entreprise(entreprise_id: int, db: Session = Depends(get_db)):
    entreprise = db.query(Entreprise).filter(Entreprise.id == entreprise_id).first()
    if not entreprise:
        raise HTTPException(status_code=404, detail="Entreprise introuvable")
    db.delete(entreprise)
    db.commit()
