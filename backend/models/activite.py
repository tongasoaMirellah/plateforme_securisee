from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db.db import Base
if TYPE_CHECKING:
    from models.contact import Contact
    from models.opportunite import Opportunite
    from models.utilisateurs import Utilisateurs
class Activite(Base):
    __tablename__ = "activites"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    type: Mapped[str] = mapped_column(String(30), nullable=False)
    sujet: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    date_echeance: Mapped[Optional[datetime]] = mapped_column(DateTime)
    est_terminee: Mapped[bool] = mapped_column(Boolean, default=False)
    opportunite_id: Mapped[Optional[int]] = mapped_column(ForeignKey("opportunites.id", ondelete="CASCADE"))
    contact_id: Mapped[Optional[int]] = mapped_column(ForeignKey("contacts.id", ondelete="CASCADE"))
    utilisateur_id: Mapped[Optional[int]] = mapped_column(ForeignKey("utilisateurs.id", ondelete="SET NULL"))
    cree_le: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relations
    opportunite: Mapped[Optional["Opportunite"]] = relationship(back_populates="activites")
    contact: Mapped[Optional["Contact"]] = relationship(back_populates="activites")
    utilisateur: Mapped[Optional["Utilisateurs"]] = relationship(back_populates="activites")

    __table_args__ = (
        CheckConstraint("type IN ('appel', 'email', 'reunion', 'tache', 'note')", name="check_type_activite"),
    )