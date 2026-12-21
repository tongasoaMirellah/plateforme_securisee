from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.models.entreprise import Entreprise


from db.db import Base
if TYPE_CHECKING:
    from models.activite import Activite
    from models.entreprise import Entreprise
    from models.opportunite import Opportunite
    from models.utilisateurs import Utilisateurs


class Contact(Base):
    __tablename__ = "contacts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    prenom: Mapped[str] = mapped_column(String(80), nullable=False)
    nom: Mapped[str] = mapped_column(String(80), nullable=False)
    poste: Mapped[Optional[str]] = mapped_column(String(100))
    email: Mapped[Optional[str]] = mapped_column(String(150), unique=True)
    telephone: Mapped[Optional[str]] = mapped_column(String(30))
    entreprise_id: Mapped[int] = mapped_column(ForeignKey("entreprises.id", ondelete="CASCADE"))
    responsable_id: Mapped[Optional[int]] = mapped_column(ForeignKey("utilisateurs.id", ondelete="SET NULL"))
    cree_le: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relations
    entreprise: Mapped["Entreprise"] = relationship(back_populates="contacts")
    responsable: Mapped[Optional["Utilisateurs"]] = relationship(back_populates="contacts")
    opportunites: Mapped[List["Opportunite"]] = relationship(back_populates="contact")
    activites: Mapped[List["Activite"]] = relationship(back_populates="contact", cascade="all, delete-orphan")
