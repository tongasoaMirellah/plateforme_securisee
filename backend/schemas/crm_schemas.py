from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr

#utilisateur 
class UtilisateurCreate(BaseModel):
    nom_complet: str
    email: EmailStr
    mot_de_passe: str
    role: str = "commercial"  # 'admin', 'manager', 'commercial'

class UtilisateurResponse(BaseModel):
    id: int
    nom_complet: str
    email: EmailStr
    role: str
    est_actif: bool
    cree_le: datetime
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str

#entreprise
class EntrepriseCreate(BaseModel):
    nom: str
    secteur_activite: Optional[str] = None
    site_web: Optional[str] = None
    telephone: Optional[str] = None
    adresse: Optional[str] = None
    statut: str = "prospect"
    responsable_id: Optional[int] = None

class EntrepriseUpdate(BaseModel):
    nom: Optional[str] = None
    secteur_activite: Optional[str] = None
    site_web: Optional[str] = None
    telephone: Optional[str] = None
    adresse: Optional[str] = None
    statut: Optional[str] = None
    responsable_id: Optional[int] = None

class EntrepriseResponse(EntrepriseCreate):
    id: int
    cree_le: datetime
    model_config = ConfigDict(from_attributes=True)

#contact
class ContactCreate(BaseModel):
    prenom: str
    nom: str
    poste: Optional[str] = None
    email: Optional[EmailStr] = None
    telephone: Optional[str] = None
    entreprise_id: int
    responsable_id: Optional[int] = None

class ContactUpdate(BaseModel):
    prenom: Optional[str] = None
    nom: Optional[str] = None
    poste: Optional[str] = None
    email: Optional[EmailStr] = None
    telephone: Optional[str] = None
    entreprise_id: Optional[int] = None

class ContactResponse(ContactCreate):
    id: int
    cree_le: datetime
    model_config = ConfigDict(from_attributes=True)

#opportunite
class OpportuniteCreate(BaseModel):
    titre: str
    montant: Decimal = Decimal("0.00")
    etape: str = "nouveau"
    probabilite: int = 10
    date_cloture_prevue: Optional[date] = None
    entreprise_id: int
    contact_id: Optional[int] = None
    responsable_id: Optional[int] = None

class OpportuniteUpdate(BaseModel):
    titre: Optional[str] = None
    montant: Optional[Decimal] = None
    etape: Optional[str] = None
    probabilite: Optional[int] = None
    date_cloture_prevue: Optional[date] = None
    raison_perte: Optional[str] = None
    contact_id: Optional[int] = None

class OpportuniteResponse(OpportuniteCreate):
    id: int
    raison_perte: Optional[str] = None
    cree_le: datetime
    model_config = ConfigDict(from_attributes=True)

#activite
class ActiviteCreate(BaseModel):
    type: str  # 'appel', 'email', 'reunion', 'tache', 'note'
    sujet: str
    description: Optional[str] = None
    date_echeance: Optional[datetime] = None
    est_terminee: bool = False
    opportunite_id: Optional[int] = None
    contact_id: Optional[int] = None
    utilisateur_id: Optional[int] = None

class ActiviteResponse(ActiviteCreate):
    id: int
    cree_le: datetime
    model_config = ConfigDict(from_attributes=True)
