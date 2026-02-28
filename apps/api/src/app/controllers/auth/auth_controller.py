from typing import Annotated

from fastapi import APIRouter, Depends, Response, status

from src.app.core.dependencies import get_auth_service
from src.app.jwt.jwt_strategy import get_current_user
from src.app.schemas.auth_schemas import Token, UserLogin, UserRegister, UserResponse
from src.app.services.auth.auth_service import AuthService

auth_router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])


@auth_router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserRegister,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
):
    return await auth_service.register_user(user_data)


@auth_router.post("/login", response_model=Token)
async def login(
    response: Response,
    credentials: UserLogin,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
):
    access_token = await auth_service.authenticate_user(response, credentials)
    return {"access_token": access_token, "token_type": "bearer"}


@auth_router.post("/logout")
async def logout(
    response: Response,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
):
    await auth_service.logout_user(response)
    return {"message": "Successfully logged out"}


@auth_router.get("/me", response_model=UserResponse)
async def get_user_me(current_user=Depends(get_current_user)):
    return current_user
