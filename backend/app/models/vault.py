import uuid
from datetime import datetime
from sqlalchemy import String, Text, DateTime, ForeignKey, func, Enum
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
import enum

class CategoryEnum(str, enum.Enum):
        personal = "personal"
        business= "business"

class VaultItem(Base): 
    __tablename__ = "vault_items"

    id:Mapped[str] = mapped_column(
        String, 
        primary_key = True, 
        default=lambda: str(uuid.uuid4())
    )

    user_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="CASCADE"),
        index = True,
        nullable = False
    )

    category: Mapped[CategoryEnum] = mapped_column(
        Enum(CategoryEnum),
        nullable = False, 
        default=CategoryEnum.personal

    )

    service_name: Mapped[str] = mapped_column(
        String, 
        nullable = False
    )

    website_url: Mapped[str] = mapped_column(
        String, 
        nullable = False
    )

    username: Mapped[str] = mapped_column(
        String, 
        nullable = False
    )

    encrypted_password: Mapped[str] = mapped_column(
        String, 
        nullable = False
    )

    icon: Mapped[str] = mapped_column(
        String, 
        nullable = True
    )
    notes: Mapped[str | None] = mapped_column(
        String, 
        nullable = True
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default = func.now()
    )

    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default = func.now(),
        onupdate = func.now()
    )



