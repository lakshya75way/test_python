import uuid
from datetime import datetime
from typing import Optional
from fastapi import Depends
from sqlmodel import Session, select
from app.db.session import get_db
from app.models.token_model import RefreshToken

class TokenRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create_refresh_token(self, user_id: uuid.UUID, token: str, expires_at: datetime) -> RefreshToken:
        db_obj = RefreshToken(
            user_id=user_id,
            token=token,
            expires_at=expires_at
        )
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_refresh_token(self, token: str) -> Optional[RefreshToken]:
        return self.db.exec(select(RefreshToken).where(RefreshToken.token == token)).first()

    def delete_token(self, token: str):
        db_token = self.get_refresh_token(token)
        if db_token:
            self.db.delete(db_token)
            self.db.commit()

    def delete_all_user_tokens(self, user_id: uuid.UUID):
        statement = select(RefreshToken).where(RefreshToken.user_id == user_id)
        tokens = self.db.exec(statement).all()
        for t in tokens:
            self.db.delete(t)
        self.db.commit()
