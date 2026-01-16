from fastapi import APIRouter, Depends, status
from app.api.v1.controllers.auth_controller import AuthController
from app.schemas.user_schema import (
    UserCreate, UserRead, Token, UserLogin, 
    PasswordChange, ForgotPasswordRequest, ResetPassword, 
    Message, LogoutRequest
)
from app.api.v1 import deps
from app.models.user_model import User

router = APIRouter()

@router.post("/signup", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def signup(
    user_in: UserCreate, 
    auth_controller: AuthController = Depends()
):

    return auth_controller.signup(user_in=user_in)

@router.post("/login", response_model=Token)
def login(
    login_data: UserLogin, 
    auth_controller: AuthController = Depends()
):

    return auth_controller.login(login_data=login_data)

@router.post("/refresh", response_model=Token)
def refresh_token(
    refresh_token: str, 
    auth_controller: AuthController = Depends()
):

    return auth_controller.refresh_token(refresh_token=refresh_token)

@router.get("/me", response_model=UserRead)
def read_current_user(
    current_user: User = Depends(deps.get_current_user)
):

    return current_user

@router.post("/change-password", response_model=Message)
def change_password(
    password_in: PasswordChange,
    current_user: User = Depends(deps.get_current_user),
    auth_controller: AuthController = Depends()
):

    return auth_controller.change_password(current_user=current_user, password_in=password_in)

@router.post("/forgot-password", response_model=Message)
def forgot_password(
    email_in: ForgotPasswordRequest, 
    auth_controller: AuthController = Depends()
):

    return auth_controller.forgot_password(email_in=email_in)

@router.post("/reset-password", response_model=Message)
def reset_password(
    reset_in: ResetPassword, 
    auth_controller: AuthController = Depends()
):

    return auth_controller.reset_password(reset_in=reset_in)

@router.post("/logout", response_model=Message)
def logout(
    logout_data: LogoutRequest,
    auth_controller: AuthController = Depends(),
    current_user: User = Depends(deps.get_current_user)
):

    return auth_controller.logout(logout_data=logout_data)
