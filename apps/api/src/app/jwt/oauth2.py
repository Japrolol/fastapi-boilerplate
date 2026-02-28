from fastapi import HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer

from src.app.core.config import get_settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)


async def get_access_token(request: Request) -> str:
    token = request.cookies.get(get_settings().auth_cookie_name)
    if token:
        return token

    token = await oauth2_scheme(request)
    if token:
        return token

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Not authenticated",
        headers={"WWW-Authenticate": "Bearer"},
    )
