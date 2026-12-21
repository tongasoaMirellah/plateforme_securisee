from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from db.db import Base, engine
import models  


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API CRM ",
    description="Backend de gestion de la relation client (Entreprises, Contacts, Opportunités, Activités)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Santé"])
def accueil():
    return {
        "statut": "API CRM ok",
        "tables_enregistrees": list(Base.metadata.tables.keys()),
    }


@app.get("/health", tags=["Santé"])
def verifier_sante():
    return {"status": "ok"}
