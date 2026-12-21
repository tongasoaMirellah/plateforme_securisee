
from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.db import Base
if TYPE_CHECKING:
    from models.contact import Contact
    from models.opportunite import Opportunite
    from models.utilisateurs import Utilisateurs


class Entreprise(Base):
    __tablename__ = "entreprises"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(150), nullable=False)
    secteur_activite: Mapped[Optional[str]] = mapped_column(String(100))
    site_web: Mapped[Optional[str]] = mapped_column(String(255))
    telephone: Mapped[Optional[str]] = mapped_column(String(30))
    adresse: Mapped[Optional[str]] = mapped_column(Text)
    statut: Mapped[str] = mapped_column(String(30), default="prospect")
    responsable_id: Mapped[Optional[int]] = mapped_column(ForeignKey("utilisateurs.id", ondelete="SET NULL"))
    cree_le: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relations
    responsable: Mapped[Optional["Utilisateurs"]] = relationship(back_populates="entreprises")
    contacts: Mapped[List["Contact"]] = relationship(back_populates="entreprise", cascade="all, delete-orphan")
    opportunites: Mapped[List["Opportunite"]] = relationship(back_populates="entreprise", cascade="all, delete-orphan")

    __table_args__ = (
        CheckConstraint("statut IN ('prospect', 'client_actif', 'inactif')", name="check_statut_entreprise"),
    )
