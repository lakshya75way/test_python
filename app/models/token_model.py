import uuid
from datetime import datetime, timezone
from sqlmodel import Field, SQLModel, Relationship
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from .user_model import User

class RefreshToken(SQLModel, table=True):
    __tablename__ = "refresh_tokens"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True, index=True)
    token: str = Field(index=True, unique=True) 
    expires_at: datetime = Field(index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    revoked: bool = Field(default=False)

    user_id: uuid.UUID = Field(foreign_key="users.id", index=True)

    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
