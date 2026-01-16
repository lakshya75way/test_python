from typing import Optional
import uuid
from fastapi import Depends
from sqlmodel import Session, select
from app.db.session import get_db
from app.models.user_model import User
from app.schemas.user_schema import UserCreate, UserUpdate
from app.core import security

class UserRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        return self.db.get(User, user_id)

    def get_by_email(self, email: str) -> Optional[User]:
        return self.db.exec(select(User).where(User.email == email)).first()

    def create(self, user_in: UserCreate) -> User:
        db_obj = User(
            email=user_in.email,
            hashed_password=security.get_password_hash(user_in.password),
            full_name=user_in.full_name,
        )
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_user: User, user_in: UserUpdate) -> User:
        user_data = user_in.model_dump(exclude_unset=True)
        for field, value in user_data.items():
            if field == "password":
                setattr(db_user, "hashed_password", security.get_password_hash(value))
            else:
                setattr(db_user, field, value)

        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
