from fastapi import Depends
from app.services.auth_service import AuthService
from app.schemas.user_schema import UserCreate, UserLogin, PasswordChange, LogoutRequest

class AuthController:
    def __init__(self, auth_service: AuthService = Depends()):
        self.auth_service = auth_service

    def signup(self, user_in: UserCreate):
        return self.auth_service.register(user_in=user_in)

    def login(self, login_data: UserLogin):
        user = self.auth_service.authenticate(
            email=login_data.email, password=login_data.password
        )
        return self.auth_service.create_tokens(user_id=user.id)

    def refresh_token(self, refresh_token: str):
        return self.auth_service.refresh_token(refresh_token=refresh_token)

    def change_password(self, current_user, password_in: PasswordChange):
        return self.auth_service.change_password(current_user=current_user, password_in=password_in)

    def forgot_password(self, email_in):
        return self.auth_service.forgot_password(email_in=email_in)

    def reset_password(self, reset_in):
        return self.auth_service.reset_password(reset_in=reset_in)

    def logout(self, logout_data: LogoutRequest):
        return self.auth_service.logout(refresh_token=logout_data.refresh_token)
