from fastapi import HTTPException, Response, status
from sqlalchemy.exc import IntegrityError

from src.app.core.config import Settings
from src.app.jwt.password import hash_password, verify_password
from src.app.jwt.tokens import create_access_token
from src.app.repositories.user.user_repository import UserRepository
from src.app.schemas.auth_schemas import UserLogin, UserRegister, UserResponse


class AuthService:
    def __init__(self, user_repository: UserRepository, settings: Settings):
        self.user_repository = user_repository
        self.settings = settings

    async def register_user(self, user_data: UserRegister) -> UserResponse:
        exists, reason = await self.user_repository.user_exists(
            str(user_data.email), user_data.username
        )

        if exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=reason)

        try:
            user = await self.user_repository.create(
                email=str(user_data.email),
                username=user_data.username,
                full_name=user_data.full_name,
                password_hash=hash_password(user_data.password),
            )
        except IntegrityError as exc:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User already exists",
            ) from exc

        return UserResponse.model_validate(user)

    async def authenticate_user(self, response: Response, credentials: UserLogin) -> str:
        user = await self.user_repository.get_by_email(str(credentials.email))

        if not user or not verify_password(credentials.password, str(user.password_hash)):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        await self.user_repository.touch_last_login(user)

        access_token = create_access_token(data={"sub": str(user.id)})

        response.set_cookie(
            key=self.settings.auth_cookie_name,
            value=access_token,
            httponly=True,
            samesite=self.settings.auth_cookie_samesite,
            secure=self.settings.auth_cookie_secure,
            path=self.settings.auth_cookie_path,
            domain=self.settings.auth_cookie_domain,
        )

        return access_token

    async def logout_user(self, response: Response) -> None:
        response.delete_cookie(
            self.settings.auth_cookie_name,
            path=self.settings.auth_cookie_path,
            domain=self.settings.auth_cookie_domain,
        )
