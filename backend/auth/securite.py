import os
from datetime import datetime, timedelta, timezone
import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from db.db import get_db
from models.utilisateurs import Utilisateurs

SECRET_KEY = os.getenv("SECRET_KEY", "secret")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def hacher_mot_de_passe(mot_de_passe: str) -> str:
    sel = bcrypt.gensalt()
    return bcrypt.hashpw(mot_de_passe.encode("utf-8"), sel).decode("utf-8")

def verifier_mot_de_passe(mot_de_passe_clair: str, mot_de_passe_hash: str) -> bool:
    return bcrypt.checkpw(mot_de_passe_clair.encode("utf-8"), mot_de_passe_hash.encode("utf-8"))

def creer_token_acces(data: dict) -> str:
    a_encoder = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    a_encoder.update({"exp": expire})
    return jwt.encode(a_encoder, SECRET_KEY, algorithm=ALGORITHM)

def get_utilisateur_courant(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> Utilisateurs:
    erreur_auth = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Identifiants invalides ou token expiré",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise erreur_auth
    except jwt.PyJWTError:
        raise erreur_auth

    utilisateur = db.query(Utilisateurs).filter(Utilisateurs.email == email).first()
    if utilisateur is None or not utilisateur.est_actif:
        raise erreur_auth
    return utilisateur
