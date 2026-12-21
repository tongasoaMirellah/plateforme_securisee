from datetime import datetime
from typing import TYPE_CHECKING, List

from sqlalchemy import Boolean, CheckConstraint, DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db.db import Base

if TYPE_CHECKING:
    from models.activite import Activite
    from models.contact import Contact
    from models.entreprise import Entreprise
    from models.opportunite import Opportunite



class Utilisateurs(Base):

    __tablename__ = "utilisateurs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom_complet: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False, index=True)
    mot_de_passe_hash: Mapped[str] = mapped_column(Text, nullable=False)
    role: Mapped[str] = mapped_column(String(20), default="commercial", nullable=False)
    est_actif: Mapped[bool] = mapped_column(Boolean, default=True)
    cree_le: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    entreprises: Mapped[List["Entreprise"]] = relationship(back_populates="responsable")
    contacts: Mapped[List["Contact"]] = relationship(back_populates="responsable")
    opportunites: Mapped[List["Opportunite"]] = relationship(back_populates="responsable")
    activites: Mapped[List["Activite"]] = relationship(back_populates="utilisateur")

    __table_args__ = (
        CheckConstraint("role IN ('admin', 'manager', 'commercial')", name="check_role_valide"),
    )
