from datetime import date, datetime
from decimal import Decimal
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, CheckConstraint, Date, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.db.db import Base
if TYPE_CHECKING:
    from models.activite import Activite
    from models.contact import Contact
    from models.entreprise import Entreprise
    from models.utilisateurs import Utilisateurs


class Opportunite(Base):
    __tablename__ = "opportunites"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    titre: Mapped[str] = mapped_column(String(150), nullable=False)
    montant: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0.00"))
    etape: Mapped[str] = mapped_column(String(30), default="nouveau", nullable=False, index=True)
    probabilite: Mapped[int] = mapped_column(Integer, default=10)
    date_cloture_prevue: Mapped[Optional[date]] = mapped_column(Date)
    raison_perte: Mapped[Optional[str]] = mapped_column(Text)
    entreprise_id: Mapped[int] = mapped_column(ForeignKey("entreprises.id", ondelete="CASCADE"))
    contact_id: Mapped[Optional[int]] = mapped_column(ForeignKey("contacts.id", ondelete="SET NULL"))
    responsable_id: Mapped[Optional[int]] = mapped_column(ForeignKey("utilisateurs.id", ondelete="SET NULL"))
    cree_le: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relations
    entreprise: Mapped["Entreprise"] = relationship(back_populates="opportunites")
    contact: Mapped[Optional["Contact"]] = relationship(back_populates="opportunites")
    responsable: Mapped[Optional["Utilisateurs"]] = relationship(back_populates="opportunites")
    activites: Mapped[List["Activite"]] = relationship(back_populates="opportunite", cascade="all, delete-orphan")

    __table_args__ = (
        CheckConstraint("etape IN ('nouveau', 'qualification', 'proposition', 'negociation', 'gagne', 'perdu')", name="check_etape_valide"),
        CheckConstraint("probabilite BETWEEN 0 AND 100", name="check_probabilite_valide"),
    )
