from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from auth.securite import (
    creer_token_acces,
    get_utilisateur_courant,
    hacher_mot_de_passe,
    verifier_mot_de_passe,
)
from db.db import get_db
from models.utilisateurs import Utilisateurs
from schemas.crm_schemas import Token, UtilisateurCreate, UtilisateurResponse

router = APIRouter(prefix="/auth", tags=["Utilisateurs & Authentification"])

@router.post("/register", response_model=UtilisateurResponse, status_code=201)
def inscrire_utilisateur(data: UtilisateurCreate, db: Session = Depends(get_db)):
    existe = db.query(Utilisateurs).filter(Utilisateurs.email == data.email).first()
    if existe:
        raise HTTPException(status_code=400, detail="Cet email est déjà utilisé")

    nouvel_utilisateur = Utilisateurs(
        nom_complet=data.nom_complet,
        email=data.email,
        mot_de_passe_hash=hacher_mot_de_passe(data.mot_de_passe),
        role=data.role,
    )
    db.add(nouvel_utilisateur)
    db.commit()
    db.refresh(nouvel_utilisateur)
    return nouvel_utilisateur

@router.post("/login", response_model=Token)
def connecter_utilisateur(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    utilisateur = db.query(Utilisateurs).filter(Utilisateurs.email == form_data.username).first()
    if not utilisateur or not verifier_mot_de_passe(form_data.password, utilisateur.mot_de_passe_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not utilisateur.est_actif:
        raise HTTPException(status_code=403, detail="Ce compte est désactivé")

    token = creer_token_acces(data={"sub": utilisateur.email, "role": utilisateur.role})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/moi", response_model=UtilisateurResponse)
def lire_mon_profil(utilisateur_courant: Utilisateurs = Depends(get_utilisateur_courant)):
    return utilisateur_courant

@router.get("/utilisateurs", response_model=List[UtilisateurResponse])
def lister_equipe(
    db: Session = Depends(get_db),
    utilisateur_courant: Utilisateurs = Depends(get_utilisateur_courant),
):
    if utilisateur_courant.role not in ["admin", "manager"]:
        raise HTTPException(status_code=403, detail="Accès réservé aux managers et administrateurs")
    return db.query(Utilisateurs).all()

