import uuid
from typing import Dict, Any
from fastapi import HTTPException, status, Depends
from jose import JWTError
from app.repositories.user_repo import UserRepository
from app.repositories.token_repo import TokenRepository
from app.schemas.user_schema import (
    UserCreate, TokenPayload, PasswordChange, Token,
    UserUpdate, ForgotPasswordRequest, ResetPassword
)
from app.core import security

from app.models.user_model import User

class AuthService:
    def __init__(
        self, 
        user_repo: UserRepository = Depends(), 
        token_repo: TokenRepository = Depends()
    ):
        self.user_repo = user_repo
        self.token_repo = token_repo

    def register(self, user_in: UserCreate):
        user = self.user_repo.get_by_email(email=user_in.email)
        if user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        return self.user_repo.create(user_in=user_in)

    def authenticate(self, email: str, password: str):
        user = self.user_repo.get_by_email(email=email)
        if not user or not security.verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Incorrect email or password"
            )
        if not user.is_active:
            raise HTTPException(status_code=400, detail="Inactive user")
        return user

    def create_tokens(self, user_id: uuid.UUID) -> Dict[str, str]:
        access_token = security.create_access_token(user_id)
        refresh_data = security.create_refresh_token(user_id)

        self.token_repo.create_refresh_token(
            user_id=user_id, 
            token=refresh_data["jti"], 
            expires_at=refresh_data["exp"]
        )

        return {
            "access_token": access_token,
            "refresh_token": refresh_data["token"],
            "token_type": "bearer",
        }

    def refresh_token(self, refresh_token: str):
        
        try:
            payload = security.decode_token(refresh_token)
            token_data = TokenPayload(**payload)
        except (JWTError, Exception):
            raise HTTPException(status_code=403, detail="Could not validate credentials")

        db_token = self.token_repo.get_refresh_token(token=token_data.jti)
        if not db_token or db_token.revoked:
            raise HTTPException(status_code=401, detail="Refresh token revoked or invalid")

        self.token_repo.delete_token(token=token_data.jti)

        user = self.user_repo.get_by_id(user_id=uuid.UUID(token_data.sub))
        if not user or not user.is_active:
            raise HTTPException(status_code=404, detail="User not found or inactive")

        return self.create_tokens(user.id)

    def logout(self, refresh_token: str):
        try:
            payload = security.decode_token(refresh_token)
            token_data = TokenPayload(**payload)
            self.token_repo.delete_token(token=token_data.jti)# type: ignore
        except Exception:
            pass
        return {"message": "Successfully logged out from session"}

    def change_password(self, current_user: User, password_in: PasswordChange):
        if not security.verify_password(password_in.current_password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Incorrect current password"
            )

        user_update = UserUpdate(password=password_in.new_password) 
        self.user_repo.update(db_user=current_user, user_in=user_update)
        self.token_repo.delete_all_user_tokens(current_user.id)

        return {"message": "Password updated successfully. All sessions logged out."}

    def forgot_password(self, email_in: ForgotPasswordRequest):
        user = self.user_repo.get_by_email(email=email_in.email)
        if not user:
            return {"message": "If the email exists, a reset link will be sent."}

        reset_token = security.create_reset_token(user.id)
        print(f"DEBUG: Reset Token -> {reset_token}")
        return {"message": "If the email exists, a reset link will be sent."}

    def reset_password(self, reset_in: ResetPassword):
        try:
            payload = security.decode_token(reset_in.token)
            token_data = TokenPayload(**payload)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid reset token")

        user = self.user_repo.get_by_id(user_id=uuid.UUID(token_data.sub))
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        self.user_repo.update(db_user=user, user_in=UserUpdate(password=reset_in.new_password)) # type: ignore
        self.token_repo.delete_all_user_tokens(user.id)
        return {"message": "Password reset successfully."}


    def get_current_user(self,user_id: uuid.UUID):
        user = self.user_repo.get_by_id(user_id=user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    
    