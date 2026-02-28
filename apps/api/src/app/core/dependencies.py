from dependency_injector import providers
from dependency_injector.wiring import Provider, inject
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.container import Container
from src.app.core.database import DBSession
from src.app.services.auth.auth_service import AuthService


@inject
def get_auth_service(
    session: AsyncSession = DBSession,
    auth_service_factory: providers.Factory[AuthService] = Depends(
        Provider[Container.auth_service]
    ),
) -> AuthService:
    return auth_service_factory(user_repository__db=session)
