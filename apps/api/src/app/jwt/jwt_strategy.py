from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.database import DBSession
from src.app.jwt.oauth2 import get_access_token
from src.app.jwt.tokens import decode_access_token
from src.app.repositories.user.user_repository import UserRepository


async def get_current_user(
    token: Annotated[str, Depends(get_access_token)],
    session: AsyncSession = DBSession,
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = decode_access_token(token)
    if payload is None:
        raise credentials_exception

    user_id = payload.get("sub")
    if user_id is None:
        raise credentials_exception

    try:
        user_uuid = UUID(str(user_id))
    except ValueError as exc:
        raise credentials_exception from exc

    user = await UserRepository(db=session).get_by_id(user_uuid)
    if not user:
        raise credentials_exception

    return user
