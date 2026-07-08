import uuid
from datetime import datetime
from sqlalchemy import String, Text, Integer, DateTime, ForeignKey, func, Enum
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
import enum

class CategoryEnum(str, enum.Enum):
    personal = "personal"
    business = "business"

class SecurityCode(Base):
    __tablename__ = "securitycodes"

    id: Mapped[str] = mapped_column(
        String, 
        primary_key = True, 
        default=lambda: str(uuid.uuid4())
    )

    user_id: Mapped[str] = mapped_column(
        String, 
        ForeignKey("users.id", ondelete="CASCADE"), 
        nullable=False,
        index=True
    )

    category: Mapped[CategoryEnum] = mapped_column(
        Enum(CategoryEnum),
        nullable = False, 
        default = CategoryEnum.personal
    )

    service_name: Mapped[str] = mapped_column(
        String,
        nullable = False
    )

    email: Mapped[str] = mapped_column(
        String, 
        nullable = False
    )
    
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()

    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate = func.now()
    )

class RecoveryCode(Base): 
    __tablename__ = "recoverycodes"

    id: Mapped[str] = mapped_column(
        String,
        primary_key = True, 
        default=lambda: str(uuid.uuid4())
    )

    security_code_id: Mapped[str] = mapped_column(
        String, 
        ForeignKey("securitycodes.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    code_index: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    encrypted_code: Mapped[str] = mapped_column(
        String, 
        nullable = False
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now()
    )



      



