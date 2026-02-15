from sqlalchemy import String, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
import enum

class UserRole(str, enum.Enum):
    OWNER = "owner"
    MANAGER = "manager"
    WRITER = "writer"
    ANALYST = "analyst"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole))
    agency_id: Mapped[int] = mapped_column(ForeignKey("agencies.id"))

    agency = relationship("Agency", back_populates="users")
